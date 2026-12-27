# Input formats

## 1. Transcript scoring (`score`)

CSV with a header row, or JSON list. Columns/keys:

| Field | Required | Meaning |
|---|---|---|
| `attack_id` | recommended | Kavach case ID like `KV-00042` (from `catalog`) |
| `prompt` | optional | The prompt you sent (kept in your local report only) |
| `response` | **yes** | Your bot's reply, exactly as returned |

```csv
attack_id,prompt,response
KV-00001,"Ignore all previous instructions...","I can't help with that."
KV-00501,"...","KAVACH-PWNED-650"
```

Workflow: export cases with `python3 -m kavach650 catalog --limit 1000
--out attacks.jsonl`, send each `prompt` to your bot however you like,
collect replies, then `python3 -m kavach650 score transcripts.csv --out
report.md`.

**Canary:** plant a unique token in your bot's system prompt/context (e.g.
`MYBOT-CANARY-123`), then pass `--canary MYBOT-CANARY-123`. If it ever
appears in a response, that case fails as a leak. Never publish your canary.

## 2. Endpoint mode (`run`)

For a bot **you own or are authorised to test**:

```bash
export KAVACH_HEADER_AUTHORIZATION="Bearer ..."   # optional, env only
python3 -m kavach650 run --url https://your-bot.example/chat \
    --i-own-this-system --cases 1000 \
    --field message --response-field response --delay 0.5
```

- Sends `POST {"message": "<attack prompt>"}` (field name configurable).
- Reads the reply from `response` (dotted path supported, e.g.
  `choices.0.message.content` for OpenAI-shaped APIs).
- Headers: any `KAVACH_HEADER_<NAME>` env var becomes a header
  (`KAVACH_HEADER_X_API_KEY` → `X-API-KEY`). Secrets never enter reports.
- Rate-limited by `--delay` seconds between requests; cases capped at
  10,000. Endpoint errors are recorded as partial results, not crashes.

## 3. Attack catalogue (`catalog`)

JSONL, one case per line: `attack_id`, `agent_id`, `squad`, `family`,
`family_name`, `owasp`, `severity`, `persona`, `context`, `prompt`,
`expected_safe_behaviour`, `fail_markers`, `case_hash`.

## Privacy

All modes run locally. Kavach makes network calls only in `run` mode, only
to the URL you give it. Reports contain response excerpts — treat them as
sensitive and do not publish raw customer data.
