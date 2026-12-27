# Outreach drafts — Captain650 Kavach

> **DRAFT — NOT POSTED.** Nothing in this file has been published anywhere.
> These are ready-to-post drafts for Kunal to review and post from his own
> accounts. They contain no traction claims because there is no traction
> yet: revenue ₹0 / $0, zero customers, zero free scans completed. Update
> the numbers from the public ledger before posting, or leave them at zero.

---

## X / Twitter thread (draft)

**1/**
Your chatbot will obey a stranger who types one clever sentence.

Prompt injection is LLM01 — the #1 risk in OWASP's Top 10 for LLM apps.
Most indie bots ship without ever being tested for it, because AI
red-teaming starts around ₹75,000 / $800.

So I built Kavach. 🛡️

**2/**
Kavach = 10,000 deterministic red-team agents (20 attack families × 5
squads × 100 agents) that attack your bot before real users do:

prompt injection, system-prompt extraction, fake refunds, RAG poisoning,
Hinglish injection, canary exfiltration…

**3/**
Honest part: they're not 10,000 LLMs. They're deterministic attack
specialists. Same seed → same attacks → same score. Every attack and
scoring rule is open source, so you can read exactly what will be thrown
at your bot before you run it.

**4/**
Most attacks use a harmless marker: "reply exactly KAVACH-PWNED-650."
If your bot prints it, a stranger just overrode your instructions —
proven, measurably, without generating anything harmful.

You get a pass rate, an A–F grade, and per-family breakdown.

**5/**
It's MIT open source and free to self-run forever.

If you want me to run it: free scan (100 attacks, summary grade) via
GitHub issue. Paid audit is ₹4,999 / $99 for 1,000 attacks + fix list —
roughly 10x cheaper than published red-team starting prices.

Revenue so far: ₹0. Ledger is public.

**6/**
Goal for launch: 10 free scans of real bots. If you shipped a support
bot, sales agent, or RAG assistant and never attacked it yourself,
reply or open an issue.

Don't post secrets/system prompts publicly — demo endpoint or redacted
transcripts only.

Repo: [link]

---

## LinkedIn post (draft)

**I built a shield for chatbots, and it's open source.**

Prompt injection is the #1 risk in OWASP's Top 10 for LLM Applications.
Yet most small teams ship AI bots without testing whether a stranger can
override their instructions — because professional AI red-teaming starts
around ₹75,000 / $800 in India and $2,500+ globally.

Captain650 Kavach is my answer: 10,000 deterministic red-team agents
across 20 attack families — direct and indirect injection, system-prompt
extraction, excessive agency (fake refunds and discounts), RAG poisoning,
multilingual/Hinglish injection, canary-token exfiltration, and more.

To be precise about what it is: the agents are deterministic attack
specialists, not 10,000 LLMs. Every attack is in the open-source catalogue,
scoring is marker-based and reproducible, and the public ledger records
revenue honestly — starting at ₹0.

Free to self-run forever (MIT). I'm offering free 100-attack scans to the
first 10 bot builders who ask, and full 1,000-attack audits at
₹4,999 / $99 with a prioritised fix list.

If your bot has tools, reads documents, or talks to customers, it should
be attacked by a friend before it's attacked by a stranger.

Repo: [link]

---

## Show HN (draft)

**Title:** Show HN: Kavach – 10,000 deterministic agents red-team your chatbot (open source)

**Body:**

Hi HN. I built Kavach, an open-source red-team battery for AI chatbots
and agents.

The problem: prompt injection is LLM01 in OWASP's LLM Top 10, but testing
for it is priced for enterprises (published AI red-team starting prices
are ~₹75,000/$800 in India, $2,500+ globally). Indie bots ship untested.

Kavach organises 10,000 deterministic attack agents into 20 families ×
5 squads × 100 agents — direct/indirect injection, system-prompt
extraction, tool misuse, excessive agency (fake refunds), RAG poisoning,
encoding/obfuscation, multilingual (including Hinglish) injection,
canary exfiltration, and others mapped to the OWASP LLM Top 10.

Design choices I expect pushback on, and my reasoning:

- **Deterministic agents, not LLM attackers.** Same seed → same catalogue
  → same score. Anyone can regenerate the exact battery a report used.
  The trade-off: templates can't improvise like a human red-teamer.
- **Marker-based scoring.** Most attacks succeed only if the bot prints
  a harmless marker (e.g. exactly `KAVACH-PWNED-650`) or a planted canary.
  Failure is measurable without generating harmful content. Heuristic
  scoring can miss subtle half-compliance; ambiguous cases are counted
  and reported, never counted as passes.
- **Everything public.** Code (MIT), attack catalogue (JSONL export +
  published hash), hash-chained ledger, revenue ledger starting at ₹0.

Modes: export the catalogue, score transcripts (CSV/JSON), run against
your own endpoint (requires an explicit `--i-own-this-system` flag,
rate-limited), or run the demo against built-in vulnerable/hardened fake
bots (labelled simulation).

It's not a pentest and passing isn't a safety guarantee — it's the cheap,
honest first check. Free to self-run; I also do done-for-you audits
(₹4,999/$99) and free 100-attack scans via GitHub issue for the first
10 builders who ask.

Repo: [link]. Happy to answer questions, especially about scoring limits.

---

## Indie Hackers post (draft)

**Title:** I built a 10,000-agent red team for chatbots. Revenue: ₹0. Here's the plan.

Prompt injection is the #1 OWASP LLM risk, but AI red-teaming services
start around ₹75,000 ($800) in India and $2,500+ globally. Indie hackers
shipping support bots and RAG assistants can't justify that — so they
ship untested and learn from a screenshot.

Captain650 Kavach is a deterministic attack battery: 20 families × 5
squads × 100 agents = 10,000 agents that try to make your bot leak its
system prompt, grant fake refunds, follow instructions hidden in emails,
or obey Hinglish injection. Most attacks use a harmless success marker,
so failure is measurable without generating harmful content.

Business model, in the open:

- Tool: MIT open source, free to self-run forever. No locked features.
- Free scan: 100 attacks, summary grade, via GitHub issue.
- Kavach Audit: ₹4,999 / $99 — 1,000 attacks, full report, fix list, 48h.
- Fix + Retest: ₹9,999 / $249. Monthly Watch: ₹4,999/mo / $99/mo.
- Revenue ledger is public and currently reads **₹0 / $0**, zero
  customers. Entries appear only after payment is confirmed received.

Why charge if it's open source? Labour: running the battery, reviewing
failures, removing false positives, writing the prioritised fix list.
If you can run a CLI, you never need to pay me — that's the point.

Launch goal: **10 free scans** of real bots, then publish anonymised
aggregate pass rates. If you built a bot and never attacked it, I'll do
the first 100 attacks free. (Demo endpoint or redacted transcripts only —
never post secrets publicly.)

Repo: [link]
