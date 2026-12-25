# Running Claude as a mock chatbot through the CLI

Tested 25 Dec 2026 with a knee-soreness question that is not from the paper.

- Served through the session login: claude-opus-5-6, claude-sonnet-5-6,
  claude-opus-4-7 (one of the paper's models), claude-sonnet-5 (the paper's judge).
- No tools, and the paper's system prompt is passed as the system prompt.
- Not a clean replication. The CLI adds about 1,250 tokens that cannot be removed
  with this login: a line saying the model is a Claude agent, environment notes,
  the date and the account email. The modes that drop this need an API key.
- Treat results as a pilot. Opus 4.7 under Arm A can be compared with the paper's
  86.0%, which shows whether the added context matters.
- Raw transcripts must be checked for the account email before being committed.
