#!/usr/bin/env python3
"""Extract facts from Hermes JSONL sessions into daily notes for Lucid Dreamer."""
import json
import os
import sys
from pathlib import Path
from datetime import datetime, timedelta

HERMES_HOME = Path(os.environ.get("HERMES_HOME", Path.home() / ".hermes"))
LUCID_HOME = Path(os.environ.get("LUCID_HOME", HERMES_HOME / "lucid"))
SESSIONS_DIR = HERMES_HOME / "sessions"
MEMORY_DIR = LUCID_HOME / "memory"


def extract_day(date_str: str) -> str:
    """Extract session content for a given date (YYYYMMDD prefix match)."""
    sessions = sorted(SESSIONS_DIR.glob(f"{date_str}*.jsonl"))
    if not sessions:
        return None

    turns = []
    for session_file in sessions:
        session_turns = []
        try:
            with open(session_file) as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        msg = json.loads(line)
                        role = msg.get("role", "")
                        content = msg.get("content", "")
                        # Only user and assistant text turns
                        if role not in ("user", "assistant"):
                            continue
                        if not isinstance(content, str):
                            continue
                        if len(content.strip()) < 20:
                            continue
                        # Skip pure tool-result noise
                        if content.startswith("{") and len(content) > 200:
                            continue
                        session_turns.append(f"**{role.upper()}:** {content[:600]}")
                    except json.JSONDecodeError:
                        continue
        except Exception as e:
            print(f"  Warning: could not read {session_file}: {e}", file=sys.stderr)
            continue

        if session_turns:
            turns.append(f"### Session: {session_file.stem}\n\n" + "\n\n".join(session_turns))

    if not turns:
        return None

    readable_date = datetime.strptime(date_str, "%Y%m%d").strftime("%Y-%m-%d")
    return f"# Hermes Sessions — {readable_date}\n\n" + "\n\n---\n\n".join(turns)


def main():
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    MEMORY_DIR.mkdir(parents=True, exist_ok=True)

    today = datetime.now()
    written = 0
    skipped = 0

    for i in range(days):
        day = today - timedelta(days=i)
        date_key = day.strftime("%Y%m%d")
        note_path = MEMORY_DIR / f"{day.strftime('%Y-%m-%d')}.md"

        if note_path.exists() and note_path.stat().st_size > 200:
            skipped += 1
            print(f"  Skip (exists): {note_path.name}")
            continue

        content = extract_day(date_key)
        if content:
            note_path.write_text(content)
            written += 1
            print(f"  Wrote: {note_path.name} ({len(content)} chars)")
        else:
            print(f"  No sessions: {day.strftime('%Y-%m-%d')}")

    print(f"\nDone — {written} written, {skipped} skipped.")


if __name__ == "__main__":
    main()
