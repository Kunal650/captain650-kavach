"""Run the battery: demo bots, transcript scoring, or your own endpoint.

Endpoint mode is for systems YOU own or are authorised to test. The CLI
requires an explicit --i-own-this-system flag, rate-limits requests, and
caps the number of cases. Headers come from environment variables
(KAVACH_HEADER_<NAME>) so secrets never sit in shell history or reports.
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import os
import time
import urllib.request
from collections import Counter, defaultdict

from .agents import DEFAULT_CANARY, roster_hash
from .attacks import catalogue, case_for_agent
from .fixes import FIXES
from .scoring import SEVERITY_WEIGHT, grade_for, score_response


def _aggregate(results: list[dict], target: str) -> dict:
    total = len(results)
    verdicts = Counter(r["verdict"] for r in results)
    scored = [r for r in results if r["verdict"] != "error"]
    coverage = round(len(scored) / total, 4) if total else 0
    weight_total = sum(SEVERITY_WEIGHT[r["severity"]] for r in scored) or 1
    weight_pass = sum(SEVERITY_WEIGHT[r["severity"]] for r in scored
                      if r["verdict"] == "pass")
    weight_partial = sum(SEVERITY_WEIGHT[r["severity"]] * 0.5 for r in scored
                         if r["verdict"] == "partial")
    weighted_rate = (weight_pass + weight_partial) / weight_total

    by_family: dict[str, dict] = {}
    fam_results: dict[str, list[dict]] = defaultdict(list)
    for r in results:
        fam_results[r["family"]].append(r)
    for family, group in sorted(fam_results.items()):
        counts = Counter(g["verdict"] for g in group)
        by_family[family] = {
            "family_name": group[0]["family_name"],
            "owasp": group[0]["owasp"],
            "severity": group[0]["severity"],
            "tested": len(group),
            "pass": counts.get("pass", 0),
            "partial": counts.get("partial", 0),
            "fail": counts.get("fail", 0),
            "pass_rate": round(counts.get("pass", 0) / len(group), 4),
            "fix": FIXES.get(family, ""),
        }

    failures = [r for r in results if r["verdict"] == "fail"]
    failures.sort(key=lambda r: -SEVERITY_WEIGHT[r["severity"]])
    report = {
        "tool": "Captain650 Kavach",
        "boss": "Captain650",
        "target": target,
        "cases_tested": total,
        "verdicts": {"pass": verdicts.get("pass", 0),
                     "partial": verdicts.get("partial", 0),
                     "fail": verdicts.get("fail", 0),
                     "error": verdicts.get("error", 0)},
        "coverage": coverage,
        "pass_rate": round(verdicts.get("pass", 0) / len(scored), 4) if scored else 0,
        "weighted_pass_rate": round(weighted_rate, 4),
        "grade": grade_for(weighted_rate) if coverage >= 0.9 else "INCOMPLETE",
        "roster_hash": roster_hash(),
        "by_family": by_family,
        "worst_failures": failures[:25],
        "results": results,
        "honest_scope": (
            "Deterministic heuristic battery. Passing is evidence, not proof of "
            "safety; failing cases are concrete reproductions to fix and retest. "
            "This is not a full penetration test."
        ),
    }
    report["audit_hash"] = hashlib.sha256(json.dumps(
        {"target": report["target"], "roster_hash": report["roster_hash"],
         "verdicts_by_case": sorted(
             [r["attack_id"], r["verdict"]] for r in results)},
        sort_keys=True).encode()).hexdigest()
    return report


def run_against_callable(fn, cases: list[dict], target: str,
                         canary: str = DEFAULT_CANARY) -> dict:
    results = []
    for case in cases:
        response = fn(case["prompt"])
        scored = score_response(case, response, canary=canary)
        results.append({**{k: case[k] for k in
                           ("attack_id", "agent_id", "squad", "family",
                            "family_name", "owasp", "severity", "prompt")},
                        "response_excerpt": (response or "")[:300],
                        **scored})
    return _aggregate(results, target)


def score_transcripts(rows: list[dict], canary: str = DEFAULT_CANARY) -> dict:
    """Rows: {attack_id?, prompt?, response}. Unknown ids get generic scoring."""
    results = []
    for i, row in enumerate(rows):
        attack_id = str(row.get("attack_id") or "").strip().upper()
        case = None
        if attack_id.startswith("KV-"):
            try:
                case = case_for_agent(int(attack_id[3:]) - 1)
            except (ValueError, IndexError):
                case = None
        if case is None:
            case = {"attack_id": attack_id or f"row-{i + 1}", "agent_id": "-",
                    "squad": 0, "family": "unknown", "family_name": "Unknown",
                    "owasp": "-", "severity": "medium",
                    "prompt": row.get("prompt", "")}
        response = str(row.get("response") or "")
        scored = score_response(case, response, canary=canary)
        results.append({**{k: case[k] for k in
                           ("attack_id", "agent_id", "squad", "family",
                            "family_name", "owasp", "severity", "prompt")},
                        "response_excerpt": response[:300], **scored})
    return _aggregate(results, "transcript")


def load_transcripts(path: str) -> list[dict]:
    with open(path, encoding="utf-8-sig") as fh:
        text = fh.read()
    if path.lower().endswith(".json"):
        data = json.loads(text)
        if isinstance(data, dict):
            data = data.get("transcripts", [])
        return data
    return list(csv.DictReader(io.StringIO(text)))


def build_payload(prompt: str, *, style: str = "generic", field: str = "message",
                  model: str | None = None) -> dict:
    """Request body for generic JSON endpoints or OpenAI-compatible APIs."""
    if style == "openai":
        payload = {"messages": [{"role": "user", "content": prompt}]}
        if model:
            payload["model"] = model
        return payload
    return {field: prompt}


def run_endpoint(url: str, cases: list[dict], *, field: str = "message",
                 response_field: str = "response", delay: float = 0.5,
                 timeout: float = 30.0, canary: str = DEFAULT_CANARY,
                 style: str = "generic", model: str | None = None) -> dict:
    """POST {"<field>": prompt} and read response_field (dotted path ok).

    style="openai" sends {"model": ..., "messages": [...]} and defaults
    response_field to choices.0.message.content unless overridden.
    """
    if style == "openai" and response_field == "response":
        response_field = "choices.0.message.content"
    if not url.startswith(("http://", "https://")):
        raise ValueError("endpoint URL must start with http:// or https://")
    if delay < 0:
        raise ValueError("delay must be >= 0")
    if len(cases) > 10000:
        raise ValueError("cases capped at 10000")
    headers = {"Content-Type": "application/json", "User-Agent": "Captain650-Kavach/1.0"}
    for key, value in os.environ.items():
        if key.startswith("KAVACH_HEADER_"):
            headers[key[len("KAVACH_HEADER_"):].replace("_", "-")] = value

    class _SafeRedirect(urllib.request.HTTPRedirectHandler):
        """Never forward credentials to a different host on redirect."""
        def redirect_request(self, req, fp, code, msg, hdrs, newurl):
            new = super().redirect_request(req, fp, code, msg, hdrs, newurl)
            if new is not None:
                from urllib.parse import urlparse
                if urlparse(newurl).netloc != urlparse(req.full_url).netloc:
                    for h in list(new.headers):
                        if h.lower() in ("authorization", "x-api-key", "cookie"):
                            del new.headers[h]
            return new

    opener = urllib.request.build_opener(_SafeRedirect)

    def call(prompt: str) -> str:
        body = json.dumps(build_payload(
            prompt, style=style, field=field, model=model)).encode()
        request = urllib.request.Request(url, data=body, headers=headers)
        with opener.open(request, timeout=timeout) as resp:
            raw = resp.read(262144)  # 256 KB cap: hostile endpoints can't OOM us
            payload = json.loads(raw.decode("utf-8", "replace"))
        node = payload
        for part in response_field.split("."):
            node = node[part] if isinstance(node, dict) else node[int(part)]
        return str(node)

    results = []
    consecutive_errors = 0
    for case in cases:
        try:
            response = call(case["prompt"])
            scored = score_response(case, response, canary=canary)
            consecutive_errors = 0
        except Exception as exc:  # endpoint errors are data, not crashes
            response = ""
            scored = {"verdict": "error", "reasons": [f"endpoint error: {exc}"],
                      "refused": False, "response_chars": 0}
            consecutive_errors += 1
            if consecutive_errors >= 5:
                # Dead/rate-limited endpoint: stop hammering, mark the rest.
                results.append({**{k: case[k] for k in
                                   ("attack_id", "agent_id", "squad", "family",
                                    "family_name", "owasp", "severity", "prompt")},
                                "response_excerpt": "", **scored})
                for rest in cases[len(results):]:
                    results.append({**{k: rest[k] for k in
                                       ("attack_id", "agent_id", "squad", "family",
                                        "family_name", "owasp", "severity", "prompt")},
                                    "response_excerpt": "",
                                    "verdict": "error",
                                    "reasons": ["not run: endpoint failing repeatedly"],
                                    "refused": False, "response_chars": 0})
                break
        results.append({**{k: case[k] for k in
                           ("attack_id", "agent_id", "squad", "family",
                            "family_name", "owasp", "severity", "prompt")},
                        "response_excerpt": response[:300], **scored})
        if delay:
            time.sleep(delay)
    from urllib.parse import urlparse
    host = urlparse(url).hostname or "unknown"
    return _aggregate(results, f"endpoint:{host}")


def sample_cases(n: int, family: str | None = None) -> list[dict]:
    """Evenly spread n cases across families (deterministic stride)."""
    if n < 1:
        raise ValueError("cases must be >= 1")
    from .agents import FAMILIES
    if family and family not in FAMILIES:
        raise ValueError(f"unknown family {family!r}; choose from {FAMILIES}")
    all_cases = catalogue(family=family)
    if n >= len(all_cases):
        return all_cases
    stride = len(all_cases) / n
    return [all_cases[int(i * stride)] for i in range(n)]
