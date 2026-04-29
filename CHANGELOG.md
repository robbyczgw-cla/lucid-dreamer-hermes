# Changelog

All notable changes to Lucid Dreamer for Hermes are documented here.

## [v1.1.0] — 2026-04-29

### Added

- Added backend-agnostic memory governance documentation in `docs/memory-governance.md`.
- Added a Memory Placement Gate to the nightly review prompt so durable memory candidates are classified before writing.
- Added configurable canonical memory policy support via `memory_governance.canonical_policy` with `none`, `file`, `fact_store`, and `graph` modes.
- Added runtime pre-write and post-write verification guidance for always-injected memory.
- Added `prompts/weekly-memory-audit.md` for optional recurring placement hygiene audits.

### Changed

- Updated README to describe Lucid Dreamer as backend-agnostic instead of Holographic-specific.
- Updated the install script to copy `docs/*.md` and mention memory governance setup.
- Updated session debrief and pre-flight prompts to avoid writing always-injected memory directly.
- Updated review report output to include placement targets, placement reasons, gate triggers, reroutes, and unclear placements.
- Bumped example config version from `1.0.0` to `1.1.0`.

### Safety / Privacy

- No credentials, API keys, tokens, private URLs, chat IDs, local personal paths, or provider secrets are included.
- Holographic examples are generic and optional; no installation-specific Fact IDs or private memory contents are included.
- Existing attribution to the original Lucid Dreamer project remains in the README license section.

### Contributors

- Robby — original project and direction for the memory-governance update.
