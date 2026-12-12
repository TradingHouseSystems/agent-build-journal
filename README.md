# Agent Build Journal

A local-first developer tool that links AI coding session transcripts to Git
history and turns them into a verifiable, citation-backed changelog and
searchable decision log.

AI-assisted codebases lose their institutional memory almost immediately. The
reasoning behind architectural choices, rejected alternatives, and bug fixes
lives scattered across terminal transcripts, while the code lives in Git
history, with nothing linking the two. Agent Build Journal links them.

## What it does

- Ingests session transcripts from multiple terminal coding harnesses
  (JSONL, Markdown, CLI transcripts) into a unified event schema.
- Attributes Git commits and diff hunks back to the originating agent session
  using timestamp-window alignment, path overlap, and hunk-similarity scoring,
  with calibrated confidence scores. Overlapping sessions, amended commits,
  and manual human edits are handled explicitly.
- Extracts architectural decisions, trade-offs, and rejected alternatives per
  session, with strict source-line citations back to the raw transcript. No
  uncited rationale passes validation.
- Stores sessions, attributions, and decisions in a local SQLite/DuckDB index
  for fast filtering by file path, date range, topic, or confidence.
- Generates a dated Markdown changelog and decision ledger via CLI, with a
  lightweight local web UI to inspect commit-to-transcript links side by side.

Everything runs locally against your own repositories. No external services,
no third-party data.

## Status

Early development, actively being worked on. Phase 1 (core engine and
attribution) is in progress: event schema, transcript parsers, Git diff-hunk
walker, attribution engine, local index, Markdown changelog generator.

## Targets

- Ingest and index at least 50 real recorded coding sessions.
- At least 90% automated attribution accuracy on a labeled validation set.
- 100% verifiable transcript-line citations on extracted decisions.
- Full changelog and decision index generated in under 60 seconds locally.

## Layout

- `docs/event-schema.md` - unified transcript event schema
- `fixtures/` - sample sessions and Git history for tests
- `src/agent_build_journal/` - package source
- `tests/` - unit tests and attribution fixtures

## License

MIT
