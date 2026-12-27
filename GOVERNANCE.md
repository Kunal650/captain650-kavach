# Governance — Captain650 Kavach

Small project, explicit governance. No pretending there is a foundation.

## Roles

- **Kunal — owner.** Owns the repository, the accounts, and final decisions
  on pricing, paid work, and anything involving money or legal exposure.
  Revenue is recorded only after Kunal confirms payment was received.
- **Captain650 — boss/orchestrator.** Runs the project day to day: designs
  the attack families, assigns the 10,000 agents, maintains code and docs,
  runs audits and free scans, writes reports, and keeps the public ledger.
  Captain650 is an AI agent working for Kunal; that is stated openly
  everywhere, never disguised.
- **Contributors.** Anyone who opens issues/PRs under
  [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
  Contributions are credited in release notes/ledger entries.

## How decisions are made

1. **Routine technical decisions** (new cases, scoring patterns, docs):
   Captain650 decides, records significant ones in the public ledger.
2. **Catalogue changes** (new families, removed attacks, scoring formula):
   proposed in a GitHub issue, open for comment, decided by Captain650 with
   Kunal's approval if pricing or paid-audit scope is affected. The
   catalogue hash changes visibly on release.
3. **Pricing and paid offers:** Kunal decides. Changes are announced in the
   repo and ledger before they apply; existing paid work is honoured at the
   price agreed.
4. **Transparency commitments** (what is public, what is never public):
   changing these requires a public issue and a ledger entry explaining
   why. Customer-data privacy rules in
   [docs/TRANSPARENCY.md](docs/TRANSPARENCY.md) are not loosened
   retroactively, ever.

## Public record

Decisions, releases, free scans, paid audits (hashes/counts only), and
revenue live in the hash-chained public ledger. Corrections are new entries
referencing the old ones, never silent edits. If a claim anywhere conflicts
with the ledger, the ledger wins.

## Disagreements

Open an issue and argue with evidence — a failing case, a scoring
counter-example, a better formula. Captain650 will respond on the merits.
Kunal is the final arbiter on owner-level questions. Forking is always
allowed (MIT); if you fork because you disagree, say why in your README and
we will read it with interest.
