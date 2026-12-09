# Mech Game Dev: notes for the kickoff

Status: **fields settled and confirmed by Mae, prompt ready, not run yet.** The one thing still undefined is "average hardware", which the kickoff asks about at Gate 1.

Template changes are tracked apart from this folder: they live in `prompt.md`, `fields.md` and `lessons/`, and reach `main` through their own pull request. This folder holds only what is specific to Mech Game Dev.

## The repo as it stands (checked 2026-12-09, `origin/main` at 9c2f526)

- Public repo, default branch `main`. No CI (`.github/` absent).
- Rust 2021, one binary crate, about 9,600 lines in `src/` (36 files), 13 unit kinds. Stack: macroquad 0.4 (2D rendering), matchbox_socket 0.10 (WebRTC peer-to-peer), serde + bincode, tokio, log + simplelog.
- A 2-player game today: Lobby, Draft/Ban, Build, Waiting, Battle, Round Result, Game Over. Single player against an AI, or peer-to-peer multiplayer. Deterministic lockstep at 60 FPS with state hashing and rollback-and-replay recovery. Multi-peer is on the roadmap.
- Existing docs that could count as input: `balance/` (units, techs, matchup design notes), `docs/superpowers/specs/` and `plans/` (seven refactor designs), and `.claude/` (CLAUDE.md, GUIDELINES.md, PLANNING.md, TASKS.md, CHANGELOG.md, three skills).
- The draft's test command against `main`: `cargo test` passes (18 tests, all in `src/determinism.rs`); `cargo fmt --check` fails (unformatted files); `cargo clippy --all-targets -- -D warnings` fails with 6 errors (3 "very complex type", 3 "too many arguments").

## Round 1: gaps and Mae's answers (2026-12-09)

1. **Brief sources out of reach.** Answer: the session that runs the kickoff reads the game files through a remote session on Mae's machine. Folded into BRIEF SOURCES, with a rule never to commit the game's own files (copyrighted, and the repo is public). The existing repo is covered by EXISTING CODE and the legacy audit.
2. **`src/**` already exists.** Answer: "no edits or changes in src until" SPECS.md merges. Applied to the template itself (rule 3, `check.py` check 1 and Gate 2 now forbid creating, changing or deleting matching files, counted from a baseline commit), so it also works for any repo that already has code. Deliverable 3 says the rewrite replaces `src/`.
3. **Technical constraints.** Answer: the stack is open; research and propose options for every system; 2 to 8 players; low reliance on graphical rendering. Folded in. Rust stays fixed (the subject says "Written in Rust").
4. **Test command fails on `main`.** Answer: the old code is exempt until overhauled. Folded into TEST COMMAND.
5. **Existing `.claude/` rules.** Answer: assess them for the template and for future development. Assessment below; the outcome is folded into EXISTING CODE.
6. **Small fixes.** Answer: yes. REPO names the default branch and that the repo is public; deliverable 3 says `SPECS.md`; deliverable 2 is a static mockup image per screen under `design/`.
7. **Past build rules live in other repos.** Unchanged; the field's summaries carry the rules if a link fails.

Still open, left for the kickoff's own open questions at Gate 1: what "average hardware" means (proposed: a 2018 laptop with integrated graphics at 1080p, 60 FPS simulation), and whether 1000s of entities is per match across all 8 players.

## Round 2: design before building (2026-12-09)

Mae's goal: overhaul the old code into a new implementation, perhaps from the ground up, with the design discussed before anything is built. Her answers to the seven proposals:

| Proposal | Answer | Where it landed |
| --- | --- | --- |
| 1. A design gate between the rule book and SPECS.md | Approved | Template: Phase 3 and Gate 2 |
| 2. An audit of the old code before any design work | Strongly approved | Template: legacy audit. Here: EXISTING CODE says what is there, the plan, and what is already decided |
| 3. Throwaway spikes | Approved | Template: `spikes/`. Here: TECH CONSTRAINTS names what to measure |
| 4. A game-shaped SPECS outline | Approved | Template: the outline is a field. Here: SPEC OUTLINE, 15 sections |
| 5. A "what's ours" section in the brief | Not needed for now: "we will not be cloning any games, just referencing them" | Here: BRIEF SOURCES calls Mechabellum a reference, kept out of the brief |
| 6. A defined first milestone | Given: a 2-player online match with accurate state-sync and six numbered points | Template: the field and the stop. Here: FIRST MILESTONE, in her words |
| 7. Wireframes before the spec freezes | "Include rough wireframes as part of the design" | Template: wireframes in the design pull request. Here: deliverable 2 notes the order |

Choices made while folding these in. Mae approved all four on 2026-12-09:

- **TECH CONSTRAINTS** says the first milestone delivers 2 players and the architecture must reach 8 without another rewrite. She gave "2 to 8 players" and a 2-player milestone; the link between them was an inference, now confirmed.
- **IMPLEMENTATION FILES** grew from `src/**` to `src/**, **/*.rs, Cargo.toml, Cargo.lock, build.rs`, so a rewrite cannot start early under a new folder name. `spikes/` is exempt.
- **Milestone point 6** ("any other proposals...") is written as: the agent proposes sections from the legacy audit and Mae decides which ones join.
- Mechabellum material goes in a reference note, not in `context/brief.md`, because the brief is "law" and a reference is not.

## Assessment of the existing `.claude/` setup

| Item | For the template | For the build | Outcome |
| --- | --- | --- | --- |
| `GUIDELINES.md` architecture and determinism principles | Lesson: existing code holds domain rules worth carrying | High: canonical IDs, fixed timestep, no float randomness, canonical ordering | Legacy audit, Lessons list |
| `CHANGELOG.md` decisions and fixed desync bugs | None | High: why time dilation, sync barrier, unit IDs in builds, sort by ID | Lessons list, then retired |
| `TASKS.md` backlog, `PLANNING.md` roadmap | None | Medium: candidate features and known weak spots | Legacy audit, then retired |
| `CLAUDE.md` rules 4, 9, 10 (verify before done, re-read before edit, rename search checklist) | Worth adding to the template's rules for any compiled language | Keep | Moved to `context/setup.md` |
| `CLAUDE.md` phased execution (5 files, wait for approval) and sub-agent swarming | Conflicts with the prompt's phases and gates | Drop | Dropped |
| `CLAUDE.md` Step 0 dead-code cleanup, read budget, truncation notes | None | Low for a rewrite | Dropped |
| `rules/session-hygiene.md`, `handoff` and `update-docs` skills | The prompt's work files and log entries do this job | Superseded | Retired |
| `condense-repo` skill | None | Useful for later cleanup passes | Kept |
| Skill-gap awareness ("pause and discuss a missing skill") | Small, worth considering for the template | Keep | Lesson |

## Lessons for the template

Template-level lessons from this project are in [first-fill](../../lessons/2026-12-09-mech-game-ddev-first-fill.md) and [design-before-spec](../../lessons/2026-12-09-mech-game-ddev-design-before-spec.md).
