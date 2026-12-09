# The template assumes an empty repo and reachable inputs

Project: [projects/mech-game-ddev](../projects/mech-game-ddev/notes.md)   Stage: fill

## What happened

Filling the fields for the first real project (a rewrite of an existing Rust game) showed five places where the prompt assumes a greenfield repo or a perfect fill:

1. Rule 3 and `check.py` forbid any implementation file in the tree or in history before `SPECS.md`. A repo that already has code fails that on day one.
2. The only brief source was a path on the reviewer's own computer, which a cloud session cannot read.
3. The test command already failed on the default branch (fmt and clippy), so the first CI run would fail on code the agent did not write.
4. The repo already had its own agent rules (`.claude/CLAUDE.md` and friends), which the prompt's root pointers and `context/` would contradict.
5. The repo field had no default branch, though the field asks for one.

## Proposed change

- Add a field such as `[[EXISTING CODE]]`: "none", or what is already in the repo and what happens to it (reference only, rewritten in place, removed). Rule 3 and `check.py` check 1 then apply only to files added after a named baseline commit.
- Add to Phase 0: list any existing agent config files and record in `open-questions.md` whether each is kept, merged into `context/` or retired.
- Add to Phase 0: run the test command once on the default branch and record the result in `setup.md`, so pre-existing failures are known.
- `fields.md` now has "Check before kickoff" lines for REPO, BRIEF SOURCES, TECH CONSTRAINTS, IMPLEMENTATION FILES, PAST BUILD RULES and TEST COMMAND.

Status: proposed (the `fields.md` hints are applied in this PR; the prompt changes wait for Mae)
