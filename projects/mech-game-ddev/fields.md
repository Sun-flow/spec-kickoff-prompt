# Mech Game Dev: kickoff fields

Imported on 2026-12-09 from the draft "My first prompt" on the live page, unchanged. The open gaps are in [notes.md](notes.md): settle them here, then run `python3 fill.py projects/mech-game-ddev` to rebuild [kickoff-prompt.md](kickoff-prompt.md).

## PROJECT NAME
Mech Game Dev

## REPO
https://github.com/Sun-flow/mech-game-ddev

## SUBJECT MATTER
We are an indie team building the skeleton of a Mechabellum-like auto-battler RTS with turn-based planning and auto-fighting combats. Supports multiplayer, aesthetic customizations, seamless state-sync in-game, solid dev-suite tools and test-environment. Written in Rust. Our users are video game players, who would like to engage in competitive online strategy games.

## REVIEWER
Mae

## BRIEF SOURCES
Mechabellum Game files: C:\Program Files (x86)\Steam\steamapps\common\Mechabellum

## GRADED RULES
- Player outcomes should always be aligned -- the same winner should occur on all clients, for the same reasons, and be confirmable as aligned
- There are likely to be 1000s of entities represented at once, so their pathing logic and all physics calculations must be written as efficiently and low-cost as possible
- Do not expose personal information of the developer, playtesters, or users, to the public repository. Always anonymize any feedback or information gained.

## TECH CONSTRAINTS
- Rust
- Windows/Linux application
- Runs on average hardware
- 

## DELIVERABLES
1. SPECS.md describing the planned base implementation of the game, a full rewrite of the existing codebase
2. A visual proposal for each core screen of the game proposed in SPECS.md
3. An overhauled prototype of the mech game, built off of SPEC.md

## PAST BUILD RULES
Accessibility rule set shared by past builds (newest first; all public Sun-flow repos):
- Sun-flow/AgentHub-Dashboard: context/definition-of-done.md items W1-W9 and context/decisions/2026-11-20-accessibility-from-past-builds.md (the most complete merge of the others, Dec 2026)
- Sun-flow/TrackFlow-Company-Overhaul: uis/AGENTS.md "Accessibility"; docs/milestones/milestone-1/definition-of-done.md A1-A5 and V10 (adds form errors tied with aria-describedby and announced with aria-live)
- Sun-flow/tailwind-dashboard: .agents/rules/accessibility.md; resources/design-spec.md sections 3 and 10
- Sun-flow/html-tailwindcss-project: .agents/rules/accessibility.md
These were written for web UIs. Carry over the intent, translated to a native game UI: every menu and control usable by keyboard, text contrast of WCAG AA 4.5:1, information never shown by colour alone (unit teams, health, alerts), a reduced-motion option, and an automated check plus a manual walkthrough of every screen.

Programming guidelines from past builds (newest first):
- Testing: docs/testing/GUIDELINES.md and .claude/rules/testing.md in Sun-flow/AgentHub-Dashboard and Sun-flow/TrackFlow-Company-Overhaul (the same testing kit, from Sun-flow/claude-testing-toolkit). Risk tier per change; tests written from the spec before the code and seen failing first; expected values from the spec or a hand calculation, never from running the code; never weaken, skip or delete an existing test to get green; no real clock, network or randomness in unit tests; report the exact command, test count and what was not run.
- Code quality: Sun-flow/TrackFlow-Company-Overhaul docs/milestones/milestone-2/guidelines.md. Descriptive names; each function has a single responsibility and is pure (works only on its inputs, no global state); any repeated task gets its own function; handle empty, missing and null cases; immutable by default; comments only for complex logic; consistent formatting; research and test a search or pathing method before assuming it is optimal; one clear command to type-check and run the code during development.
- Agent rules: Sun-flow/TrackFlow-Company-Overhaul AGENTS.md "Code wins" and "Hard rules" (code, tests and git history beat notes; invent no facts; one milestone at a time, park other ideas in a future-work file; the reviewer merges; never force-push shared branches; commit nothing private to a public repo).
- Spec discipline: Sun-flow/tailwind-dashboard .agents/rules/core-rules.md (the spec is the standard; add no standards in other files; read before editing; small focused diffs; reuse shared components; every number from one data source; verify against the definition of done before saying done).
- Structure for parallel work: Sun-flow/AgentHub-Dashboard context/setup.md "Building index.html" (each feature area owns a marked region so branches do not conflict; shared code is generic; record ideas ruled out for good).
Translate the web- and TypeScript-specific parts to Rust: in Rust, "pure and immutable by default" means no global mutable state, values immutable unless declared mut, and simulation logic kept apart from rendering and I/O so it stays deterministic and testable. The commands are in the test command field.

## IMPLEMENTATION FILES
src/**

## TEST COMMAND
cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test
(cargo check for a fast type-check while working)
