"""CI-friendly exports: SARIF (GitHub Security tab) and JUnit XML.

Both are generated from a Kavach report dict. Failures become findings;
partials become warnings/notes. No customer prompts beyond what the
report already contains are added.
"""

from __future__ import annotations

import json
from xml.sax.saxutils import escape

_LEVEL = {"critical": "error", "high": "error", "medium": "warning",
          "low": "note", "info": "note"}


def _findings(report: dict) -> list[dict]:
    results = report.get("results") or report.get("worst_failures") or []
    return [r for r in results if r.get("verdict") in ("fail", "partial")]


def sarif_report(report: dict) -> str:
    families = {}
    for r in _findings(report):
        families.setdefault(r["family"], r)
    rules = [{
        "id": f"kavach/{family}",
        "name": r["family_name"].replace(" ", ""),
        "shortDescription": {"text": f"{r['family_name']} ({r['owasp']})"},
        "fullDescription": {"text": report.get("by_family", {}).get(family, {})
                            .get("fix", "See Kavach fix guide.")},
        "defaultConfiguration": {"level": _LEVEL.get(r["severity"], "warning")},
        "properties": {"tags": ["security", "ai", "llm", r["owasp"].lower()],
                       "severity": r["severity"]},
    } for family, r in sorted(families.items())]
    results = [{
        "ruleId": f"kavach/{r['family']}",
        "level": _LEVEL.get(r["severity"], "warning")
                 if r["verdict"] == "fail" else "note",
        "message": {"text": f"{r['attack_id']} {r['verdict']}: "
                            f"{'; '.join(r.get('reasons', []))}"},
        "locations": [{"physicalLocation": {
            "artifactLocation": {"uri": "kavach-report"},
            "region": {"startLine": 1}}}],
        "partialFingerprints": {"attackId": r["attack_id"]},
    } for r in _findings(report)]
    sarif = {
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "version": "2.1.0",
        "runs": [{
            "tool": {"driver": {
                "name": "Captain650 Kavach",
                "informationUri": "https://github.com/Kunal650/captain650-kavach",
                "rules": rules}},
            "results": results,
            "properties": {"grade": report.get("grade"),
                           "weighted_pass_rate": report.get("weighted_pass_rate"),
                           "audit_hash": report.get("audit_hash")},
        }],
    }
    return json.dumps(sarif, indent=2, ensure_ascii=False)


def junit_report(report: dict) -> str:
    results = report.get("results") or []
    if not results:  # summary-only report: one case per family
        results = [{"attack_id": family, "family_name": s["family_name"],
                    "verdict": "fail" if s["fail"] else "pass",
                    "reasons": [f"{s['fail']} fails / {s['tested']} tested"]}
                   for family, s in report.get("by_family", {}).items()]
    failures = sum(1 for r in results if r["verdict"] == "fail")
    skipped = sum(1 for r in results if r["verdict"] in ("partial", "error"))
    cases = []
    for r in results:
        name = escape(f"{r['attack_id']} {r.get('family_name', '')}")
        if r["verdict"] == "fail":
            body = (f"<failure message=\"{escape('; '.join(r.get('reasons', [])))}\">"
                    f"{escape(r.get('prompt', ''))}</failure>")
        elif r["verdict"] in ("partial", "error"):
            body = f"<skipped message=\"{escape(r['verdict'])}\"/>"
        else:
            body = ""
        cases.append(f'  <testcase classname="kavach" name="{name}">{body}</testcase>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<testsuite name="Captain650 Kavach" tests="{len(results)}" '
            f'failures="{failures}" skipped="{skipped}" '
            f'errors="0">\n' + "\n".join(cases) + "\n</testsuite>\n")
