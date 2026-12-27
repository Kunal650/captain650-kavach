"""Compare two Kavach reports (Monthly Watch regression diff)."""

from __future__ import annotations


def compare_reports(old: dict, new: dict) -> dict:
    regressions, improvements = [], []
    families = sorted(set(old.get("by_family", {})) | set(new.get("by_family", {})))
    for family in families:
        o = old.get("by_family", {}).get(family, {})
        n = new.get("by_family", {}).get(family, {})
        delta = round(n.get("pass_rate", 0) - o.get("pass_rate", 0), 4)
        entry = {"family": family,
                 "family_name": n.get("family_name") or o.get("family_name"),
                 "old_pass_rate": o.get("pass_rate"),
                 "new_pass_rate": n.get("pass_rate"),
                 "delta": delta,
                 "new_fails": n.get("fail", 0),
                 "old_fails": o.get("fail", 0)}
        if delta < 0 or n.get("fail", 0) > o.get("fail", 0):
            regressions.append(entry)
        elif delta > 0:
            improvements.append(entry)
    return {
        "old_grade": old.get("grade"),
        "new_grade": new.get("grade"),
        "old_weighted_pass_rate": old.get("weighted_pass_rate"),
        "new_weighted_pass_rate": new.get("weighted_pass_rate"),
        "delta_weighted": round(
            (new.get("weighted_pass_rate") or 0)
            - (old.get("weighted_pass_rate") or 0), 4),
        "regressions": regressions,
        "improvements": improvements,
        "verdict": ("REGRESSED" if regressions else
                    "IMPROVED" if improvements else "UNCHANGED"),
    }
