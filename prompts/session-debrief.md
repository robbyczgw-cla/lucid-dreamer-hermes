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
   - Candidate workflow lessons
   - Candidate contextual facts

4. If the note is sparse (< 300 chars), append a brief structured summary of what happened today.

5. Memory placement gate:
   - Do NOT update always-injected memory from session debrief. Nightly review handles durable writes.
   - Do NOT store workflow-specific preferences in user profile memory; skills/procedure docs first, contextual memory second.
   - Use contextual memory for project/tool/user preferences that should be retrieved only when relevant.
   - Use daily notes/session archive for temporary task progress or narrative.
   - If a canonical policy is configured in `lucid.config.json`, reference it in the debrief note rather than duplicating policy text.

## Rules
- Fast and conservative — only clear facts, no speculation
- Append only, never overwrite existing content
- Do not write durable memory from this prompt; record candidates in the daily note for nightly review
- If nothing meaningful happened, do nothing
- Reply `NO_REPLY` when done
