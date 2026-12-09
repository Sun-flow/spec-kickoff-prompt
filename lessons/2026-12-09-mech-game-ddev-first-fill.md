# The template assumes an empty repo and reachable inputs

Project: `projects/mech-game-ddev`   Stage: fill

## What happened

Filling the fields for the first real project (a rewrite of an existing Rust game) showed five places where the prompt assumes a greenfield repo or a perfect fill:

1. Rule 3 and `check.py` forbid any implementation file in the tree or in history before `SPECS.md`. A repo that already has code fails that on day one.
2. The only brief source was a path on the reviewer's own computer, which a cloud session cannot read.
3. The test command already failed on the default branch (fmt and clippy), so the first CI run would fail on code the agent did not write.
4. The repo already had its own agent rules (`.claude/CLAUDE.md` and friends), which the prompt's root pointers and `context/` would contradict.
5. The repo field had no default branch, though the field asks for one.

## Proposed change

- Rule 3, `check.py` check 1 and Gate 2: forbid creating, changing or deleting implementation files (not their existence), counted from a baseline commit recorded at kickoff. **Applied in PR 2** (Mae: "no edits or changes in src until").
- Worth adding to the prompt's rules for compiled languages, from mech-game-ddev's old `.claude/CLAUDE.md`: re-read a file before editing it and check the edit applied; when renaming, search separately for calls, type-level uses, string literals, imports and re-exports.
- Worth adding to `setup.md`'s routine: if a task needs a skill or tool the session lacks, stop and tell the reviewer what kind of skill would help instead of improvising.
- A field for what is already in the repo. **Applied in PR 2** as `[[EXISTING CODE]]`, which also starts the legacy audit; old agent instruction files are rows in that audit.
- Phase 0: run the test command once on the default branch and record the result, so failures that are already there are known. **Applied in PR 2.**
- `fields.md` now has "Check before kickoff" lines for REPO, BRIEF SOURCES, TECH CONSTRAINTS, IMPLEMENTATION FILES, PAST BUILD RULES and TEST COMMAND.

Status: applied in PR 2, except the two rule ideas from the old `.claude/CLAUDE.md` (edit checks, and stopping when a skill is missing), which are still proposed
