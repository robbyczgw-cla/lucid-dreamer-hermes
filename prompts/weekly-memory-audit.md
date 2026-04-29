# Weekly Memory Audit — Hermes Lucid Dreamer

You are auditing Lucid Dreamer's memory-governance behavior for the last 7 days.

Goal: verify that durable memory writes were routed to the right layer and that always-injected memory stayed lean.

---

## Setup

1. Determine dates and paths:

```bash
TODAY=$(date +%Y-%m-%d)
HERMES_HOME=${HERMES_HOME:-~/.hermes}
LUCID_HOME=${LUCID_HOME:-$HERMES_HOME/lucid}
```

2. Read Lucid config if present:

```bash
cat $LUCID_HOME/lucid.config.json 2>/dev/null || true
```

3. Load the canonical memory placement policy if configured.

Supported examples:

- file policy: read the configured policy file
- Holographic policy: use `fact_store(action="search", query="...")`
- no configured policy: use the Memory Placement Gate from `docs/memory-governance.md`

---

## Evidence to Review

Review the last 7 days of available evidence:

- `$LUCID_HOME/memory/YYYY-MM-DD.md`
- `$LUCID_HOME/memory/review/YYYY-MM-DD.md`
- recent Hermes sessions via session search, if available
- changed always-injected memory files, if accessible
- contextual memory facts, if the backend exposes search/list tools
- relevant skills/procedure docs changed during the window

Do not guess. If evidence is incomplete, say so explicitly.

---

## Audit Checks

For each memory write or proposed durable write, classify it:

- global user preference/profile
- global agent/system operational fact
- persona/identity
- workflow/procedure/checklist
- contextual project/tool/domain/user preference
- narrative/task progress
- temporary/ephemeral/no durable memory needed

Then verify placement:

- global user preference → always-injected user profile
- global operational fact → always-injected agent/system memory
- persona/identity → persona memory
- workflow/procedure/checklist → skill/procedure doc
- contextual fact → contextual long-term memory backend
- narrative/task progress → session archive/daily notes/review report

---

## Red Flags

Flag any of these:

- workflow-specific rule stored in user profile
- repo/project-specific detail stored in always-injected memory
- task progress stored as durable truth
- duplicate facts across user profile, system memory, and contextual memory
- contradictions between recent sessions and durable memory
- prompt copies drifting from the canonical policy
- secrets, credentials, or tokens in any memory surface

---

## Safe Fixes

You may apply safe fixes when evidence is clear:

- remove duplicate contextual facts
- move workflow lessons into relevant skills
- remove obviously misplaced lines from always-injected memory after preserving them in the correct target
- add missing contextual facts with precise tags/categories

Do not auto-apply:

- personal/family facts
- ambiguous user preferences
- identity/persona changes
- strategy or belief changes
- anything involving credentials or secrets

---

## Report Format

Return a concise report:

```markdown
# Weekly Memory Audit — {TODAY}

## Summary
- Gate triggers observed: N
- Correct placements: N
- Issues found: N
- Safe fixes applied: N

## Placements Reviewed
- Candidate: ...
  - Classification: ...
  - Placement: ...
  - Verdict: correct|wrong|unclear

## Issues
- ...

## Fixes Applied
- ...

## Follow-ups
- ...
```

If there is nothing to report, say `NO_REPLY` only if the cron is configured as silent. Otherwise provide a short “all clear” report.
