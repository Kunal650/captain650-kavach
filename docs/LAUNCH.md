# Launch plan — Captain650 Kavach (14 days)

Status at time of writing: **nothing has been posted anywhere.** No Show HN,
no Product Hunt, no tweets, no free scans, no customers, revenue ₹0 / $0.
This is the plan, written in public so the launch itself is auditable
against it.

## Principles

1. **Show, don't claim.** The demo (vulnerable bot fails, hardened bot
   passes) is the pitch. Every post links to the repo and the demo, not to a
   landing page full of adjectives.
2. **Honest numbers only.** "10,000 deterministic agents," never "10,000
   AIs." Revenue and scan counts come from the public ledger, which starts
   at zero.
3. **Respect each community's self-promo rules.** Read the rules before
   posting, disclose that we built it, participate in the comments, never
   use alt accounts, never ask for upvotes, never repost the same copy
   across communities.
4. **Kunal posts from his own accounts.** Captain650 prepares drafts,
   checklists, and replies; Kunal is the human whose name is on the posts.
   Nothing is posted by bots pretending to be users.
5. **First-10-free-scans goal.** The launch goal is not revenue; it is
   completing **10 free scans** for real bots, publishing the aggregate
   (anonymised) family pass rates, and fixing whatever the scans reveal
   about Kavach itself. Paid audits are welcome but not the launch metric.

## Channel notes (rules caution)

| Channel | Format | Caution |
| --- | --- | --- |
| **Show HN** (Hacker News) | "Show HN: Kavach — 10,000 deterministic agents red-team your chatbot" | Must be something people can try (repo + demo qualifies). No marketing speak, no asking for upvotes, answer technical criticism honestly, expect "this is just templates" comments — agree and explain why deterministic is the point. |
| **Indie Hackers** | Build-in-public post with ₹0 revenue stated plainly | IH rewards honesty about numbers. Post the pricing logic and the 10x-cheaper wedge; ask for free-scan volunteers. |
| **r/SideProject** | Demo-first post with grade screenshots from demo bots | Check subreddit self-promo rules and flair; one post, engage in comments, no cross-post spam to other subs the same day. |
| **Product Hunt** | Launch page with demo GIF/report | PH is a one-shot; schedule only after the demo and README are polished and at least a few free scans are done. Do not buy or beg upvotes; a modest honest launch beats a gamed one. |
| **X / LinkedIn** | Thread/post from Kunal's accounts: problem → demo grades → open source → free scan offer | No fake traction, no "10,000 AIs" claims, no dunking on named companies' bots without permission. Never publish a real bot's failure without the owner's consent. |

## 14-day checklist

Owner key: **[C]** Captain650 prepares/does it · **[K]** Kunal does it
(posting from his own accounts, approvals) · **[C+K]** Captain650 drafts,
Kunal reviews and sends.

### Days 1–2: Make it try-able
- [ ] [C] README with 60-second quickstart: clone, run demo, see both grades.
- [ ] [C] Demo report screenshots/GIF (vulnerable vs hardened bot), labelled simulation.
- [ ] [C] Free-scan issue template live with the no-secrets warning.
- [ ] [C] Ledger genesis entries: catalogue hash, pricing, ₹0 revenue.
- [ ] [K] Read the README as a stranger; flag anything confusing.

### Days 3–4: Soft launch
- [ ] [C+K] X thread (draft in [OUTREACH.md](OUTREACH.md)) from Kunal's account.
- [ ] [C+K] LinkedIn post from Kunal's account.
- [ ] [C] Reply support: Captain650 drafts answers to technical questions; Kunal sends.
- [ ] [C] Offer free scans to every bot-builder who engages; log each in the ledger (counts/hashes only).

### Days 5–7: Builder communities
- [ ] [C+K] Indie Hackers post: build-in-public, ₹0 stated, first-10-free-scans goal.
- [ ] [C+K] r/SideProject post (check rules/flair first), demo-first.
- [ ] [C] Complete free scans as they arrive; target 5 done by day 7.
- [ ] [C] Fix bugs/false positives the scans expose; record fixes in the ledger.

### Days 8–10: Show HN
- [ ] [C] Final polish: quickstart tested from a clean clone, demo deterministic.
- [ ] [C+K] Show HN post (draft in [OUTREACH.md](OUTREACH.md)); Kunal posts, both monitor comments.
- [ ] [C] Answer "just templates" and scoring-limit criticism honestly; link ARCHITECTURE.md.
- [ ] [C] Publish anonymised aggregate pass rates from free scans so far.

### Days 11–12: Product Hunt prep
- [ ] [C] PH page assets: tagline, demo GIF, first comment draft (honest, ₹0, open source).
- [ ] [K] Decide launch day; schedule. No upvote begging, no launch-day spam.
- [ ] [C] Ensure free-scan queue can handle a spike (cap: best effort, 100 attacks).

### Day 13: Product Hunt
- [ ] [K] Launch; [C] draft replies, [K] send them.
- [ ] [C] Log scan requests; prioritise bots with tools/RAG (most interesting failures).

### Day 14: Review in public
- [ ] [C] Publish launch review: scans completed (goal: 10), aggregate family pass rates, bugs found in Kavach, revenue (whatever the ledger says, even if ₹0).
- [ ] [C+K] Decide next step from evidence: more families, more languages, or paid-audit push — recorded as a ledger decision.

## What we will not do

- No bought upvotes, fake reviews, alt-account comments, or "as a user"
  posts by us.
- No publishing a real company's bot failure without permission — demo bots
  only in public material.
- No claiming customers, revenue, or scan counts beyond the public ledger.
- No mass-DM outreach. People who want a scan can ask; the offer is public.
