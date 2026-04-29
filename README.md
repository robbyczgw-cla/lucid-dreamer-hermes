# Lucid Dreamer for Hermes 🧠

**Nightly memory reasoning for [Hermes Agent](https://github.com/NousResearch/hermes-agent) — background session review, pattern detection, and autonomous memory improvement.**

> "Your AI sleeps. Lucid dreams."

---

## What It Does

Lucid Dreamer runs nightly while you sleep. It:

1. **Extracts** the last 7 days of Hermes sessions into readable daily notes
2. **Reviews** them against your configured memory surfaces
3. **Routes** memory candidates through a placement gate before writing
4. **Auto-applies** high-confidence facts only when both confidence and placement are clear
5. **Flags** ambiguous updates for your morning approval
6. **Detects contradictions** between what Hermes remembers and what actually happened
7. **Sends a morning report** via Telegram (or your configured platform)

### Core Philosophy — No-DB Architecture
- ✅ No vector databases
- ✅ No external APIs (beyond your existing LLM)
- ✅ No embeddings
- ✅ Just prompts, a cron job, and Markdown files

---

## Compatibility

Lucid Dreamer is backend-agnostic. It can work with plain Markdown memory files, Holographic `fact_store`, graph/vector memory providers, skills/procedure docs, and session archives.

Holographic Memory is optional: Lucid handles nightly reasoning and memory governance; Holographic can handle live in-session contextual recall. They complement each other, but Lucid should not hardcode Holographic-only assumptions.

---

## Memory Governance

Lucid includes a **Memory Placement Gate**. Before writing durable memory, it classifies each candidate by scope and retrieval point:

- global user preference → always-injected user profile
- global operational fact → always-injected agent/system memory
- persona/identity → persona memory
- workflow/procedure/checklist → skill or procedure doc
- contextual project/tool/domain fact → contextual long-term memory backend
- task progress/narrative → session archive, daily note, or review report

This prevents user-profile bloat, workflow rules leaking into global memory, and temporary task state becoming permanent truth.

See `docs/memory-governance.md` for the full policy and backend mapping.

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

# 4. Configure memory governance
# Default is backend-agnostic built-in policy. Optional canonical policy examples:
#   type: file       -> ${HERMES_HOME}/lucid/memory-policy.md
#   type: fact_store -> query: "global preferences" for Holographic-style setups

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
  "version": "1.1.0",
  "timezone": "Europe/Vienna",
  "review_window_days": 7,
  "memory_governance": {
    "enabled": true,
    "canonical_policy": {
      "type": "none",
      "path": "${HERMES_HOME}/lucid/memory-policy.md",
      "query": "global preferences"
    },
    "runtime_prewrite_check": true,
    "post_write_verification": true,
    "weekly_audit": {
      "enabled": false,
      "schedule": "weekly"
    }
  },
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

Auto-apply requires both high confidence and correct placement.

**Always safe to auto-apply when placement is clear:**
- Infrastructure facts (versions, ports, paths, cron IDs)
- Service deletions with clear evidence
- New projects mentioned on 2+ days

**Always requires human approval:**
- Beliefs, opinions, strategy
- Personal/family facts
- User preferences
- Ambiguous contradictions
- Any write to always-injected user profile unless clearly global across unrelated future turns

---

## File Structure

```
~/.hermes/lucid/
├── lucid.config.json          # Your config (gitignored)
├── docs/
│   └── memory-governance.md   # Backend-agnostic placement policy
├── prompts/
│   ├── nightly-review.md      # Main review prompt
│   ├── pre-flight-flush.md    # Pre-flight prompt
│   ├── session-debrief.md     # Optional evening debrief
│   └── weekly-memory-audit.md # Optional placement hygiene audit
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

Hermes will apply accepted suggestions to the target selected by the Memory Placement Gate: always-injected memory, contextual memory, skills/procedure docs, or daily notes.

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
