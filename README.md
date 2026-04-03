# Lucid Dreamer for Hermes 🧠

**Nightly memory reasoning for [Hermes Agent](https://github.com/NousResearch/hermes-agent) — background session review, pattern detection, and autonomous memory improvement.**

> "Your AI sleeps. Lucid dreams."

---

## What It Does

Lucid Dreamer runs nightly while you sleep. It:

1. **Extracts** the last 7 days of Hermes sessions into readable daily notes
2. **Reviews** them against your long-term `MEMORY.md` and `USER.md`
3. **Auto-applies** high-confidence facts (versions, ports, project status)
4. **Flags** ambiguous updates for your morning approval
5. **Detects contradictions** between what Hermes remembers and what actually happened
6. **Sends a morning report** via Telegram (or your configured platform)

### Core Philosophy — No-DB Architecture
- ✅ No vector databases
- ✅ No external APIs (beyond your existing LLM)
- ✅ No embeddings
- ✅ Just prompts, a cron job, and Markdown files

---

## Compatibility

Works alongside [Holographic Memory Plugin](https://github.com/NousResearch/hermes-agent/tree/main/plugins/memory/holographic) — Lucid handles nightly reasoning, Holographic handles live in-session recall. They don't conflict.

---

## Installation

```bash
# 1. Clone into your Hermes home
git clone https://github.com/YOUR_USERNAME/lucid-dreamer-hermes \
  ~/.hermes/lucid

# 2. Copy example config
cp ~/.hermes/lucid/lucid.config.example.json ~/.hermes/lucid/lucid.config.json

# 3. Edit config (set your timezone, delivery platform, etc.)
nano ~/.hermes/lucid/lucid.config.json

# 4. (Optional) Enable Holographic memory plugin
# Add to ~/.hermes/config.yaml under memory:
#   provider: holographic

# 5. Test the session extractor
python3 ~/.hermes/lucid/scripts/extract_sessions.py 7

# 6. Set up cron jobs (see below)
```

---

## Cron Schedule (Recommended)

| Time (Vienna) | Job | Prompt |
|---|---|---|
| 02:45 | Pre-flight flush | `prompts/pre-flight-flush.md` |
| 03:00 | Nightly review | `prompts/nightly-review.md` |
| 18:00 | Session debrief (optional) | `prompts/session-debrief.md` |

Set up via Hermes cron system:

```
# In Hermes, ask:
"Set up a cron job at 03:00 Vienna time using prompts/nightly-review.md from ~/.hermes/lucid/"
```

---

## Configuration

Copy `lucid.config.example.json` to `lucid.config.json` and edit:

```json
{
  "version": "1.0.0",
  "timezone": "Europe/Vienna",
  "review_window_days": 7,
  "auto_apply": {
    "enabled": true,
    "safe_categories": ["infrastructure", "versions", "ports", "paths"]
  },
  "delivery": {
    "platform": "telegram",
    "morning_report": true
  },
  "confidence_threshold": 0.85
}
```

### Auto-Apply Safety Rules

**Always safe to auto-apply:**
- Infrastructure facts (versions, ports, paths, cron IDs)
- Service deletions with clear evidence
- New projects mentioned on 2+ days

**Always requires human approval:**
- Beliefs, opinions, strategy
- Personal/family facts
- User preferences
- Ambiguous contradictions

---

## File Structure

```
~/.hermes/lucid/
├── lucid.config.json          # Your config (gitignored)
├── prompts/
│   ├── nightly-review.md      # Main review prompt
│   ├── pre-flight-flush.md    # Pre-flight prompt
│   └── session-debrief.md     # Optional evening debrief
├── memory/
│   ├── 2026-04-03.md          # Daily notes (gitignored)
│   └── review/
│       ├── 2026-04-03.md      # Review reports (gitignored)
│       ├── state.json         # Suggestion tracker (gitignored)
│       └── .last-success      # Last successful run timestamp
└── scripts/
    ├── extract_sessions.py    # Session extractor
    └── trend_detection.py     # 14-day trend analysis
```

---

## Approving/Rejecting Suggestions

After each nightly review, Lucid sends a morning report. Reply to approve or reject:

```
Accept mem-001, mem-003
Reject mem-002
Defer mem-004
```

Hermes will apply accepted suggestions to `MEMORY.md` / `USER.md`.

---

## How It Differs from OpenClaw's Lucid

| Feature | OpenClaw Lucid | Hermes Lucid |
|---|---|---|
| Input | `clawd/memory/YYYY-MM-DD.md` | Hermes JSONL sessions |
| Memory files | `MEMORY.md` + `USER.md` | Same |
| Env var | `CLAWD_DIR` | `HERMES_HOME` |
| Extractor | Manual daily notes | `extract_sessions.py` (automatic) |
| Live memory | None | Holographic plugin (optional) |

---

## License

MIT — based on [Lucid Dreamer](https://github.com/robbyczgw-cla/lucid-dreamer) by robbyczgw-cla.
