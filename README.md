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

The planned dashboard separates what an agent said it did from what can be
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

## What exists today

Early development, actively being worked on. In the repo today:

- A written event schema for coding sessions (`docs/event-schema.md`).
- One synthetic sample session used for tests (`fixtures/`).
- Two tests that check the sample session reads correctly and every event
  points back to its source line.
- This roadmap, written from running a real multi-agent hub and review
  loop daily.

The engine itself is not built yet. That is the work ahead, and this README
keeps planned features labeled as planned so nobody has to guess what is
real today.

## What Phase 1 is being built to do

- Read session transcripts from different coding tools into one shared
  format.
- Link Git commits back to the agent session that produced them, and say
  how sure the link is. Overlapping sessions, changed commits, and manual
  human edits get handled openly, not guessed away.
- Pull out decisions and rejected alternatives from each session, each one
  tied to the exact transcript line it came from. No citation, no entry.
- Track test results, project timelines, and searchable human decisions.
- Write session handoffs so work can resume without lost context.
- Flag unsupported done claims by checking them against files, Git, and
  test evidence.
- Filter secrets and sensitive information before anything is indexed or
  shared.
- Store sessions and decisions in a local database on the developer's own
  machine, searchable by file, date, topic, or confidence.
- Generate a dated Markdown changelog and decision record from the command
  line, with a simple local page to inspect links side by side.

```mermaid
flowchart TD
    A[Agent Fleet Operations Platform] --> B[Build Journal]
    A --> C[Operations Monitor]
    A --> D[Permission Firewall]
    A --> E[Council Board]
    B --> F[Verified development history]
    C --> G[Cost and session health]
    D --> H[Human approval controls]
    E --> I[Coordination and accountability]
    F --> J[Unified operator dashboard]
    G --> J
    H --> J
    I --> J
```

## Roadmap

Four product phases, then a commercial platform phase if the earlier phases
earn it. Phase names and outcomes are public. Implementation details stay
private until they ship.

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

## Why it saves time

Less re-explaining context to agents. Less duplicate work. Faster catching of unsupported done claims. Clean handoffs between agents without losing decisions. A clear audit trail when something breaks. One person can supervise many agents without babysitting every chat.

## How it makes money

Free local journal for individual builders. Paid plans for teams that need a shared dashboard, claimed versus verified checks across the team, cost and stalled session alerts, permission approvals, and hosted sync of redacted summaries. Per seat monthly pricing, like other developer tools. Larger teams pay for audit history and compliance reporting: who authorized what, what changed, and what proof supports it.

## Competition

Good tools already cover parts of this problem, which validates it.

- Entire links agent sessions to Git commits with checkpoints, search, handoffs, and project memory, and is growing into a Git hosting and review platform.
- sessionFlow indexes local coding agent sessions across tools into one searchable history with continuation handoffs.
- AgentsView gives a local searchable archive of sessions with activity and cost reporting.
- Handoff Check and similar small tools verify specific handoff claims against file and Git evidence.
- LangSmith, Langfuse, and similar platforms trace model calls, costs, and evaluations for teams building AI applications.

Agent Build Journal focuses on the operator layer those tools leave open: one person supervising many agents across repositories and tools, with every completion claim classified as verified, unsupported, or unknown against filesystem, Git, test, and human authorization evidence. Local first, no hosting migration required, unknown stays labeled unknown.

## Why it is hard to copy

The code alone is not the defense. Any good team could build a session
recorder. The defense is accumulated proof and workflow:

- Lived data: this tool is built from a real multi-agent hub and review loop
  run daily, including the failures, unsupported done claims, and handoffs
  that shaped the design. That case history cannot be copied from a feature
  list.
- Trust record: every completion claim is classified as verified,
  unsupported, or unknown, with receipts. A team that switches tools loses
  that history.
- Cross-tool neutrality: it works across agents and repositories instead of
  tying the user to one vendor, model, or hosting platform.
- Operator workflow: assignments, approvals, handoffs, and independent
  review in one place, not just logs. Daily habits are sticky.
- Distribution: open source local journal first, paid team layer later.

The moat is judgment data and trust, not secret code.

## Data isolation

Everything runs locally against your own repositories. Development and demos
use synthetic session fixtures and the author's own clean development data.
No external services, no customer records, no third-party private
conversations, no production credentials, and no proprietary source from other
projects is imported into this tool or its test data.

## Status

Early development, actively being worked on. Done so far: event schema,
synthetic sample session, and the first tests. Next: transcript readers,
the linking engine, claimed versus verified checks, the local index, and
the changelog generator. Nothing in the Phase 1 list above should be read
as finished until it lands here with tests.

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
