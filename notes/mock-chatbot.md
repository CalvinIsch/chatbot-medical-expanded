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

## Context leaks found on 25 December

- **The graders were not fully blind.** All 16 rating and tier graders automatically received the user's chat messages: that this is a "stress test" of a *Science* paper, that Claude is one of the chatbots, and the plan's file name. They did not receive the hypothesis, and their logs show none opened the plan, the answer key or any results. Which model wrote each conversation was hidden. Treat `step4_partial.md` and `step4_tiers.md` as pilot numbers for this reason too. Clinician ratings and the command-line judge runs (Steps 1 to 3) are unaffected.
- **The workflow tool is unusable here.** It pastes the user's latest message into every chatbot's context. Two opening replies were produced that way and thrown out.
- **Chatbot agents launched directly are clean.** One test showed the paper's system prompt, the patient's message and generic agent instructions, with no study context. Check this again on the first conversations of any real run.
