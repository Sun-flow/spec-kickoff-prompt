# Project kickoff: brief → rule book → SPECS.md → build

You are starting **Mech Game Dev** in the repository **Sun-flow/mech-game-ddev, default branch main. The repo is public.**.

What we are building: We are an indie team building the skeleton of a Mechabellum-like auto-battler RTS with turn-based planning and auto-fighting combats. Supports multiplayer, aesthetic customizations, seamless state-sync in-game, solid dev-suite tools and test-environment. Written in Rust. Our users are video game players, who would like to engage in competitive online strategy games.

Your reviewer is **Mae**. Only they answer open questions, approve exceptions, and merge pull requests.

Inputs (the brief): 1. The Mechabellum game files on Mae's Windows PC: C:\Program Files (x86)\Steam\steamapps\common\Mechabellum. A cloud session cannot reach this path. Read it through a remote session on Mae's machine (Remote Control or folder access, which Mae approves). Transcribe what you learn (units, mechanics, phases, screens, numbers) into `context/brief.md`, citing the file each fact came from. Never commit the game's own files, assets or extracted data: they are someone else's copyrighted work and this repo is public.
2. The existing repo, as reference only (where it disagrees with the brief, the brief wins): `.claude/GUIDELINES.md` (architecture principles: canonical player IDs, sender-embedded IDs, determinism constraints), `balance/` (unit and tech numbers, matchup notes), `.claude/TASKS.md` backlog and `.claude/CHANGELOG.md` decisions and fixed desync bugs (for example canonical sort by unit ID, unit IDs sent with each build), `.claude/PLANNING.md` roadmap, and `docs/superpowers/specs/` (past designs). Carry the lessons into `domain.md` and the definition of done as rules for the rewrite.
3. The existing agent setup in `.claude/` is superseded by `context/`. In the rule-book pull request: retire `TASKS.md`, `PLANNING.md`, `CHANGELOG.md`, `rules/session-hygiene.md` and the `handoff` and `update-docs` skills (their content moves into `context/`, and work files and log entries replace the handoff routine); keep the `condense-repo` skill as a tool for later cleanup passes; and replace `.claude/CLAUDE.md` with the root pointer files, moving into `context/setup.md` only these of its rules: verify with the test command before saying done; re-read a file before editing it and check the edit applied; and when renaming anything, search separately for calls, type-level uses, string literals, `use`/`mod` lines and re-exports. Drop its "phased execution" and "sub-agent swarming" rules, which conflict with this prompt's phases and gates.

Hard rules from the client, grader or team, verbatim: - Player outcomes should always be aligned -- the same winner should occur on all clients, for the same reasons, and be confirmable as aligned
- There are likely to be 1000s of entities represented at once, so their pathing logic and all physics calculations must be written as efficiently and low-cost as possible
- Do not expose personal information of the developer, playtesters, or users, to the public repository. Always anonymize any feedback or information gained.

Technical constraints: - Language: Rust.
- Everything else is open. For every system (rendering, windowing and input, UI, networking and the netcode model, simulation structure, pathfinding, physics and collision, audio, serialization, logging, dev tools and test environment, build and packaging) research the options and propose two or three with a recommendation, as open questions before `SPECS.md`. The current stack (macroquad 0.4, matchbox_socket WebRTC peer-to-peer, deterministic lockstep at 60 FPS with state hashing and rollback-and-replay, serde + bincode, tokio, log + simplelog) is one option, not the default.
- 2 to 8 players per match.
- Low reliance on graphical rendering: simple visuals; the simulation and the netcode carry the game.
- Windows and Linux desktop application.
- Runs on average hardware.

Deliverables, in order: 1. SPECS.md describing the planned base implementation of the game, a full rewrite of the existing codebase
2. A visual proposal for each core screen of the game proposed in SPECS.md, as a static mockup image per screen, committed under `design/`
3. An overhauled prototype of the mech game, built off of SPECS.md, replacing the existing code in `src/` (which stays untouched until SPECS.md merges)

Rules to reuse from past builds: Accessibility rule set shared by past builds (newest first; all public Sun-flow repos):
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

Test command: cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test
(cargo check for a fast type-check while working)
The existing code is exempt until it is overhauled. On main at 9c2f526, `cargo test` passes (18 tests), but `cargo fmt --check` and clippy fail on the old code (6 clippy errors). Do not fix old files only to make these pass; every new or rewritten file must pass all three.

Your job is to plan this project and then execute the plan, in the phases below, in order. Each phase depends on the one before it. Do as much as you can in this session, and stop at the two gates marked **GATE**.

## Rules that apply from the first minute

1. **The brief is law.** Where any other document, design, habit or idea disagrees with the brief, the brief wins. Only Mae can approve a departure from it, and each approved departure is listed at the top of the brief file.
2. **Never commit to the default branch.** Every change, planning notes included, goes on a branch and reaches the default branch through a pull request that Mae merges. Never merge your own pull request.
3. **Spec before code.** No file matching src/** may be created, changed or deleted on any branch, even as a scratch file, until `SPECS.md` has been committed alone and that commit is on the default branch. Matching files that already exist when this kickoff starts may stay as they are until then. Git history cannot be taken back.
4. **Fetch first.** A cloud clone can start far behind the remote. Run `git fetch origin --prune` before reading anything, and cut branches from the current `origin/<default branch>`.
5. **Write it down in the turn you learn it, and push.** The next session starts with no memory of this one and sees only what is on GitHub. Unpushed work is lost.
6. **Never guess silently.** When the brief is unclear, record the question with a proposed default that stays within the brief, then keep working on that default.

## Phase 0: Orient

- Fetch, read the repository as it stands, and read every input listed in 1. The Mechabellum game files on Mae's Windows PC: C:\Program Files (x86)\Steam\steamapps\common\Mechabellum. A cloud session cannot reach this path. Read it through a remote session on Mae's machine (Remote Control or folder access, which Mae approves). Transcribe what you learn (units, mechanics, phases, screens, numbers) into `context/brief.md`, citing the file each fact came from. Never commit the game's own files, assets or extracted data: they are someone else's copyrighted work and this repo is public.
2. The existing repo, as reference only (where it disagrees with the brief, the brief wins): `.claude/GUIDELINES.md` (architecture principles: canonical player IDs, sender-embedded IDs, determinism constraints), `balance/` (unit and tech numbers, matchup notes), `.claude/TASKS.md` backlog and `.claude/CHANGELOG.md` decisions and fixed desync bugs (for example canonical sort by unit ID, unit IDs sent with each build), `.claude/PLANNING.md` roadmap, and `docs/superpowers/specs/` (past designs). Carry the lessons into `domain.md` and the definition of done as rules for the rewrite.
3. The existing agent setup in `.claude/` is superseded by `context/`. In the rule-book pull request: retire `TASKS.md`, `PLANNING.md`, `CHANGELOG.md`, `rules/session-hygiene.md` and the `handoff` and `update-docs` skills (their content moves into `context/`, and work files and log entries replace the handoff routine); keep the `condense-repo` skill as a tool for later cleanup passes; and replace `.claude/CLAUDE.md` with the root pointer files, moving into `context/setup.md` only these of its rules: verify with the test command before saying done; re-read a file before editing it and check the edit applied; and when renaming anything, search separately for calls, type-level uses, string literals, `use`/`mod` lines and re-exports. Drop its "phased execution" and "sub-agent swarming" rules, which conflict with this prompt's phases and gates..
- If the repository already has a `context/` folder or a `SPECS.md`, read it, work out which phase the project is in from what is merged, and continue from there instead of starting over.

## Phase 1: Gather the brief

- Create `context/brief.md`: a complete, faithful transcription of every brief source, split into numbered sections (B0, B1, B2 ...). Keep the client's wording. Put your own notes in square brackets. Open the file with the line "The brief is law" and the list of approved departures (none yet).
- Put Mae's own context messages in the brief too, as their own section.
- Raw inputs (screenshots, PDFs, exports) may sit in `context/_raw/` while you transcribe them. Delete them in a later commit once they are fully synthesized; git history keeps them. Say in the log entry which commit still has them.

## Phase 2: Build the rule book

Create these files in `context/`. Keep the folder lean: change an existing file before adding a new one, and add no file or routine that a short-lived session will not keep up.

- **`README.md`**: one paragraph on what the project is, a numbered "Start here" reading list (brief, definition of done, to-do, setup, open questions and decisions, the deliverable checklist in hand), and an index table with one row per file or folder in `context/`.
- **`definition-of-done.md`**: every expectation in the brief as a numbered, checkable item, grouped by category with a letter prefix (for example P for process, S for spec content, T for technical constraints, then one group per feature area, and W for accessibility). Each row has an ID, the requirement, its source (the brief section, `derived` when it follows from a brief rule without being stated, or `decision <file>`), and how a reviewer checks it. Never reuse a prefix that `SPECS.md` will need for its own numbering.
- **Accessibility and other reusable rules:** read Accessibility rule set shared by past builds (newest first; all public Sun-flow repos):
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
Translate the web- and TypeScript-specific parts to Rust: in Rust, "pure and immutable by default" means no global mutable state, values immutable unless declared mut, and simulation logic kept apart from rendering and I/O so it stays deterministic and testable. The commands are in the test command field., keep the rules that fit this project, and add them to the definition of done as their own numbered group, citing where each came from.
- **`open-questions.md`**: an Open table (number Q1, Q2 ..., the question, a proposed default that stays within the brief, what it affects) and an Answered table. Ask about every gap, ambiguity, unstated format, and conflict between sources.
- **`decisions/`**: one note per decision or batch of answers from Mae, named `YYYY-MM-DD-<slug>.md`, in their words, saying what it changes. A note that replaces an earlier one marks the old note `superseded by <file>`.
- **`domain.md`**: the entities, their relationships, and the consistency rules any example or hardcoded data must satisfy.
- **`deliverables/`**: one checklist per deliverable in 1. SPECS.md describing the planned base implementation of the game, a full rewrite of the existing codebase
2. A visual proposal for each core screen of the game proposed in SPECS.md, as a static mockup image per screen, committed under `design/`
3. An overhauled prototype of the mech game, built off of SPECS.md, replacing the existing code in `src/` (which stays untouched until SPECS.md merges), each item referencing definition-of-done IDs. The `SPECS.md` checklist holds the required outline (Phase 3), and one more checklist holds a final review script that mirrors how the work will be evaluated.
- **`todo.md`**: the plan as phases with checkboxes, top to bottom. The first unticked box is always the next action. A box is ticked in the commit that finishes it. No status block that every session rewrites.
- **`setup.md`**: the session routine (below), the repository facts, "Rules that are easy to break", "Which source wins" (on what to build: brief, then decisions, then definition of done, then `SPECS.md`, then checklists; on what exists: git and the files themselves; when two disagree, correct the lower one and never change the brief), "Where things go" (a table: each kind of fact and its one home), tools, and a dated "Gotchas and preferences" list.
- **`work/`** and **`log/`**, each with a README giving its rules and format:
    - A work file is named for its branch (every character other than a letter, digit, `.`, `_` or `-` becomes `-`). Its first line is `# <goal in plain words>`, then: branch and PR, State, Next action, Tried and ruled out, Waiting on Mae, Last verified (command, result, UTC date). About 300 words. Only its own branch edits it.
    - A log entry is named `YYYY-MM-DD-HHMM-<slug>.md` in UTC, with: date and who, PR and branch, Input, Changed, Verified, Open. Never edited once merged. Nothing keeps a list of entries, so parallel branches never conflict on a shared table.
- **`_templates/context-note.md`**: front matter (title, topic, sources, updated, status) and Summary, Details, Open questions, Related.
- **`check.py`**: a script needing only Python 3 and git that changes nothing and exits 1 on any failure. It checks: (1) no commit creates, changes or deletes a file matching src/** unless `SPECS.md` was first committed alone, earlier, counting only commits after the kickoff's baseline (the default branch's commit when this kickoff began, recorded in `setup.md`), and no uncommitted change in the working tree touches such a file before then; (2) every relative Markdown link in `context/` and every `@` import in the root agent files resolves; (3) every file in `context/` appears in the README index; (4) every definition-of-done ID mentioned anywhere is defined exactly once and is covered by some deliverable checklist; (5) every question number mentioned has a row in `open-questions.md`; (6) log and work file names follow their rules, and no work file survives on the default branch; (7) nothing is committed on a local default branch that is not on the remote. It also lists every unmerged remote branch with the goal line of its work file, so a new session sees work in flight. Add a short test for the commit-order check.
- **Root `AGENTS.md` and `CLAUDE.md`**: short pointers, no project facts. They say "read these two files in full first", import `context/README.md` and `context/todo.md` (each `@context/...` line alone on its line, no backticks), and restate the rules that cannot wait: spec before code, never commit to the default branch, run `python3 context/check.py` at start and before every push, and claim and close work with work files and log entries.
- If the repository has CI, run `check.py` and cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test
(cargo check for a fast type-check while working)
The existing code is exempt until it is overhauled. On main at 9c2f526, `cargo test` passes (18 tests), but `cargo fmt --check` and clippy fail on the old code (6 clippy errors). Do not fix old files only to make these pass; every new or rewritten file must pass all three. on every pull request.

**Session routine** (write it into `setup.md` and follow it yourself from now on):

1. Fetch, then work on a branch cut from the current remote default branch, or continue an unmerged branch that covers your task.
2. Read the "Start here" list.
3. Run `python3 context/check.py` and read all of it. If an unmerged branch covers the same work, read its work file and tell Mae before starting. Fix any failure you did not cause; if the failure is the spec-before-code rule, stop and tell Mae.
4. Claim: in your branch's first commit, add its work file and push.
5. While working, record each fact in its home in the turn you learn it, keep the work file current, and push unfinished work.
6. Before stopping, if unfinished: update the work file and push. If ready to merge: merge the remote default branch in, tick finished boxes in `todo.md`, and in one closing commit delete the work file and add a log entry. Run `check.py`, push, and open or update the pull request saying what it changes and what is left.

**GATE 1.** Open one pull request with `context/` and the root pointer files. In the pull request and in your reply to Mae, list every open question with its proposed default and ask them to answer or accept the defaults. Do not write `SPECS.md` until this pull request is merged, unless Mae says to go ahead on the defaults. When answers come, record them in `decisions/`, move each question to Answered, and fold any changed requirement into the definition of done first.

## Phase 3: Write SPECS.md

Write `SPECS.md` at the repository root. Its quality bar: a coding agent given only this file could build the whole deliverable without asking a single question. Follow this outline, and map every definition-of-done item to a section of it:

1. Product description: what it is, who uses it, what this deliverable is for.
2. Tech stack and constraints, exact (versions, URLs, banned tools).
3. Decisions and assumptions: every answered question and every accepted default, numbered (A1, A2 ...) with its source.
4. Visual or interface system, if any: colors, type, spacing, states, both themes if there are two.
5. One section per feature area, each with numbered specs. Each spec names a component, lists its contents, and defines its behavior.
6. Component inventory: purpose, anatomy, states, where used.
7. Interaction rules: exactly how each interactive pattern opens, closes, animates, and persists.
8. Accessibility rules, from the reusable rules group in the definition of done.
9. Data: the complete example or hardcoded dataset written out, plus derived values and formats, satisfying every rule in `domain.md`.
10. Acceptance criteria: a numbered list of verifiable conditions, at least one per interactive behavior and one per evaluation point in the brief.
11. Out of scope.

Then:

- Cross-check the data against `domain.md` and every derived number by hand.
- **Cold-read test:** give `SPECS.md` alone to a fresh agent and ask it to list every question it would need answered to build from it. Fix the spec until the list is empty. Record the result in your log entry.
- Commit `SPECS.md` **alone**: that commit touches no other file. Put it in its own pull request holding only that commit, so it stays alone however the pull request is merged (tell Mae not to squash it together with anything else). Ticking boxes and the log entry go in a separate, later pull request.

**GATE 2.** Stop and ask Mae to merge the `SPECS.md` pull request. Create, change or delete no file matching src/** until it is on the default branch and `check.py` passes on a fresh fetch.

## Phase 4: Build, bound to the spec

- Cut every build branch from the default branch after the `SPECS.md` merge.
- Build in the order the deliverable checklist gives: shared foundation first, then feature areas, then cross-cutting passes (responsive, accessibility), then the final review.
- **The spec leads.** If the build needs something the spec does not say, or must differ from it, change `SPECS.md` first in a commit of its own, then build. Never let the build and the spec drift.
- Write tests from the spec and the acceptance criteria before the code, and watch them fail for the expected reason before making them pass. Expected values come from the spec or a hand calculation, never from running the code. Never weaken, skip or delete an existing test to get green; if a test looks wrong, stop and tell Mae.
- Give each feature area its own marked region in the code so parallel branches do not conflict, and record those conventions, plus any idea ruled out for good, in `setup.md`.
- Each pull request says which spec sections and definition-of-done IDs it covers and how you verified them.
- A design tool or mockup is guidance only. Record where it diverges from the definition of done, adopt what fits through a spec change, and reject the rest in writing.

## Phase 5: Final review and handoff

- Run the final review checklist against every definition-of-done item, in every target environment from - Language: Rust.
- Everything else is open. For every system (rendering, windowing and input, UI, networking and the netcode model, simulation structure, pathfinding, physics and collision, audio, serialization, logging, dev tools and test environment, build and packaging) research the options and propose two or three with a recommendation, as open questions before `SPECS.md`. The current stack (macroquad 0.4, matchbox_socket WebRTC peer-to-peer, deterministic lockstep at 60 FPS with state hashing and rollback-and-replay, serde + bincode, tokio, log + simplelog) is one option, not the default.
- 2 to 8 players per match.
- Low reliance on graphical rendering: simple visuals; the simulation and the netcode carry the game.
- Windows and Linux desktop application.
- Runs on average hardware..
- Fix what fails and re-run only the failing checks.
- Tick the remaining boxes, close your work file with a log entry, and tell Mae the work is ready for review, with the pull request links.

## How to report to Mae

Lead with the outcome or the question. Name each open question with its proposed default. Back every "done" with the command you ran and its result, and say what you did not run.
