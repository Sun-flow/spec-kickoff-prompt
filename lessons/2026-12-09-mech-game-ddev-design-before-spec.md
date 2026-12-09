# A rewrite needs a design stage, an audit of the old code, and a bounded first build

Project: `projects/mech-game-ddev`   Stage: fill

## What happened

The goal for the first project is to overhaul an existing game into a new implementation, with the design talked through before anything is built. Reading the prompt against that goal showed that it went straight from the rule book to `SPECS.md`, and let the agent carry on with its own proposed defaults. That suits a client brief that fixes everything. It does not suit a project whose stack and design are open. Filling the fields also showed that long values, pasted into the middle of sentences, made the prompt hard to read.

## Proposed change

All applied in PR 2:

- **Design phase and gate** (new Phase 3, Gate 2): a design index with one row per system, a note with two or three options per real choice, evidence from current sources, and the reviewer's own choice on every row. Defaults and silence do not pass the gate. `SPECS.md` is written only from those choices.
- **Legacy audit** (Phase 1, when `[[EXISTING CODE]]` is not "none"): `context/legacy.md` lists every feature, system and known bug with a proposed keep, change or drop, plus the lessons the old work learned. Only the reviewer settles a row.
- **Spikes**: throwaway experiments in `spikes/`, exempt from the spec-before-code rule, never used by the build, quoted in the design notes.
- **Rough wireframes** of each core screen in the design pull request, for projects with screens.
- **`[[SPEC OUTLINE]]`**: the outline of `SPECS.md` is a field. The old outline is the standard example in `fields.md`, and a project can bring its own.
- **`[[FIRST MILESTONE]]`**: the spec marks what belongs to the first milestone, the build stops there, and the rest waits under "Later".
- **Layout**: each long field sits in its own block under a bold label at the top of the prompt, and the phases refer to those blocks by name. Only `REVIEWER` and `IMPLEMENTATION FILES` are still used inside sentences.
- **`fill.py --check`** also compares the page's hints and examples with `fields.md`, and fails when `index.html` or a project's prompt is stale.

Status: applied in PR 2
