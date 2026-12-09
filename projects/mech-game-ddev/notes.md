# Mech Game Dev: notes for the kickoff

Status: **fields settled with Mae's answers, prompt ready, not run yet.**

## The repo as it stands (checked 2026-12-09, `origin/main` at 9c2f526)

- Public repo, default branch `main`. No CI (`.github/` absent).
- Rust 2021, one binary crate, about 9,600 lines in `src/` (36 files). Stack: macroquad 0.4 (2D rendering), matchbox_socket 0.10 (WebRTC peer-to-peer), serde + bincode, tokio, log + simplelog.
- A 2-player game today: Lobby, Draft/Ban, Build, Waiting, Battle, Round Result, Game Over. Single player against an AI, or peer-to-peer multiplayer. Deterministic lockstep at 60 FPS with state hashing and rollback-and-replay recovery. Multi-peer is on the roadmap.
- Existing docs that could count as input: `balance/` (units, techs, matchup design notes), `docs/superpowers/specs/` and `plans/` (seven refactor designs), and `.claude/` (CLAUDE.md, GUIDELINES.md, PLANNING.md, TASKS.md, CHANGELOG.md, three skills).
- The draft's test command against `main`: `cargo test` passes (18 tests, all in `src/determinism.rs`); `cargo fmt --check` fails (unformatted files); `cargo clippy --all-targets -- -D warnings` fails with 6 errors (3 "very complex type", 3 "too many arguments").

## Gaps and Mae's answers (2026-12-09)

1. **Brief sources out of reach.** Answer: the session that runs the kickoff reads the game files through a remote session on Mae's machine. Folded into BRIEF SOURCES, with a rule never to commit the game's own files (copyrighted, and the repo is public). The existing repo docs are listed as reference inputs.
2. **`src/**` already exists.** Answer: "no edits or changes in src until" SPECS.md merges. Applied to the template itself (rule 3, `check.py` check 1 and Gate 2 now forbid creating, changing or deleting matching files, counted from a baseline commit), so it also works for any repo that already has code. Deliverable 3 says the rewrite replaces `src/`.
3. **Technical constraints.** Answer: the stack is open; research and propose options for every system; 2 to 8 players; low reliance on graphical rendering. Folded in. Rust stays fixed (the subject says "Written in Rust").
4. **Test command fails on `main`.** Answer: the old code is exempt until overhauled. Folded into TEST COMMAND.
5. **Existing `.claude/` rules.** Answer: assess them for the template and for future development. Assessment below; the outcome is folded into BRIEF SOURCES item 3.
6. **Small fixes.** Answer: yes. REPO names the default branch and that the repo is public; deliverable 3 says `SPECS.md`; deliverable 2 is a static mockup image per screen under `design/`.
7. **Past build rules live in other repos.** Unchanged; the field's summaries carry the rules if a link fails.

Still open, left for the kickoff's own open questions at Gate 1: what "average hardware" means (proposed: a 2018 laptop with integrated graphics at 1080p, 60 FPS simulation), and whether 1000s of entities is per match across all 8 players.

## Assessment of the existing `.claude/` setup

| Item | For the template | For the build | Outcome |
| --- | --- | --- | --- |
| `GUIDELINES.md` architecture and determinism principles | Lesson: existing code holds domain rules worth carrying | High: canonical IDs, fixed timestep, no float randomness, canonical ordering | Brief input (reference) |
| `CHANGELOG.md` decisions and fixed desync bugs | None | High: why time dilation, sync barrier, unit IDs in builds, sort by ID | Brief input, then retired |
| `TASKS.md` backlog, `PLANNING.md` roadmap | None | Medium: candidate features and known weak spots | Brief input, then retired |
| `CLAUDE.md` rules 4, 9, 10 (verify before done, re-read before edit, rename search checklist) | Worth adding to the template's rules for any compiled language | Keep | Moved to `context/setup.md` |
| `CLAUDE.md` phased execution (5 files, wait for approval) and sub-agent swarming | Conflicts with the prompt's phases and gates | Drop | Dropped |
| `CLAUDE.md` Step 0 dead-code cleanup, read budget, truncation notes | None | Low for a rewrite | Dropped |
| `rules/session-hygiene.md`, `handoff` and `update-docs` skills | The prompt's work files and log entries do this job | Superseded | Retired |
| `condense-repo` skill | None | Useful for later cleanup passes | Kept |
| Skill-gap awareness ("pause and discuss a missing skill") | Small, worth considering for the template | Keep | Lesson |

## Lessons for the template

Template-level lessons from this fill are in [../../lessons/2026-12-09-mech-game-ddev-first-fill.md](../../lessons/2026-12-09-mech-game-ddev-first-fill.md).
