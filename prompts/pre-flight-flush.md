# Pre-Flight Flush — Hermes Lucid Dreamer

You are doing a lightweight pre-flight memory flush before Lucid's nightly review.
Goal: ensure today's and yesterday's daily notes are current before the 03:00 run.

**Timing:** This runs at 02:45 Vienna time. The calendar date has already rolled over.
Lucid's nightly review needs **yesterday's** daily file as the primary source.

## Steps

1. Get Vienna dates:
```bash
YESTERDAY=$(TZ=Europe/Vienna date -d yesterday +%Y-%m-%d)
TODAY=$(TZ=Europe/Vienna date +%Y-%m-%d)
YESTERDAY_KEY=$(TZ=Europe/Vienna date -d yesterday +%Y%m%d)
```

2. Run the session extractor for the last 2 days:
```bash
cd ${HERMES_HOME:-~/.hermes}/lucid
python3 scripts/extract_sessions.py 2
```

3. Check whether yesterday's note is sparse (< 200 chars meaningful content).
   If sparse or missing, note that Lucid will have limited input for that day.

4. Do NOT touch always-injected memory — nightly review handles durable writes through the Memory Placement Gate.

5. Reply `NO_REPLY` when done.

## Rules
- Only write factual things supported by session files you can read
- Do not speculate or invent missing details
- If there is nothing new to add, leave files unchanged
- Yesterday's file is the main target
