# Agent Build Journal

Foundation of an Agent Fleet Operations Platform: a local-first developer
operations tool for one person supervising multiple AI coding agents.

AI-assisted codebases lose their institutional memory almost immediately. The
reasoning behind architectural choices, rejected alternatives, and bug fixes
lives scattered across terminal transcripts, while the code lives in Git
history, with nothing linking the two. Agent Build Journal links them, and
then goes one step further: it checks whether what an agent reported is what
the evidence actually shows.

## Why not just a journal

Existing tools already connect AI coding sessions to Git history and index
sessions across agents. A generic AI development journal is not enough. The
hard problem starts when several agents work unattended at once: agents
reporting completion before independent verification, working against the
wrong repository, losing context between sessions, duplicating work, stalling
silently, or introducing regressions after apparently successful fixes.

This project is built for that problem. The goal is a system that lets one
person confidently supervise an AI engineering workforce.

## Core differentiator: claimed versus verified work

The dashboard separates what an agent said it did from what can be
independently established:

- What the agent claimed.
- What the filesystem shows.
- What Git recorded.
- What tests established.
- What the human authorized.
- What remains unknown.

Unknown stays labeled unknown. The tool never manufactures certainty the
evidence cannot support. Unsupported completion claims are flagged, not
repeated.

## What Phase 1 does

- Ingests session transcripts from multiple terminal coding harnesses
  (JSONL, Markdown, CLI transcripts) into a unified event schema.
- Attributes Git commits and diff hunks back to the originating agent session
  using timestamp-window alignment, path overlap, and hunk-similarity scoring,
  with calibrated confidence scores. Overlapping sessions, amended commits,
  and manual human edits are handled explicitly.
- Extracts architectural decisions, trade-offs, and rejected alternatives per
  session, with strict source-line citations back to the raw transcript. No
  uncited rationale passes validation.
- Tracks test results, project timelines, and searchable human decisions.
- Generates session handoffs so work can resume without lost context.
- Detects unsupported completion claims against filesystem, Git, and test
  evidence.
- Filters secrets and sensitive information before anything is indexed or
  shared.
- Stores sessions, attributions, and decisions in a local SQLite/DuckDB index
  for fast filtering by file path, date range, topic, or confidence.
- Generates a dated Markdown changelog and decision ledger via CLI, with a
  lightweight local web UI to inspect commit-to-transcript links side by side.

## Roadmap

- Phase 1, Build Journal: verified development history, attribution,
  decisions, handoffs, claimed versus verified checks. Independently useful
  on its own.
- Phase 2, Operations Monitor: token and reported cost tracking, model usage,
  stalled sessions, repeated failed attempts, duplicate work, excessive log
  growth, abandoned tasks, conflicting file modifications.
- Phase 3, Permission Firewall: pending approval inbox, protected directories,
  branch restrictions, configurable execution permissions, approval expiration,
  audit history, emergency pause controls.
- Phase 4, Council Board: agent assignments, task ownership, independent
  review, developer handoffs, evidence-based completion, human approval
  workflows, unresolved decisions.
- Phase 5, Commercial platform: optional hosted synchronization of redacted
  summaries, team workspaces, organization policies, shared audit history,
  reporting and integrations.

Verification comes before sophisticated cost tracking. Knowing whether work
is real matters more than knowing what it cost.

## Data isolation

Everything runs locally against your own repositories. Development and demos
use synthetic session fixtures and the author's own clean development data.
No external services, no customer records, no third-party private
conversations, no production credentials, and no proprietary source from other
projects is imported into this tool or its test data.

## Status

Early development, actively being worked on. Phase 1 (core engine,
attribution, and verification) is in progress: event schema, transcript
parsers, Git diff-hunk walker, attribution engine, local index, Markdown
changelog generator.

## Targets

- Ingest and index at least 50 real recorded coding sessions.
- At least 90% automated attribution accuracy on a labeled validation set.
- 100% verifiable transcript-line citations on extracted decisions.
- Full changelog and decision index generated in under 60 seconds locally.
- Every completion claim classified as verified, unsupported, or unknown
  against filesystem, Git, and test evidence.

## Layout

- `docs/event-schema.md` - unified transcript event schema
- `fixtures/` - sample sessions and Git history for tests
- `src/agent_build_journal/` - package source
- `tests/` - unit tests and attribution fixtures

## License

MIT
