# Memory Governance

Lucid Dreamer should not only decide **what** an agent should remember. It should also decide **where** that memory belongs.

This prevents common long-term memory failures:

- user-profile bloat from workflow-specific rules
- temporary task state becoming permanent truth
- project/tool facts being injected into every unrelated future turn
- duplicate or contradictory memory entries across backends
- aggressive auto-apply behavior that is technically correct but scoped wrong

---

## Memory Placement Gate

Before writing durable memory, classify the candidate by scope and retrieval point. Do not write first and clean up later.

Ask these questions in order:

1. **Does this need to be available on every unrelated future turn?**
   - If yes, it may belong in always-injected memory.
   - If no, do not put it in always-injected memory.

2. **Is it a global user preference or profile fact?**
   - Use always-injected user profile only when the fact is compact and broadly useful across unrelated tasks.

3. **Is it a stable operational fact about the agent environment?**
   - Use always-injected agent/system memory only for compact facts needed frequently.

4. **Is it persona, tone, or identity?**
   - Use persona memory. This should be rare.

5. **Is it a workflow, procedure, checklist, or recurring mistake?**
   - Update the relevant skill/procedure document.
   - Optionally add a contextual long-term memory fact for query-time recall.

6. **Is it contextual project, tool, domain, or user preference knowledge?**
   - Store it in contextual long-term memory, tagged for retrieval.

7. **Is it narrative, temporary state, or task progress?**
   - Keep it in session archive, daily notes, or review reports.

---

## Backend-Agnostic Placement Targets

Lucid can run with different memory setups. These target names are conceptual; map them to the user's actual Hermes installation.

### Always-injected user profile

Use for global user preferences that help in nearly every unrelated conversation.

Examples:

- preferred language or tone
- mobile formatting constraints
- persistent cost preferences that affect tool choice broadly

Avoid:

- repo-specific release instructions
- one-off corrections
- project-specific tool quirks
- current task progress

### Always-injected agent/system memory

Use for compact operational facts the agent often needs.

Examples:

- stable environment paths
- provider/model quirks used across many tasks
- durable infrastructure facts

Avoid:

- long docs
- changelogs
- workflow steps
- temporary statuses

### Persona / identity memory

Use only for the agent's role, tone, and stable identity.

Examples:

- agent name/persona
- communication style
- core operating values

Avoid:

- technical facts
- user preferences
- project notes

### Contextual long-term memory

Use for facts that should be retrieved only when relevant.

Possible backends:

- Holographic `fact_store`
- graph memory
- vector memory
- Markdown knowledge base
- other Hermes memory providers

Examples:

- project facts
- tool-specific preferences
- attribution expectations for release workflows
- active but not globally relevant state

### Skills / procedures

Use for anything that says “when doing X, follow Y”.

Examples:

- release checklist
- code review workflow
- cron debugging procedure
- provider cleanup checklist

### Session archive / daily notes / review reports

Use for narrative and task history.

Examples:

- what happened today
- what was attempted
- why a decision was made
- pending follow-up context

---

## Canonical Policy Source

Installations may define one canonical source for placement policy. Lucid prompts should reference that source instead of duplicating long rules in many places.

Supported patterns:

- `none`: use the built-in prompt policy
- `file`: read a configured Markdown policy file
- `fact_store`: retrieve a policy fact by query
- `graph`: retrieve a policy node by ID or query

Example config:

```json
{
  "memory_governance": {
    "enabled": true,
    "canonical_policy": {
      "type": "file",
      "path": "${HERMES_HOME}/lucid/memory-policy.md"
    },
    "runtime_prewrite_check": true,
    "post_write_verification": true,
    "weekly_audit": {
      "enabled": false
    }
  }
}
```

For Holographic-backed setups, use:

```json
{
  "memory_governance": {
    "canonical_policy": {
      "type": "fact_store",
      "query": "global preferences"
    }
  }
}
```

---

## Runtime Pre-write Check

Before editing always-injected memory, Lucid should:

1. Load the canonical placement policy if configured.
2. Classify the candidate using the placement gate.
3. Explain why the candidate deserves always-injected storage.
4. If the justification is weak, route it to contextual memory, a skill, or daily notes instead.

This check applies before writing to:

- user profile memory
- agent/system memory
- persona memory
- any tool call that writes durable injected memory

---

## Post-write Verification

After any memory write:

1. Re-read changed always-injected files and confirm every added line deserves every-turn injection.
2. Search/list contextual memory entries to avoid duplicates.
3. Check whether a workflow lesson should instead be in a skill.
4. Remove or move wrong placements immediately.
5. Report uncertain placements for human review.

---

## Weekly Audit

A weekly audit should review recent sessions and memory writes, then report:

- how many times the placement gate triggered
- which candidates were stored and where
- whether always-injected memory stayed lean
- duplicate or contradictory entries found
- drift between prompt copies and the canonical policy
- safe fixes applied or suggested

See `prompts/weekly-memory-audit.md` for a template.
