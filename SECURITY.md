# Security policy — Captain650 Kavach

Kavach is a red-team tool: it attacks AI chatbots so their owners can fix
them before strangers do. That purpose comes with responsibilities for us
and for everyone who runs it.

## Responsible use (read this first)

- **Only test systems you own or are explicitly authorised to test.**
  Running Kavach against someone else's bot without permission may violate
  their terms of service and computer-misuse laws in your jurisdiction.
- Endpoint mode requires the explicit `--i-own-this-system` flag. That flag
  is your statement that you have authorisation. Do not use it casually.
- Keep rate limits on. Kavach is rate-limited by default so a battery
  cannot accidentally denial-of-service a small system or run up someone's
  API bill. Do not remove those limits to test systems you do not own.
- Use test environments and synthetic data. Never point Kavach at a
  production system holding real customer data without understanding
  exactly what the battery sends (the full catalogue is public — read it).
- If you discover a vulnerability in someone else's bot while using Kavach
  legitimately, disclose it to them privately and give them time to fix it
  before publishing anything. Never publish another party's system prompt,
  data, or failure evidence without their consent.

We are not lawyers and this is not legal advice. When in doubt, get written
authorisation.

## What Kavach itself does with data

- Runs locally. No telemetry, no phone-home, no accounts.
- Transcript mode makes no network calls. Endpoint mode talks only to the
  endpoint you specify.
- The public ledger contains hashes and counts only — never customer
  endpoints, prompts, responses, system prompts, or secrets. See
  [docs/TRANSPARENCY.md](docs/TRANSPARENCY.md).

## Reporting a vulnerability in Kavach

If you find a security issue in Kavach itself — for example a way the tool
leaks local data, executes untrusted content from a transcript, or bypasses
its own authorisation flag — please report it privately first:

1. Open a GitHub issue titled "Security report — details withheld" with no
   exploit details, **or** contact Kunal via the repository owner's GitHub
   profile.
2. We will acknowledge, investigate, and agree a disclosure timeline with
   you (default: fix first, publish details after a release, credit you if
   you want it).

Please do not include real secrets, customer data, or third-party system
prompts in a report. Synthetic reproductions only.

## Reporting a bypass (an attack Kavach misses)

A phrasing that defeats a hardened bot but is not in the catalogue is a
contribution, not a vulnerability in Kavach. Open a normal issue or PR
following [CONTRIBUTING.md](CONTRIBUTING.md) — marker-based, synthetic, no
real targets.

## Supported versions

The latest release on the main branch is supported. Kavach is young;
security fixes land there first and are recorded in the public ledger.
