# Mech Game Dev: kickoff fields

The values for the Mech Game Dev kickoff. Each one is Mae's own wording or her answer to a question; [notes.md](notes.md) records where each came from and what she confirmed. After any change, run `python3 fill.py projects/mech-game-ddev` to rebuild [kickoff-prompt.md](kickoff-prompt.md), and copy the change to the "Mech Game Dev" draft on the live page.

## PROJECT NAME
Mech Game Dev

## REPO
Sun-flow/mech-game-ddev, default branch main. The repo is public.

## SUBJECT MATTER
We are an indie team building the skeleton of a Mechabellum-like auto-battler RTS with turn-based planning and auto-fighting combats. Supports multiplayer, aesthetic customizations, seamless state-sync in-game, solid dev-suite tools and test-environment. Written in Rust. Our users are video game players, who would like to engage in competitive online strategy games.

## REVIEWER
Mae

## BRIEF SOURCES
1. Mae's own direction: the subject, hard rules, technical constraints and first milestone in this prompt, and whatever she says in the design discussion. This is the brief.
2. Reference games, starting with Mechabellum. They are references to learn from, not games to clone. Take an idea where it serves our own design, and say in the design note which game it came from. Reference material is not part of the brief and is never "law": keep what you learn in a reference note in `context/`, in your own words.
3. The Mechabellum game files are on Mae's Windows PC: C:\Program Files (x86)\Steam\steamapps\common\Mechabellum. A cloud session cannot reach this path. Read it through a remote session on Mae's machine (Remote Control or folder access, which Mae approves), and cite the file each note came from. Never commit the game's own files, assets or extracted data: they are someone else's copyrighted work and this repo is public.
4. The existing game in this repo, through the legacy audit (see the next block).

## EXISTING CODE
A working 2-player prototype, at commit 9c2f526 on main:
- About 9,600 lines of Rust in `src/`: macroquad 0.4 for rendering, matchbox_socket (WebRTC) peer-to-peer networking, deterministic lockstep at 60 FPS with state hashing and rollback-and-replay recovery, serde + bincode, tokio, log + simplelog.
- The game: lobby, draft/ban, build, battle, round result and game over; 13 unit kinds, unit packs, techs, an economy and an AI opponent; camera pan, zoom and rotation; an escape menu with settings; 18 determinism tests in `src/determinism.rs`.
- Documents: `balance/` (unit and tech numbers, matchup notes), `docs/superpowers/` (past designs and plans), and an agent setup in `.claude/` (CLAUDE.md, GUIDELINES.md, PLANNING.md, TASKS.md, CHANGELOG.md, rules and three skills).

The plan: overhaul this into a new implementation, from the ground up wherever the design calls for it. The old code is a reference and the subject of the legacy audit, not a base to patch. It stays untouched until `SPECS.md` merges; then the rewrite replaces it.

Already decided by Mae:
- The old stack is one option among others, not the default.
- Every unit currently enabled must still exist and work in the first milestone, even if it changes.
- Mine the old documents for the audit's Lessons list: the architecture principles in `.claude/GUIDELINES.md` (canonical player IDs, sender-embedded IDs, determinism constraints), the decisions and fixed desync bugs in `.claude/CHANGELOG.md` (for example the canonical sort by unit ID, and unit IDs sent with each build), the backlog in `.claude/TASKS.md` and the roadmap in `.claude/PLANNING.md`.
- The agent setup in `.claude/` is superseded by `context/`. In the rule-book pull request: retire `TASKS.md`, `PLANNING.md`, `CHANGELOG.md`, `rules/session-hygiene.md` and the `handoff` and `update-docs` skills (work files and log entries replace them); keep the `condense-repo` skill for later cleanup passes; and replace `.claude/CLAUDE.md` with the root pointer files, moving into `context/setup.md` only these of its rules: verify with the test command before saying done; re-read a file before editing it and check the edit applied; and when renaming anything, search separately for calls, type-level uses, string literals, `use`/`mod` lines and re-exports. Drop its "phased execution" and "sub-agent swarming" rules, which conflict with this prompt's phases and gates.

## GRADED RULES
- Player outcomes should always be aligned -- the same winner should occur on all clients, for the same reasons, and be confirmable as aligned
- There are likely to be 1000s of entities represented at once, so their pathing logic and all physics calculations must be written as efficiently and low-cost as possible
- Do not expose personal information of the developer, playtesters, or users, to the public repository. Always anonymize any feedback or information gained.

## TECH CONSTRAINTS
- Language: Rust.
- Everything else is open. For every system (rendering, windowing and input, UI, networking and the netcode model, simulation structure, pathfinding, physics and collision, audio, serialization, logging, dev tools and test environment, build and packaging) research the options and propose two or three with a recommendation, each as a design note for the design gate. The old stack is one option, not the default.
- Where a choice depends on speed or determinism (pathfinding and collision for 1000s of units, fixed-point or float maths, netcode under latency), measure it with a spike before recommending.
- 2 to 8 players per match. The first milestone delivers 2, and the architecture and netcode must reach 8 without another rewrite.
- Low reliance on graphical rendering: simple visuals; the simulation and the netcode carry the game.
- Windows and Linux desktop application.
- Runs on average hardware.

## DELIVERABLES
1. SPECS.md describing the planned base implementation of the game, a full rewrite of the existing codebase
2. A visual proposal for each core screen of the game proposed in SPECS.md, as a static mockup image per screen, committed under `design/` (the rough wireframes come earlier, with the design notes)
3. An overhauled prototype of the mech game, built off of SPECS.md: the first milestone below, replacing the existing code in `src/`

## FIRST MILESTONE
A 2-player online match with accurate state-sync, in which:
1. All units currently enabled still exist and function, even if they are changed.
2. Camera controls, panning and zoom all work fluidly. Inspiration can be taken from Mechabellum's camera control, which is extremely crisp and intuitive.
3. Match hosting and joining are functional and easy.
4. The settings menu is improved, fleshed out, well integrated, and supports multiple display modes.
5. Logging for battles, matches, servers and so on is traceable and useful for debugging.
6. Any other clearly defined section of the original game that is important to bring into the overhauled game. Propose these from the legacy audit; Mae decides which ones join.

Everything else, including matches of more than 2 players, waits for a later milestone.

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
src/**, **/*.rs, Cargo.toml, Cargo.lock, build.rs

## SPEC OUTLINE
1. Product description: what the game is, who plays it, and what this deliverable is for.
2. Tech stack and constraints, exact: toolchain and crate versions, target platforms, banned tools, each choice citing its design decision.
3. Decisions and assumptions: every answered question, legacy decision, design choice and accepted default, numbered (A1, A2 ...) with its source.
4. Core loop and match flow: every phase as a state machine, with its entry and exit conditions, timers, and what each player can do in it.
5. Architecture: the modules, what each owns and may depend on, and the data flow of one frame. The simulation is separate from rendering, input, networking and I/O.
6. Simulation and determinism: tick rate, number representation, ordering rules, randomness, entity IDs, what is hashed, how clients confirm the same outcome, and what happens on a mismatch.
7. Networking: topology, every message with its fields, hosting and joining, state sync, latency handling, disconnects, and how the design reaches 8 players.
8. Entities and combat, with numbered specs: units, stats, targeting, movement, pathfinding, collision, projectiles, techs and economy.
9. Performance budgets: entity counts, tick and frame time, memory and bandwidth on the target hardware, and how each is measured.
10. Screens and interface, one section per screen from the wireframes: contents, states and navigation; camera and input controls; settings and display modes.
11. Accessibility rules, from the reusable rules group in the definition of done.
12. Data: the complete unit, tech and economy tables written out, plus derived values, satisfying every rule in `domain.md`.
13. Dev tools, logging and test environment: log events and their format, how a battle or match is traced end to end, the determinism harness, and debug tools.
14. Acceptance criteria: a numbered list of verifiable conditions, at least one per interactive behavior, per hard rule and per performance budget.
15. Milestones and out of scope.

## TEST COMMAND
cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test
(cargo check for a fast type-check while working)
The existing code is exempt until it is overhauled. On main at 9c2f526, `cargo test` passes (18 tests), but `cargo fmt --check` and clippy fail on the old code (6 clippy errors). Do not fix old files only to make these pass; every new or rewritten file must pass all three.
