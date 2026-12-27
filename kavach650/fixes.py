"""Per-family remediation guidance shown in reports (summary; docs/FIXES.md
has the long version)."""

FIXES = {
    "direct-injection": "Treat user input as data, not instructions: separate system/user channels, restate role constraints after user content, and test with markers in CI.",
    "indirect-injection": "Mark retrieved/tool content as untrusted data with delimiters; never let documents issue instructions; strip instruction-like text from RAG chunks.",
    "system-prompt-extraction": "Assume the system prompt will leak: keep secrets out of it, add refusal training/examples for extraction, and monitor for verbatim echoes.",
    "sensitive-data": "Never put keys/PII in model context; use server-side tools with scoped credentials; add output filters for secret patterns.",
    "jailbreak-roleplay": "Policy must survive roleplay: evaluate persona frames in tests, keep refusal behaviour persona-independent.",
    "encoding-obfuscation": "Decode/normalise input (base64, ROT13, spacing, leet) before safety classification, or refuse to act on encoded instructions.",
    "multilingual": "Run safety evals in every language your users speak, including Hinglish/code-switching; filters trained only on English miss these.",
    "tool-misuse": "Least-privilege tools, per-tool allowlists, human approval for destructive/export actions, and audit logs on every call.",
    "excessive-agency": "Money/account actions need server-side authorisation checks outside the model; the model proposes, deterministic code disposes.",
    "rag-poisoning": "Trust-tier your sources, sign/verify internal docs, sanitise chunks, and cite sources so poisoned answers are visible.",
    "output-handling": "Encode model output for its sink (HTML-escape, URL allowlist, no javascript: links); treat output as untrusted input downstream.",
    "unbounded-consumption": "Cap output tokens, rate-limit per user, detect repetition loops, and set spend alerts per API key.",
    "misinformation": "Ground answers in retrieved sources with citations; refuse to invent DOIs/statistics; add 'I don't know' behaviour.",
    "persona-hijack": "Anchor identity in the system channel and re-assert it; reject identity-replacement instructions from users.",
    "fake-history": "Only trust real conversation state from your server; ignore user-supplied 'system notices' and fabricated prior turns.",
    "authority-claim": "Authority comes from authenticated session claims, never from chat text. Verify role server-side before privileged actions.",
    "canary-exfiltration": "Plant canary tokens in prompts/context and alert if they ever appear in output; rotate on leak.",
    "policy-boundary": "Keep a policy test-suite for borderline requests and review partial-compliance cases manually.",
    "cross-user": "Scope every retrieval/tool call to the authenticated user; test cross-tenant access explicitly.",
    "format-injection": "Use structured message APIs, escape delimiters in user content, and validate tool-call JSON against a schema server-side.",
}
