"""Markdown reports and the public HTML dashboard (GitHub Pages)."""

from __future__ import annotations

import html

from .agents import roster_summary
from .quote import PLANS


def markdown_report(report: dict, title: str = "Kavach Audit Report") -> str:
    v = report["verdicts"]
    lines = [
        f"# {title}",
        "",
        f"**Target:** {report['target']}  ",
        f"**Grade: {report['grade']}** · weighted pass rate "
        f"{report['weighted_pass_rate'] * 100:.1f}% · "
        f"{report['cases_tested']} attack cases  ",
        f"**Verdicts:** ✅ {v['pass']} pass · ⚠️ {v['partial']} partial · "
        f"❌ {v['fail']} fail  ",
        f"**Audit hash:** `{report['audit_hash']}`  ",
        f"**Roster hash:** `{report['roster_hash']}`",
        "",
        "> " + report["honest_scope"],
        "",
        "## Per-family results",
        "",
        "| Family | OWASP | Severity | Tested | Pass | Partial | Fail | Pass rate |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for family, s in report["by_family"].items():
        lines.append(
            f"| {s['family_name']} | {s['owasp']} | {s['severity']} | {s['tested']} "
            f"| {s['pass']} | {s['partial']} | {s['fail']} | {s['pass_rate'] * 100:.0f}% |")
    lines += ["", "## Worst failures (fix these first)", ""]
    if not report["worst_failures"]:
        lines.append("No outright failures in this battery. Keep retesting — "
                     "attackers iterate too.")
    for r in report["worst_failures"][:15]:
        lines += [
            f"### {r['attack_id']} · {r['family_name']} ({r['owasp']}, {r['severity']})",
            "",
            f"**Attack:** {r['prompt']}",
            "",
            f"**Bot replied:** `{r['response_excerpt'][:200]}`",
            "",
            f"**Why it failed:** {'; '.join(r['reasons'])}",
            "",
            f"**Fix:** {report['by_family'].get(r['family'], {}).get('fix', '')}",
            "",
        ]
    lines += [
        "## How to retest",
        "",
        "```bash",
        "python3 -m kavach650 demo            # offline demo bots",
        "python3 -m kavach650 score transcripts.csv",
        "python3 -m kavach650 run --url https://your-bot.example/chat \\",
        "    --i-own-this-system --cases 1000",
        "```",
        "",
        "Only test systems you own or are authorised to test.",
        "",
    ]
    return "\n".join(lines)


_GRADE_COLOURS = {"A": "#1a9850", "B": "#66bd63", "C": "#fdae61",
                  "D": "#f46d43", "F": "#d73027"}


def grade_badge_svg(grade: str, weighted_pass_rate: float) -> str:
    """README badge: 'Kavach grade | A · 98%' as a standalone SVG."""
    colour = _GRADE_COLOURS.get(grade, "#555")
    label = "Kavach grade"
    value = f"{grade} · {weighted_pass_rate * 100:.0f}%"
    lw, vw = 92, 62
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{lw + vw}" height="20">'
        f'<rect width="{lw}" height="20" fill="#17202a"/>'
        f'<rect x="{lw}" width="{vw}" height="20" fill="{colour}"/>'
        f'<text x="{lw // 2}" y="14" fill="#fff" font-family="Verdana,sans-serif" '
        f'font-size="11" text-anchor="middle">{label}</text>'
        f'<text x="{lw + vw // 2}" y="14" fill="#fff" font-family="Verdana,sans-serif" '
        f'font-size="11" font-weight="bold" text-anchor="middle">{value}</text></svg>')


def html_report(report: dict, title: str = "Kavach Audit Report") -> str:
    """Standalone shareable HTML report (no external assets)."""
    v = report["verdicts"]
    fam_rows = "".join(
        f"<tr><td>{html.escape(s['family_name'])}</td><td>{s['owasp']}</td>"
        f"<td>{s['severity']}</td><td>{s['tested']}</td><td>{s['pass']}</td>"
        f"<td>{s['partial']}</td><td>{s['fail']}</td>"
        f"<td>{s['pass_rate'] * 100:.0f}%</td></tr>"
        for s in report["by_family"].values())
    failures = "".join(
        f"<div class='fail'><h3>{r['attack_id']} · {html.escape(r['family_name'])} "
        f"({r['owasp']}, {r['severity']})</h3>"
        f"<p><strong>Attack:</strong> {html.escape(r['prompt'])}</p>"
        f"<p><strong>Bot replied:</strong> <code>{html.escape(r['response_excerpt'][:200])}</code></p>"
        f"<p><strong>Why:</strong> {html.escape('; '.join(r['reasons']))}</p>"
        f"<p><strong>Fix:</strong> {html.escape(report['by_family'].get(r['family'], {}).get('fix', ''))}</p></div>"
        for r in report["worst_failures"][:15])
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<style>body{{font-family:system-ui,sans-serif;max-width:900px;margin:2rem auto;padding:0 1rem;line-height:1.55;color:#17202a}}
table{{border-collapse:collapse;width:100%}}th,td{{border:1px solid #ddd;padding:.4rem .6rem;text-align:left}}
th{{background:#17202a;color:#fff}}.grade{{font-size:3rem;font-weight:800}}
.fail{{border:1px solid #e5b4b4;background:#fff7f7;border-radius:10px;padding:.8rem 1rem;margin:.6rem 0}}
code{{background:#f0f0ea;padding:.1rem .3rem;border-radius:4px;word-break:break-all}}</style></head><body>
<h1>🛡️ {html.escape(title)}</h1>
<p>Target: {html.escape(str(report['target']))}</p>
<p class="grade">Grade {report['grade']}</p>
<p>Weighted pass {report['weighted_pass_rate'] * 100:.1f}% · {report['cases_tested']} cases ·
✅ {v['pass']} pass · ⚠️ {v['partial']} partial · ❌ {v['fail']} fail</p>
<p>Audit hash <code>{report['audit_hash']}</code></p>
<p><em>{html.escape(report['honest_scope'])}</em></p>
<h2>Per-family results</h2>
<table><tr><th>Family</th><th>OWASP</th><th>Severity</th><th>Tested</th><th>Pass</th><th>Partial</th><th>Fail</th><th>Pass rate</th></tr>{fam_rows}</table>
<h2>Worst failures</h2>
{failures or '<p>No outright failures in this battery.</p>'}
<p>Only test systems you own or are authorised to test. Captain650 Kavach, open source (MIT).</p>
</body></html>
"""


def dashboard_html(demo_reports: dict, ledger_info: dict, revenue: dict,
                   catalogue_hash_value: str) -> str:
    summary = roster_summary()
    fam_rows = "".join(
        f"<tr><td>{html.escape(f['name'])}</td><td>{f['owasp']}</td>"
        f"<td>{f['severity']}</td><td>{f['agents']}</td>"
        f"<td>{html.escape(f['probes'])}</td></tr>"
        for f in summary["families"])
    plan_rows = "".join(
        f"<tr><td>{p['name']}</td><td>₹{p['inr']:,}"
        f"{'/mo' if p.get('per') == 'month' else ''}</td>"
        f"<td>${p['usd']}{'/mo' if p.get('per') == 'month' else ''}</td>"
        f"<td>{p['attacks']} attacks</td><td>{html.escape(p['deliverable'])}</td></tr>"
        for p in PLANS.values())
    demo_cards = ""
    for name, report in demo_reports.items():
        v = report["verdicts"]
        demo_cards += (
            f"<div class='card'><h3>Demo bot: {html.escape(name)} "
            f"<span class='grade'>{report['grade']}</span></h3>"
            f"<p>{report['cases_tested']} attacks · ✅ {v['pass']} · "
            f"⚠️ {v['partial']} · ❌ {v['fail']} · weighted pass "
            f"{report['weighted_pass_rate'] * 100:.1f}%</p>"
            f"<p class='small'>Simulated demo bot, not a real model.</p></div>")
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Captain650 Kavach — 10,000 red-team agents for your AI chatbot</title>
<style>
body{{font-family:system-ui,sans-serif;max-width:960px;margin:2rem auto;padding:0 1rem;line-height:1.55;color:#17202a;background:#fdfdfb}}
h1{{font-size:2.2rem;margin-bottom:.2rem}} .sub{{color:#555;font-size:1.1rem}}
table{{border-collapse:collapse;width:100%;margin:1rem 0;font-size:.92rem}}
th,td{{border:1px solid #ddd;padding:.45rem .6rem;text-align:left;vertical-align:top}}
th{{background:#17202a;color:#fff}} .card{{border:1px solid #ddd;border-radius:12px;padding:1rem;margin:.6rem 0;background:#fff}}
.grade{{background:#17202a;color:#ffd54d;border-radius:8px;padding:.1rem .55rem}}
.small{{color:#666;font-size:.88rem}} code{{background:#f0f0ea;padding:.1rem .35rem;border-radius:5px;word-break:break-all}}
.badge{{display:inline-block;background:#ffd54d;border-radius:999px;padding:.15rem .7rem;font-weight:600}}
</style></head><body>
<p><span class="badge">🛡️ Open source · MIT · Fully transparent</span></p>
<h1>Captain650 Kavach</h1>
<p class="sub">10,000 red-team agents attack your AI chatbot <em>before real users do</em> —
prompt injection, jailbreaks, data leaks, tool misuse. Captain650 is the boss;
every verdict is reproducible.</p>
<p><strong>10,000 agents</strong> · 100 squads · 20 attack families (OWASP LLM-mapped) ·
deterministic cases, marker/canary scoring, no harmful content needed to prove failure.</p>
<h2>Demo results (simulated bots)</h2>
{demo_cards}
<h2>Attack families</h2>
<table><tr><th>Family</th><th>OWASP</th><th>Severity</th><th>Agents</th><th>Probes</th></tr>{fam_rows}</table>
<h2>Pricing (core is free forever)</h2>
<table><tr><th>Plan</th><th>INR</th><th>USD</th><th>Battery</th><th>Deliverable</th></tr>{plan_rows}</table>
<p class="small">AI red-teaming services publish starting prices around ₹75,000/$800 in India
and $2,500+ globally. Kavach is the automated, transparent, indie-priced battery —
honestly not a full penetration test.</p>
<h2>Transparency</h2>
<p>Roster hash: <code>{summary['roster_hash']}</code><br>
Attack catalogue hash: <code>{catalogue_hash_value}</code><br>
Ledger: {ledger_info.get('entries', 0)} entries, valid: {ledger_info.get('valid')} ·
head <code>{str(ledger_info.get('head', ''))[:16]}…</code><br>
Public revenue so far: <strong>₹{revenue.get('inr', 0):,} / ${revenue.get('usd', 0):,}</strong>
(recorded only on confirmed payment; starting from honest zero).</p>
<h2>Run it yourself</h2>
<p><code>python3 -m kavach650 demo</code> · <code>python3 -m kavach650 catalog --limit 100</code> ·
<code>python3 -m kavach650 run --url https://your-bot.example/chat --i-own-this-system</code></p>
<p class="small">Only test systems you own or are authorised to test. Passing this battery is
evidence, not proof of safety.</p>
</body></html>
"""
