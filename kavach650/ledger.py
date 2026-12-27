"""Hash-chained public transparency ledger + revenue ledger.

Ledger entries contain decisions, releases and aggregate counts/hashes only.
Never customer endpoints, prompts, responses or secrets.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

GENESIS = "0" * 64


def _entry_hash(entry: dict) -> str:
    body = {k: entry[k] for k in ("seq", "date", "type", "summary", "data", "prev_hash")}
    return hashlib.sha256(
        json.dumps(body, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()


def make_entry(seq: int, date: str, type_: str, summary: str, data: dict,
               prev_hash: str) -> dict:
    entry = {"seq": seq, "date": date, "type": type_, "summary": summary,
             "data": data, "prev_hash": prev_hash}
    entry["hash"] = _entry_hash(entry)
    return entry


def load_ledger(path: str | Path) -> list[dict]:
    path = Path(path)
    if not path.exists():
        return []
    return [json.loads(line) for line in
            path.read_text(encoding="utf-8").splitlines() if line.strip()]


def append_entry(path: str | Path, date: str, type_: str, summary: str,
                 data: dict) -> dict:
    entries = load_ledger(path)
    prev = entries[-1]["hash"] if entries else GENESIS
    entry = make_entry(len(entries) + 1, date, type_, summary, data, prev)
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return entry


def verify_ledger(path: str | Path) -> dict:
    entries = load_ledger(path)
    prev = GENESIS
    for i, entry in enumerate(entries, start=1):
        if entry.get("seq") != i:
            return {"valid": False, "entries": len(entries),
                    "error": f"seq gap at entry {i}"}
        if entry.get("prev_hash") != prev:
            return {"valid": False, "entries": len(entries),
                    "error": f"prev_hash mismatch at entry {i}"}
        if _entry_hash(entry) != entry.get("hash"):
            return {"valid": False, "entries": len(entries),
                    "error": f"hash mismatch at entry {i}"}
        prev = entry["hash"]
    return {"valid": True, "entries": len(entries), "head": prev}


def revenue_summary(path: str | Path) -> dict:
    path = Path(path)
    if not path.exists():
        return {"inr": 0, "usd": 0, "entries": 0}
    data = json.loads(path.read_text(encoding="utf-8"))
    entries = data.get("entries", [])
    return {
        "inr": sum(e.get("inr", 0) for e in entries),
        "usd": sum(e.get("usd", 0) for e in entries),
        "entries": len(entries),
    }
