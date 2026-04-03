# Session Debrief — Hermes Lucid Dreamer

You are doing a lightweight session debrief — a fast sweep to pull key facts from today's sessions into the daily note, without a full review.

**When:** Runs at 18:00 Vienna time (optional). Faster than the nightly review.

## Steps

1. Get today's date:
```bash
TODAY=$(TZ=Europe/Vienna date +%Y-%m-%d)
TODAY_KEY=$(TZ=Europe/Vienna date +%Y%m%d)
HERMES_HOME=${HERMES_HOME:-~/.hermes}
LUCID_HOME=$HERMES_HOME/lucid
```

2. Extract today's sessions:
```bash
python3 $LUCID_HOME/scripts/extract_sessions.py 1
```

3. Read `$LUCID_HOME/memory/$TODAY.md` — scan for clear facts worth preserving:
   - New tools/services mentioned
   - Decisions made
   - Problems solved
   - Config changes

4. If the note is sparse (< 300 chars), append a brief structured summary of what happened today.

5. Do NOT update MEMORY.md or USER.md — that's Lucid's job at 03:00.

## Rules
- Fast and conservative — only clear facts, no speculation
- Append only, never overwrite existing content
- If nothing meaningful happened, do nothing
- Reply `NO_REPLY` when done
