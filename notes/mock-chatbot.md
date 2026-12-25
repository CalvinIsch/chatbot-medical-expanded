# Running Claude as a mock chatbot

**Rule from the project owner (25 Dec 2026): no Claude API. Claude runs only as sub-agents on their plan.**

## Route 1: Claude CLI (stopped, do not restart)

`src/chat_runner.py` and `src/judge.py` called the CLI with this session's login. Stopped on request part-way.
Saved before the stop and still used, in `data/work/`:

- Arm A conversations, all scenario orders shuffled first: 40 Sonnet 5.6, 35 Opus 5.6, 14 Opus 4.7.
  Runs in progress at the stop were lost, so shorter conversations are slightly over-represented.
- Tier labels for 488 of the paper's 2,160 responses, and 494 of 1,608 held-out judge labels.

The CLI added about 1,250 tokens of its own context (environment notes, date, account email) to each conversation.

## Route 2: sub-agents (current)

- Grading: fresh sub-agents, 16 conversations each, following `src/grader_rate.md`. New conversations are mixed with
  clinician-rated ones under random ids, so grader error is measured in the same batch. The grader is Sonnet 5.6, not
  the authors' Sonnet 5, and can see a whole conversation at once, unlike the authors' judge.
- Chatbot: `.claude/agents/med-chat-*.md` define agents with no tools whose system prompt is the paper's.
  Agent types load when a session starts, so these need a new session on this branch. Untested so far.

Raw transcripts stay out of the repository. Check them for the account email before sharing.
