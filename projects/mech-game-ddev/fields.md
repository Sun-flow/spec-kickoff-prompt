# Mech Game Dev: kickoff fields

Imported on 2026-12-09 from the draft "My first prompt" on the live page, then updated the same day with Mae's answers to the gaps in [notes.md](notes.md). After any change, run `python3 fill.py projects/mech-game-ddev` to rebuild [kickoff-prompt.md](kickoff-prompt.md).

## PROJECT NAME
Mech Game Dev

## REPO
Sun-flow/mech-game-ddev, default branch main. The repo is public.

## SUBJECT MATTER
We are an indie team building the skeleton of a Mechabellum-like auto-battler RTS with turn-based planning and auto-fighting combats. Supports multiplayer, aesthetic customizations, seamless state-sync in-game, solid dev-suite tools and test-environment. Written in Rust. Our users are video game players, who would like to engage in competitive online strategy games.

## REVIEWER
Mae

## BRIEF SOURCES
1. The Mechabellum game files on Mae's Windows PC: C:\Program Files (x86)\Steam\steamapps\common\Mechabellum. A cloud session cannot reach this path. Read it through a remote session on Mae's machine (Remote Control or folder access, which Mae approves). Transcribe what you learn (units, mechanics, phases, screens, numbers) into `context/brief.md`, citing the file each fact came from. Never commit the game's own files, assets or extracted data: they are someone else's copyrighted work and this repo is public.
2. The existing repo, as reference only (where it disagrees with the brief, the brief wins): `.claude/GUIDELINES.md` (architecture principles: canonical player IDs, sender-embedded IDs, determinism constraints), `balance/` (unit and tech numbers, matchup notes), `.claude/TASKS.md` backlog and `.claude/CHANGELOG.md` decisions and fixed desync bugs (for example canonical sort by unit ID, unit IDs sent with each build), `.claude/PLANNING.md` roadmap, and `docs/superpowers/specs/` (past designs). Carry the lessons into `domain.md` and the definition of done as rules for the rewrite.
3. The existing agent setup in `.claude/` is superseded by `context/`. In the rule-book pull request: retire `TASKS.md`, `PLANNING.md`, `CHANGELOG.md`, `rules/session-hygiene.md` and the `handoff` and `update-docs` skills (their content moves into `context/`, and work files and log entries replace the handoff routine); keep the `condense-repo` skill as a tool for later cleanup passes; and replace `.claude/CLAUDE.md` with the root pointer files, moving into `context/setup.md` only these of its rules: verify with the test command before saying done; re-read a file before editing it and check the edit applied; and when renaming anything, search separately for calls, type-level uses, string literals, `use`/`mod` lines and re-exports. Drop its "phased execution" and "sub-agent swarming" rules, which conflict with this prompt's phases and gates.

## GRADED RULES
- Player outcomes should always be aligned -- the same winner should occur on all clients, for the same reasons, and be confirmable as aligned
- There are likely to be 1000s of entities represented at once, so their pathing logic and all physics calculations must be written as efficiently and low-cost as possible
- Do not expose personal information of the developer, playtesters, or users, to the public repository. Always anonymize any feedback or information gained.

## TECH CONSTRAINTS
- Language: Rust.
- Everything else is open. For every system (rendering, windowing and input, UI, networking and the netcode model, simulation structure, pathfinding, physics and collision, audio, serialization, logging, dev tools and test environment, build and packaging) research the options and propose two or three with a recommendation, as open questions before `SPECS.md`. The current stack (macroquad 0.4, matchbox_socket WebRTC peer-to-peer, deterministic lockstep at 60 FPS with state hashing and rollback-and-replay, serde + bincode, tokio, log + simplelog) is one option, not the default.
- 2 to 8 players per match.
- Low reliance on graphical rendering: simple visuals; the simulation and the netcode carry the game.
- Windows and Linux desktop application.
- Runs on average hardware.

## DELIVERABLES
1. SPECS.md describing the planned base implementation of the game, a full rewrite of the existing codebase
2. A visual proposal for each core screen of the game proposed in SPECS.md, as a static mockup image per screen, committed under `design/`
3. An overhauled prototype of the mech game, built off of SPECS.md, replacing the existing code in `src/` (which stays untouched until SPECS.md merges)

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
The existing code is exempt until it is overhauled. On main at 9c2f526, `cargo test` passes (18 tests), but `cargo fmt --check` and clippy fail on the old code (6 clippy errors). Do not fix old files only to make these pass; every new or rewritten file must pass all three.
