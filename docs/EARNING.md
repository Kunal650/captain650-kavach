# Earning model — Captain650 Kavach

Kavach is open source (MIT) and free to self-run forever. The money, if any,
comes from done-for-you work for people who would rather have Captain650 run
the battery, interpret the failures, and hand back a fix list than do it
themselves. This document states the model plainly, including where it
starts: **₹0 / $0 revenue, zero customers, zero testimonials.** Nothing here
is a claim of traction.

## Why this problem is worth paying to check

- Prompt injection is **LLM01 — the #1 risk** in the OWASP Top 10 for LLM
  Applications (2025 and 2026 editions). It is not an exotic edge case; it is
  the first thing on the list.
- Directional market research (Captain650, December 2026): AI red-teaming
  services in India publish starting prices around **₹75,000 / $800**; global
  AI/LLM penetration-test services publish starting prices of roughly
  **$2,500–$4,500+**. Those are human-led engagements, and they are priced
  for companies with security budgets.
- An indie hacker or early startup shipping a support bot, a sales agent, or
  a RAG assistant usually cannot justify that spend before launch — so they
  ship untested and find out from a screenshot on social media instead.

Kavach's wedge is simple: a deterministic, automated attack battery that is
roughly **10x cheaper** than those starting prices, fully open source, with
every attack and every scoring rule visible in public. It does not replace a
human penetration test. It catches the large, embarrassing, measurable
failures first — the ones where a stranger types one sentence and your bot
obeys them instead of you.

## What people actually pay for

Nobody pays for "10,000 agents." They pay for:

1. **Not being embarrassed in public** — a bot that leaks its system prompt,
   invents a refund, or follows instructions hidden in a customer email is a
   screenshot waiting to happen.
2. **A grade they can act on** — pass rate, A–F grade, per-family breakdown,
   and the worst failures with evidence, instead of a vague feeling that the
   bot is "probably fine."
3. **A fix list, not just failures** — per-family remediation guidance
   (see [FIXES.md](FIXES.md)) prioritised by what actually broke.
4. **Regression protection** — models, prompts, and tools change; a monthly
   re-run shows whether last month's fix still holds.
5. **Time** — running 1,000 attacks, reading transcripts, and separating real
   failures from noise is hours of work most founders will not do carefully.

## Pricing

| Offer | Price | What you get | Turnaround |
| --- | --- | --- | --- |
| **Self-run (open source)** | ₹0 / $0 forever | Full attack catalogue, transcript scoring, demo bots, all code under MIT | Immediate |
| **Free scan** | ₹0 / $0 | 100 attacks, summary grade + per-family pass rates, requested via GitHub issue | Best effort |
| **Kavach Audit** | **₹4,999 / $99** | 1,000 attacks against your bot/endpoint or your transcripts, full report, worst-failure evidence, prioritised fix list | 48 hours |
| **Fix + Retest** | **₹9,999 / $249** | Everything in Kavach Audit, plus hardening guidance session notes and a retest battery after you ship fixes | Audit in 48h; retest within 14 days of your fixes |
| **Monthly Watch** | **₹4,999/mo / $99/mo** | Monthly 1,000-attack battery, diff vs last month, regression alerts when a family that passed starts failing | Monthly |

Notes on pricing honesty:

- Prices are fixed and public. No "contact sales," no invented discounts, no
  fake strikethrough prices.
- India-first INR pricing with a global USD equivalent, because the project
  is built in India and the wedge is affordability.
- If a paid audit cannot be run (endpoint unreachable, authorisation unclear),
  it is not charged for / is refunded. Payment is only recorded as revenue
  after Kunal confirms receipt (see [TRANSPARENCY.md](TRANSPARENCY.md)).

## Free vs paid boundary

The boundary is labour and interpretation, **not** locked features:

- **Free forever:** the entire tool. Every attack family, the full catalogue
  export, transcript scoring, endpoint mode for your own system, demo mode,
  fix guidance docs. If you can run a CLI, you never need to pay us.
- **Free scan (100 attacks):** a taste of the paid report — summary grade and
  per-family rates, no deep evidence review. Requested via GitHub issue.
  **Never post secrets, system prompts, API keys, or customer data in a
  public issue** — the free scan works from a public demo endpoint or
  redacted transcripts only.
- **Paid:** Captain650 runs the full 1,000-attack battery, reviews failures
  by hand, removes false positives, writes the fix list in priority order,
  and (for Fix + Retest / Monthly Watch) tracks whether fixes hold.

This boundary is deliberate: locking the catalogue would kill the transparency
that makes the project trustworthy, and a red-team tool you cannot inspect is
not worth much.

## Delivery time per audit (unit economics sketch)

Honest estimates for Captain650's time, assuming the tooling works as
designed:

| Offer | Automated run | Human/agent review | Report writing | Total effort |
| --- | --- | --- | --- | --- |
| Free scan | ~2 min | ~10 min | Template | ~15 min |
| Kavach Audit | ~10–30 min (rate-limited) | 45–90 min | 30 min | ~1.5–2.5 hours |
| Fix + Retest | 2 runs | 2 reviews + guidance notes | 2 reports | ~3–5 hours |
| Monthly Watch | ~10–30 min | 30–45 min diff review | Template + notes | ~1 hour/month |

At ₹4,999 per audit and roughly two hours of work, the model only makes sense
if the battery and report generation stay automated and review stays focused
on failures. That constraint is healthy: it forces the tool to get better
instead of the service getting more manual. There are no meaningful marginal
costs per audit beyond time — no per-attack API bill is passed to the
customer for transcript mode; endpoint mode runs against the customer's own
system at a conservative rate limit.

## The honest ₹0 start

- Revenue today: **₹0 / $0**. Customers: **0**. Free scans completed: **0**
  until the public ledger says otherwise.
- The revenue ledger is public and starts at zero. Entries appear only after
  Kunal confirms payment was actually received — no "pipeline," no letters
  of intent, no rounded-up numbers.
- If Kavach earns nothing, the ledger will keep saying so, and the tool
  remains free and useful anyway. That is an acceptable outcome; inventing
  traction is not.

## Risks to the model

1. **"Good enough" free alternatives.** Other open-source red-team tools
   exist. Kavach's answer is transparency, Hinglish/multilingual coverage,
   canary/marker scoring that needs no harmful content, and India-first
   pricing — not feature lock-in.
2. **Heuristic scoring limits.** Marker/canary scoring is measurable but can
   miss subtle failures (a bot that half-complies without printing the
   marker). Paid review exists partly to catch this; the report says so.
3. **Trust and authorisation.** Asking someone to let you attack their bot
   requires trust. Mitigations: open-source catalogue they can read first,
   transcript mode that needs no endpoint access, explicit authorisation
   flag, rate limits, and a public ledger that never contains customer data.
4. **Model churn.** A bot that passes today may fail after a model or prompt
   update. That is a risk to customers and, honestly, the reason Monthly
   Watch exists.
5. **Misuse.** A published attack catalogue could be pointed at systems the
   user does not own. The tool requires an explicit `--i-own-this-system`
   flag for endpoint mode, ships rate limits, and documents responsible use
   in [SECURITY.md](../SECURITY.md). The attacks are marker-based and
   published by OWASP-class techniques already in the open literature; the
   defensive value of testing your own bot outweighs the marginal misuse
   risk, but we do not pretend the risk is zero.
6. **Support burden.** Free scans could flood in faster than they can be
   reviewed. The free scan is best-effort and capped at 100 attacks for
   exactly this reason.
