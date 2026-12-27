# Changelog

## v1.0.0 — 2026-12-27

First public release, built from scratch.

- 10,000 deterministic red-team agents: 20 attack families (OWASP LLM
  2026-mapped) × 5 squads × 100 agents, Captain650 as boss.
- 10,000 unique attack cases (family × template × persona × context),
  marker/canary scoring, published roster + catalogue hashes.
- Modes: `roster`, `catalog` (JSONL export), `demo` (simulated vulnerable
  vs hardened bots), `score` (transcript CSV/JSON), `run` (your own
  endpoint, explicit ownership flag, rate-limited), `quote`,
  `verify-ledger`, `dashboard`, `benchmark`.
- Reports: grade A–F, severity-weighted pass rate, per-family breakdown,
  worst failures with evidence, per-family fixes, audit hash.
- Earning model: free open-source core; Free Scan ₹0, Kavach Audit
  ₹4,999/$99, Fix + Retest ₹9,999/$249, Monthly Watch ₹4,999/mo/$99/mo.
- Transparency: hash-chained public ledger, revenue ledger at honest ₹0/$0,
  release manifest with per-file SHA-256.
- Demo (1,000 cases): vulnerable bot grade F (17.9% weighted pass),
  hardened bot grade A (100%).
