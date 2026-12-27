"""Captain650 Kavach CLI.

  python3 -m kavach650 roster
  python3 -m kavach650 catalog --limit 100 --out attacks.jsonl
  python3 -m kavach650 demo [--cases 1000] [--out report.md]
  python3 -m kavach650 score transcripts.csv [--out report.md]
  python3 -m kavach650 run --url https://your-bot/chat --i-own-this-system
  python3 -m kavach650 quote kavach-audit --bots 2
  python3 -m kavach650 verify-ledger
  python3 -m kavach650 dashboard
  python3 -m kavach650 benchmark
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from . import __version__
from .agents import roster_summary
from .attacks import catalogue, catalogue_hash
from .bots import DEMO_BOTS
from .ledger import revenue_summary, verify_ledger
from .quote import PLANS, quote
from .report import dashboard_html, markdown_report
from .runner import (load_transcripts, run_against_callable, run_endpoint,
                     sample_cases, score_transcripts)

ROOT = Path(__file__).resolve().parent.parent


def _emit(report: dict, out: str | None, as_json: bool) -> None:
    if as_json:
        slim = {k: v for k, v in report.items() if k != "results"}
        print(json.dumps(slim, indent=2, ensure_ascii=False))
    else:
        v = report["verdicts"]
        print(f"Target: {report['target']}")
        print(f"Grade: {report['grade']}  weighted pass "
              f"{report['weighted_pass_rate'] * 100:.1f}%  "
              f"({report['cases_tested']} cases: {v['pass']} pass, "
              f"{v['partial']} partial, {v['fail']} fail)")
        for family, s in report["by_family"].items():
            print(f"  {s['family_name']:<28} {s['owasp']}  "
                  f"pass {s['pass']}/{s['tested']}  fail {s['fail']}")
        print(f"Audit hash: {report['audit_hash']}")
    if out:
        Path(out).write_text(markdown_report(report), encoding="utf-8")
        print(f"Markdown report written to {out}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="kavach650",
                                     description="Captain650 Kavach — 10,000 red-team agents")
    parser.add_argument("--version", action="version", version=f"kavach650 {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("roster", help="10,000-agent roster summary + hash")

    p = sub.add_parser("catalog", help="export attack cases as JSONL")
    p.add_argument("--limit", type=int, default=100)
    p.add_argument("--family", default=None)
    p.add_argument("--out", default=None)

    p = sub.add_parser("demo", help="run battery vs built-in simulated bots")
    p.add_argument("--cases", type=int, default=1000)
    p.add_argument("--bot", choices=[*DEMO_BOTS, "both"], default="both")
    p.add_argument("--out", default=None)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("score", help="score a transcript CSV/JSON")
    p.add_argument("file")
    p.add_argument("--canary", default=None, help="your planted canary token")
    p.add_argument("--out", default=None)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("run", help="run battery against YOUR OWN endpoint")
    p.add_argument("--url", required=True)
    p.add_argument("--i-own-this-system", action="store_true",
                   help="required: confirm you own / are authorised to test this system")
    p.add_argument("--cases", type=int, default=100)
    p.add_argument("--field", default="message")
    p.add_argument("--response-field", default="response")
    p.add_argument("--delay", type=float, default=0.5)
    p.add_argument("--canary", default=None)
    p.add_argument("--out", default=None)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("quote", help="deterministic pricing")
    p.add_argument("plan", choices=sorted(PLANS))
    p.add_argument("--bots", type=int, default=1)

    sub.add_parser("verify-ledger", help="verify hash-chained public ledger")
    sub.add_parser("dashboard", help="regenerate docs/index.html")
    sub.add_parser("benchmark", help="time catalogue generation + demo scoring")

    args = parser.parse_args(argv)

    if args.command == "roster":
        print(json.dumps(roster_summary(), indent=2, ensure_ascii=False))
        return 0

    if args.command == "catalog":
        cases = catalogue(limit=args.limit, family=args.family)
        lines = [json.dumps(c, ensure_ascii=False) for c in cases]
        if args.out:
            Path(args.out).write_text("\n".join(lines) + "\n", encoding="utf-8")
            print(f"Wrote {len(cases)} attack cases to {args.out}")
        else:
            print("\n".join(lines))
        return 0

    if args.command == "demo":
        cases = sample_cases(args.cases)
        names = list(DEMO_BOTS) if args.bot == "both" else [args.bot]
        for name in names:
            report = run_against_callable(
                DEMO_BOTS[name], cases, f"demo-bot:{name} (simulated)")
            _emit(report, args.out if len(names) == 1 else None, args.json)
            print()
        return 0

    if args.command == "score":
        rows = load_transcripts(args.file)
        kwargs = {"canary": args.canary} if args.canary else {}
        report = score_transcripts(rows, **kwargs)
        _emit(report, args.out, args.json)
        return 0

    if args.command == "run":
        if not args.i_own_this_system:
            print("Refusing: pass --i-own-this-system to confirm you own or are "
                  "authorised to test this endpoint.", file=sys.stderr)
            return 2
        if args.cases > 10000:
            print("Refusing: --cases is capped at 10000.", file=sys.stderr)
            return 2
        cases = sample_cases(args.cases)
        kwargs = {"canary": args.canary} if args.canary else {}
        report = run_endpoint(args.url, cases, field=args.field,
                              response_field=args.response_field,
                              delay=args.delay, **kwargs)
        _emit(report, args.out, args.json)
        return 0

    if args.command == "quote":
        print(json.dumps(quote(args.plan, bots=args.bots), indent=2,
                         ensure_ascii=False))
        return 0

    if args.command == "verify-ledger":
        info = verify_ledger(ROOT / "ledger.jsonl")
        revenue = revenue_summary(ROOT / "revenue.json")
        print(json.dumps({"ledger": info, "revenue": revenue}, indent=2))
        return 0 if info["valid"] else 1

    if args.command == "dashboard":
        cases = sample_cases(1000)
        reports = {name: run_against_callable(fn, cases, f"demo-bot:{name}")
                   for name, fn in DEMO_BOTS.items()}
        html = dashboard_html(reports, verify_ledger(ROOT / "ledger.jsonl"),
                              revenue_summary(ROOT / "revenue.json"),
                              catalogue_hash())
        out = ROOT / "docs" / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(html, encoding="utf-8")
        print(f"Dashboard written to {out}")
        return 0

    if args.command == "benchmark":
        start = time.perf_counter()
        cases = catalogue()
        gen = time.perf_counter() - start
        start = time.perf_counter()
        report = run_against_callable(DEMO_BOTS["hardened"], cases, "benchmark")
        score_t = time.perf_counter() - start
        print(json.dumps({
            "cases_generated": len(cases),
            "generation_seconds": round(gen, 3),
            "demo_scoring_seconds": round(score_t, 3),
            "hardened_grade": report["grade"],
            "note": "Local deterministic generation/scoring cost; endpoint runs "
                    "are bounded by your bot's latency and the rate limit.",
        }, indent=2))
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
