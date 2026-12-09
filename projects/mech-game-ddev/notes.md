# Mech Game Dev: notes for the kickoff

Status: **fields imported, gaps open, prompt not run yet.**

## The repo as it stands (checked 2026-12-09, `origin/main` at 9c2f526)

- Public repo, default branch `main`. No CI (`.github/` absent).
- Rust 2021, one binary crate, about 9,600 lines in `src/` (36 files). Stack: macroquad 0.4 (2D rendering), matchbox_socket 0.10 (WebRTC peer-to-peer), serde + bincode, tokio, log + simplelog.
- A 2-player game today: Lobby, Draft/Ban, Build, Waiting, Battle, Round Result, Game Over. Single player against an AI, or peer-to-peer multiplayer. Deterministic lockstep at 60 FPS with state hashing and rollback-and-replay recovery. Multi-peer is on the roadmap.
- Existing docs that could count as input: `balance/` (units, techs, matchup design notes), `docs/superpowers/specs/` and `plans/` (seven refactor designs), and `.claude/` (CLAUDE.md, GUIDELINES.md, PLANNING.md, TASKS.md, CHANGELOG.md, three skills).
- The draft's test command against `main`: `cargo test` passes (18 tests, all in `src/determinism.rs`); `cargo fmt --check` fails (unformatted files); `cargo clippy --all-targets -- -D warnings` fails with 6 errors (3 "very complex type", 3 "too many arguments").

## Gaps to settle before running the prompt

Each has a proposed answer. Questions are numbered so replies can refer to them.

1. **Brief sources are out of reach.** The only source is a path on Mae's Windows PC, which a cloud session cannot read. Game install files are also mostly compiled assets, not a readable brief, and copying them into a public repo would publish someone else's copyrighted files. *Proposed:* Mae writes or dictates a short design brief (the Mechabellum features to copy and to leave out), and the existing `balance/` docs and the current game count as brief sources too.
2. **`src/**` already exists.** Rule 3 says no `src/**` file may exist on any branch, or in history, before `SPECS.md` lands alone. `main` already has 36 files there, so the rule and `check.py` fail on day one. *Proposed:* treat the current code as a reference input; set the rule to apply to files added after a named commit (9c2f526), and the rewrite either replaces `src/` in place after the spec merges or starts in a new path such as `game/**`.
3. **Technical constraints end with an empty bullet**, and say nothing about the existing stack. *Proposed:* fill in whether macroquad, matchbox (WebRTC peer-to-peer) and lockstep with rollback stay, or are open for the rewrite; also the player count to plan for (2 now, more later?), the target frame rate, and what "average hardware" means (for example a 2018 laptop with integrated graphics at 1080p).
4. **The test command fails on `main` today** (fmt and clippy, above). *Proposed:* say in the field that the old code is exempt until the rewrite replaces it, or fix fmt and clippy in a small PR first.
5. **Existing agent config.** `.claude/CLAUDE.md` has its own rules (phased edits of at most 5 files, required sub-agent swarms, `/handoff` docs). The prompt creates a root `CLAUDE.md` and a `context/` rule book. *Proposed:* the kickoff retires `.claude/TASKS.md`, `PLANNING.md` and `CHANGELOG.md` into `context/`, and keeps only the parts of `.claude/CLAUDE.md` Mae still wants, moved into `context/setup.md`.
6. **Small fixes.** The repo field has no default branch (*proposed:* "Sun-flow/mech-game-ddev, default branch main, public"). Deliverable 3 says `SPEC.md` (*proposed:* `SPECS.md`). Deliverable 2 does not say what a visual proposal is made with (*proposed:* static mockup images per screen, committed under `context/`).
7. **Past build rules live in other repos.** They are public, so a session can read them on GitHub, but only if its GitHub access reaches them. *Proposed:* keep as is; the summaries in the field already carry the rules if a link fails.

## Lessons for the template

Template-level lessons from this fill are in [../../lessons/2026-12-09-mech-game-ddev-first-fill.md](../../lessons/2026-12-09-mech-game-ddev-first-fill.md).
