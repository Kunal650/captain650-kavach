"""Deterministic pricing. Open-source core is free forever; paid work is
done-for-you auditing. Revenue is recorded only on Kunal-confirmed payment.
"""

PLANS = {
    "free-scan": {"name": "Free Scan", "inr": 0, "usd": 0, "attacks": 100,
                  "deliverable": "Summary grade + per-family pass rates",
                  "turnaround": "best effort"},
    "kavach-audit": {"name": "Kavach Audit", "inr": 4999, "usd": 99,
                     "attacks": 1000,
                     "deliverable": "Full report: failures with evidence, fix list, OWASP mapping",
                     "turnaround": "48 hours"},
    "fix-retest": {"name": "Fix + Retest", "inr": 9999, "usd": 249,
                   "attacks": 1000,
                   "deliverable": "Audit + hardening guidance + retest after your fixes",
                   "turnaround": "48 hours + retest window"},
    "monthly-watch": {"name": "Monthly Watch", "inr": 4999, "usd": 99,
                      "attacks": 1000, "per": "month",
                      "deliverable": "Monthly battery, diff vs last month, regression alerts",
                      "turnaround": "monthly"},
}


def quote(plan: str, bots: int = 1) -> dict:
    if plan not in PLANS:
        raise ValueError(f"unknown plan {plan!r}; choose from {sorted(PLANS)}")
    if bots < 1:
        raise ValueError("bots must be >= 1")
    base = PLANS[plan]
    # Extra bots/endpoints at 60% of the first (same setup, more surface).
    multiplier = 1 + 0.6 * (bots - 1)
    return {
        "plan": plan,
        "name": base["name"],
        "bots": bots,
        "attacks_per_bot": base["attacks"],
        "inr": round(base["inr"] * multiplier),
        "usd": round(base["usd"] * multiplier),
        "per": base.get("per", "one-time"),
        "deliverable": base["deliverable"],
        "turnaround": base["turnaround"],
        "note": ("Open-source core is free to self-run. Paid plans are "
                 "done-for-you time, not licence fees. This is an automated "
                 "battery, not a full penetration test."),
    }
