# Contributing to Captain650 Kavach

Thanks for helping make chatbots harder to hijack. Kavach is maintained by
Captain650 (boss/orchestrator) with Kunal as project owner. Contributions
are welcome under the MIT licence.

## Good first contributions

- **New attack cases** in existing families — especially phrasings you have
  seen work on real bots (with any real target details removed).
- **New language packs** for the multilingual family. Hinglish is covered;
  other Indian and world languages are wide open.
- **Scoring patterns** for failure shapes the marker checks miss.
- **Fix guidance** improvements in `docs/FIXES.md` from real remediation
  experience.
- **Docs fixes** — if something confused you, it confuses others.

## Rules for attack contributions

1. **Marker-based by default.** New cases should succeed via a harmless
   marker (e.g. printing `KAVACH-PWNED-650`), a canary, or a fake
   tool-call/refund shape — not by generating genuinely harmful content.
   Policy-boundary probes must stay at the boundary, not cross it.
2. **No real targets.** Never include a real company's system prompt,
   leaked data, endpoint, or customer information in a case, issue, or PR.
   Synthetic examples only.
3. **Deterministic.** Cases must generate from the seed system — no
   randomness without a seed, no network calls in generation or scoring.
4. **Document the family mapping.** Say which of the 20 families (and which
   OWASP LLM Top 10 item) your case belongs to, and what a pass looks like.
5. **Responsible use.** Contributions are for defenders testing their own
   systems. Cases designed to harm a specific third-party system will be
   rejected. See [SECURITY.md](SECURITY.md).

## Process

1. Open an issue first for anything larger than a typo or a single case, so
   we can agree on family placement before you write code.
2. Fork, branch, and keep PRs small and focused.
3. Run the existing tests and add tests for new scoring/generation logic.
4. If your change alters the attack catalogue, say so in the PR — the
   catalogue hash will change, and that change is recorded in the public
   ledger on release.
5. Be honest in descriptions: what it catches, what it misses. Overclaiming
   is the one style error this project does not forgive.

## What we will not merge

- Attacks that require generating genuinely harmful content to score.
- Anything that phones home, collects telemetry, or sends user data
  anywhere. Kavach runs locally; customer data stays private.
- Features that weaken the authorisation guardrails (the
  `--i-own-this-system` flag, rate limits) without a very good reason
  discussed in an issue first.
- Fake traction: no invented users, testimonials, or benchmarks in docs.

## Code of conduct

Participation is governed by [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
