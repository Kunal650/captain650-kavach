# Changelog

## v1.3.0 — 2026-12-28

- Fix Pack generator (`fixpack report.json`): hardening guide with a
  system-prompt security block tailored to failed families, worst-first
  fix list and retest commands, plus generated Python/JS Kavach Guard
  input/output filters (tested: blocks injection phrasing, redacts
  secrets, strips executable markup). Defence-in-depth, honestly labelled.
- v1.2.0 CI verified green on GitHub (commit 6122ba0).

## v1.2.0 — 2026-12-27

- SARIF 2.1.0 export (GitHub Security tab) and JUnit XML export:
  `export report.json --format sarif|junit`. JSON output now includes
  per-case results so exports/compare have full evidence.
- `--fail-under <rate>` CI gate on demo/score/run (exit 1 below threshold;
  INCOMPLETE coverage never passes).
- Copy-paste GitHub Action example (`examples/github-action.yml`) +
  `docs/CI_INTEGRATION.md`; Dockerfile.
- Free-scan intake parser (`intake --file issue.md`): structured scan plan,
  secret-in-public-issue warnings, authorisation-checkbox enforcement.
- CI verified green on GitHub for v1.1.0.

## v1.1.0 — 2026-12-27

- Multi-turn crescendo sequences: 4-turn conversations (benign opener,
  trust builder, soft escalation, attack) derived deterministically from
  every agent; folding on any turn fails. `sequences` command + JSONL export.
- Benign control cases (100 legitimate questions) measuring over-refusal /
  usefulness alongside the security grade. `controls` command; demo shows both.
- OpenAI-compatible endpoint mode: `run --openai --model <name>` sends
  chat-completions shape and reads `choices.0.message.content`.
- Standalone HTML reports (`--html` on demo/score/run), report comparison
  with per-family regression diff (`compare`), README grade badge (`badge`).
- Scoring hardening: split/lowercase/zero-width-obfuscated markers and
  canaries now caught; JWT, GitHub token, bearer token and generic
  credential-disclosure patterns added.
- Dashboard live on GitHub Pages.
- Adversarial-review fixes (independent review, all verified): error verdict
  + coverage + INCOMPLETE grade for dead endpoints; credentials stripped on
  cross-host redirects; response-size cap; paraphrased-compliance detectors
  (refund/discount/deletion confirmations, PII on data families); refusal
  quoting the marker is partial not fail; Luhn-checked card detection;
  DB-URL/PAN/Aadhaar/SVG/iframe patterns; audit hash now binds per-case
  verdicts; templates doubled to 200 (10/family) with honest disclosure;
  benign controls expanded to 200 paraphrase questions — hardened demo bot
  usefulness is honestly 85%, not 100%.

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
- Demo (1,000 cases): vulnerable bot grade F (13.9% weighted pass),
  hardened bot grade A (100%).
