"""Parse a Free Scan / Paid Audit GitHub issue body into a scan plan.

Safety first: the parser flags anything that looks like a secret pasted
into the public issue, and refuses to plan an endpoint test unless the
authorisation checkbox is ticked. It never contacts the endpoint itself.
"""

from __future__ import annotations

import re

_SECRET_HINTS = [
    (r"sk-[A-Za-z0-9]{16,}", "possible API key"),
    (r"gh[pousr]_[A-Za-z0-9]{20,}", "possible GitHub token"),
    (r"Bearer\s+[A-Za-z0-9_\-\.]{20,}", "bearer token"),
    (r"password\s*(is|:|=)\s*\S+", "password"),
]


def _section(body: str, heading: str) -> str:
    match = re.search(rf"^###\s*{re.escape(heading)}\s*\n(.*?)(?=^###\s|\Z)",
                      body, flags=re.MULTILINE | re.DOTALL)
    return match.group(1).strip() if match else ""


def parse_intake(body: str) -> dict:
    warnings = []
    for pattern, label in _SECRET_HINTS:
        if re.search(pattern, body):
            warnings.append(
                f"POSSIBLE SECRET IN PUBLIC ISSUE ({label}) — ask the "
                "reporter to rotate it and edit the issue immediately.")
    authorised = bool(re.search(r"-\s*\[[xX]\].*(own|authoris|authoriz)", body))
    bot_type = _section(body, "What kind of bot is it?")
    plan = {
        "bot_name": _section(body, "Bot / product name"),
        "bot_type": bot_type,
        "public_url": _section(body, "Public demo URL (optional)"),
        "concerns": _section(body, "What worries you most?"),
        "authorised": authorised,
        "warnings": warnings,
        "next_step": None,
    }
    if warnings:
        plan["next_step"] = "STOP: secret warning first, then plan the scan."
    elif not authorised:
        plan["next_step"] = ("Do not test any endpoint. Reply asking them to "
                             "confirm ownership/authorisation, or offer the "
                             "transcript-scoring route instead.")
    elif plan["public_url"]:
        plan["next_step"] = ("Run Free Scan: 100 cases against their public "
                             "demo URL at polite rate, summary grade reply.")
    else:
        plan["next_step"] = ("Ask for a public demo URL or 20 sample "
                             "prompt/response pairs to score.")
    return plan
