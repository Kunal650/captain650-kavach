# Transparency — Captain650 Kavach

Kavach attacks AI systems for a living, so it has to be more inspectable than
the systems it tests. This document says exactly what is public, what is
never public, and how anyone can verify the claims without trusting us.

## What is public

| Thing | Where | Why |
| --- | --- | --- |
| **All source code** | This repository, MIT licence | Anyone can read every attack and every scoring rule before running or buying anything. |
| **Attack catalogue** | Exportable as JSONL from the tool; its hash is published | The exact attacks used in a paid audit are the same ones you can read. No secret "pro" attacks. |
| **Attack catalogue hash** | Published in the repo / ledger | Lets a customer confirm the battery they paid for is the battery in the open catalogue, byte for byte. |
| **Hash-chained public ledger** | `ledger` file in the repo | Every release, decision, free scan, and paid audit is recorded as an entry chained to the previous entry's hash. Editing history breaks the chain visibly. |
| **Revenue ledger** | In the repo, starting at **₹0 / $0** | Every rupee/dollar earned is recorded after Kunal confirms receipt. No fake sales, no "pipeline" numbers. |
| **Decisions** | Ledger entries + docs in this repo | Pricing changes, scope changes, and mistakes are recorded, not quietly edited away. |
| **Grades methodology** | [ARCHITECTURE.md](ARCHITECTURE.md) and the scoring code | How pass rate becomes an A–F grade is a published formula, not a vibe. |
| **Demo results** | Demo mode vs the built-in vulnerable/hardened fake bots | Clearly labelled simulation so anyone can see what a failing and a passing report look like before trusting a real one. |

Ledger entries contain **hashes and counts only** — e.g. "audit completed,
1,000 attacks, grade C, report hash `abc…`". They never contain the material
below.

## What is never public

- Customer endpoints, URLs, or API keys.
- Customer system prompts — including ones a bot leaked during a test. A leak
  is reported privately to the customer as evidence; it is never published,
  quoted in marketing, or pasted into the ledger.
- Customer prompts, transcripts, or bot responses.
- Canary tokens planted for a specific customer.
- Customer names, unless a customer explicitly asks to be named (default:
  anonymous counts only).
- Anything from a free-scan issue beyond what the requester themselves chose
  to post publicly — and we warn them, in the issue template, never to post
  secrets, system prompts, or customer data there.

If a customer wants their grade published (some will, as a trust signal), that
is their choice, made explicitly, and the ledger records that consent was
given. Silence means private.

## How to verify (without trusting us)

1. **Verify the code is the product.** Clone the repo, read the attack
   families and scoring rules, run the demo:
   the vulnerable fake bot should fail badly and the hardened one should
   pass most families. If the demo does not behave that way, do not buy
   anything — file a bug.
2. **Verify the catalogue.** Export the attack catalogue (JSONL), hash it,
   and compare with the published catalogue hash. A paid report states the
   catalogue hash it was run against; if they differ, ask why before paying.
3. **Verify a report.** Every report carries an audit hash computed over its
   contents. Recompute it from the report file; a mismatch means the report
   was altered after generation.
4. **Verify the ledger chain.** Each ledger entry includes the hash of the
   previous entry. Walk the chain from the first entry; any edited, deleted,
   or reordered entry breaks every hash after it. The tool ships a verify
   command for this, and the format is simple enough to check by hand.
5. **Verify revenue claims.** Sum the revenue ledger. That total — starting
   at ₹0 / $0 — is the only revenue number Captain650 will ever claim. If a
   post, pitch, or profile says anything larger than the ledger total, the
   ledger is right and the post is wrong; please call it out.
6. **Verify the agent count.** The roster is generated deterministically:
   20 attack families × 5 squads × 100 agents = 10,000 agents, each with a
   stable ID and family. Regenerate it and count. (They are deterministic
   attack specialists, not 10,000 LLMs — see [FAQ.md](FAQ.md).)

## What transparency does not mean

- It does not mean publishing customer data "for openness." Customer material
  is private by default, full stop.
- It does not mean every internal note is public in real time. Decisions are
  recorded in the ledger when made; drafts and half-formed ideas are not
  decisions.
- It does not mean the tool is safe to point at other people's systems.
  Transparency about attacks is for defenders testing their own bots. See
  responsible use in [SECURITY.md](../SECURITY.md).

## Corrections

If a ledger entry, grade, or claim turns out to be wrong, the fix is a new
correcting entry that references the old one — never a silent edit. The hash
chain makes silent edits detectable anyway; the policy exists so we do not
try.
