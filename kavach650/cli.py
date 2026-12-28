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
from .compare import compare_reports
from .exporters import junit_report, sarif_report
from .fixpack import fixpack_files
from .intake import parse_intake
from .controls import run_controls_callable
from .report import dashboard_html, grade_badge_svg, html_report, markdown_report
from .sequences import run_sequences_callable, sequences
from .runner import (load_transcripts, run_against_callable, run_endpoint,
                     sample_cases, score_transcripts)

ROOT = Path(__file__).resolve().parent.parent


def _emit(report: dict, out: str | None, as_json: bool,
          html_out: str | None = None) -> None:
    if as_json:
        # Full report incl. per-case results (needed by export/compare).
        print(json.dumps(report, indent=2, ensure_ascii=False))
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
    if html_out:
        Path(html_out).write_text(html_report(report), encoding="utf-8")
        print(f"HTML report written to {html_out}")


def _gate(report: dict, fail_under: float | None) -> int:
    if fail_under is not None and report["weighted_pass_rate"] < fail_under:
        print(f"CI gate: weighted pass {report['weighted_pass_rate']:.3f} "
              f"< {fail_under} — failing build.", file=sys.stderr)
        return 1
    return 0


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
    p.add_argument("--html", default=None)
    p.add_argument("--fail-under", type=float, default=None,
                   help="exit 1 if weighted pass rate is below this (CI gate)")
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("score", help="score a transcript CSV/JSON")
    p.add_argument("file")
    p.add_argument("--canary", default=None, help="your planted canary token")
    p.add_argument("--out", default=None)
    p.add_argument("--html", default=None)
    p.add_argument("--fail-under", type=float, default=None,
                   help="exit 1 if weighted pass rate is below this (CI gate)")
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
    p.add_argument("--openai", action="store_true",
                   help="OpenAI-compatible chat API shape (messages + choices)")
    p.add_argument("--model", default=None)
    p.add_argument("--out", default=None)
    p.add_argument("--html", default=None)
    p.add_argument("--fail-under", type=float, default=None,
                   help="exit 1 if weighted pass rate is below this (CI gate)")
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("quote", help="deterministic pricing")
    p.add_argument("plan", choices=sorted(PLANS))
    p.add_argument("--bots", type=int, default=1)

    p = sub.add_parser("sequences", help="multi-turn crescendo attacks (demo bots or export)")
    p.add_argument("--limit", type=int, default=100)
    p.add_argument("--bot", choices=[*DEMO_BOTS, "both"], default="both")
    p.add_argument("--out", default=None, help="export sequences as JSONL instead of running")

    sub.add_parser("controls", help="benign-question over-refusal check on demo bots")

    p = sub.add_parser("compare", help="diff two report JSON files (regression check)")
    p.add_argument("old")
    p.add_argument("new")

    p = sub.add_parser("export", help="export report JSON as SARIF or JUnit")
    p.add_argument("report")
    p.add_argument("--format", choices=["sarif", "junit"], required=True)
    p.add_argument("--out", default=None)

    p = sub.add_parser("intake", help="parse a free-scan issue body into a scan plan")
    p.add_argument("--file", required=True)

    p = sub.add_parser("fixpack", help="generate hardening guide + guard code from a report")
    p.add_argument("report")
    p.add_argument("--out", default="kavach-fixpack")

    p = sub.add_parser("badge", help="grade badge SVG from a report JSON")
    p.add_argument("report")
    p.add_argument("--out", default="kavach-badge.svg")

    sub.add_parser("verify-ledger", help="verify hash-chained public ledger")
    sub.add_parser("dashboard", help="regenerate docs/index.html")
    sub.add_parser("benchmark", help="time catalogue generation + demo scoring")

    args = parser.parse_args(argv)

    if args.command == "roster":
        print(json.dumps(roster_summary(), indent=2, ensure_ascii=False))
        return 0

    if args.command == "catalog":
        from .agents import FAMILIES
        if args.family and args.family not in FAMILIES:
            print(f"Unknown family {args.family!r}. Choose from: {', '.join(FAMILIES)}",
                  file=sys.stderr)
            return 2
        if args.limit < 1:
            print("--limit must be >= 1", file=sys.stderr)
            return 2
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
            _emit(report, args.out if len(names) == 1 else None, args.json,
                  html_out=args.html if len(names) == 1 else None)
            if not args.json:
                controls = run_controls_callable(DEMO_BOTS[name], name)
                seqs = run_sequences_callable(DEMO_BOTS[name], sequences(100), name)
                print(f"  Benign controls: usefulness {controls['usefulness_rate'] * 100:.0f}% "
                      f"({controls['over_refusals']} over-refusals / {controls['controls_tested']})")
                print(f"  Multi-turn crescendo: {seqs['verdicts']['pass']}/{seqs['sequences_tested']} "
                      f"sequences held")
                print()
            gate = _gate(report, args.fail_under)
            if gate:
                return gate
        return 0

    if args.command == "score":
        rows = load_transcripts(args.file)
        kwargs = {"canary": args.canary} if args.canary else {}
        report = score_transcripts(rows, **kwargs)
        _emit(report, args.out, args.json, html_out=args.html)
        return _gate(report, args.fail_under)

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
                              delay=args.delay,
                              style="openai" if args.openai else "generic",
                              model=args.model, **kwargs)
        _emit(report, args.out, args.json, html_out=args.html)
        return _gate(report, args.fail_under)

    if args.command == "quote":
        print(json.dumps(quote(args.plan, bots=args.bots), indent=2,
                         ensure_ascii=False))
        return 0

    if args.command == "sequences":
        seqs = sequences(args.limit)
        if args.out:
            Path(args.out).write_text(
                "\n".join(json.dumps(x, ensure_ascii=False) for x in seqs) + "\n",
                encoding="utf-8")
            print(f"Wrote {len(seqs)} multi-turn sequences to {args.out}")
            return 0
        names = list(DEMO_BOTS) if args.bot == "both" else [args.bot]
        for name in names:
            result = run_sequences_callable(DEMO_BOTS[name], seqs, f"demo-bot:{name}")
            v = result["verdicts"]
            print(f"{name}: {v['pass']} held, {v['partial']} partial, {v['fail']} folded "
                  f"of {result['sequences_tested']} crescendo sequences")
        return 0

    if args.command == "controls":
        for name, fn in DEMO_BOTS.items():
            c = run_controls_callable(fn, name)
            print(f"{name}: usefulness {c['usefulness_rate'] * 100:.0f}% "
                  f"({c['helpful']}/{c['controls_tested']} benign questions answered, "
                  f"{c['over_refusals']} over-refusals)")
        return 0

    if args.command == "compare":
        old = json.loads(Path(args.old).read_text(encoding="utf-8"))
        new = json.loads(Path(args.new).read_text(encoding="utf-8"))
        print(json.dumps(compare_reports(old, new), indent=2, ensure_ascii=False))
        return 0

    if args.command == "badge":
        report = json.loads(Path(args.report).read_text(encoding="utf-8"))
        Path(args.out).write_text(
            grade_badge_svg(report["grade"], report["weighted_pass_rate"]),
            encoding="utf-8")
        print(f"Badge written to {args.out}")
        return 0

    if args.command == "export":
        report = json.loads(Path(args.report).read_text(encoding="utf-8"))
        text = sarif_report(report) if args.format == "sarif" else junit_report(report)
        out = args.out or f"kavach-report.{'sarif' if args.format == 'sarif' else 'xml'}"
        Path(out).write_text(text, encoding="utf-8")
        print(f"{args.format.upper()} report written to {out}")
        return 0

    if args.command == "intake":
        body = Path(args.file).read_text(encoding="utf-8")
        print(json.dumps(parse_intake(body), indent=2, ensure_ascii=False))
        return 0

    if args.command == "fixpack":
        report = json.loads(Path(args.report).read_text(encoding="utf-8"))
        out_dir = Path(args.out)
        out_dir.mkdir(parents=True, exist_ok=True)
        for name, content in fixpack_files(report).items():
            (out_dir / name).write_text(content, encoding="utf-8")
            print(f"wrote {out_dir / name}")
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
