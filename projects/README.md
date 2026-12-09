# Projects

One folder per project that uses the kickoff prompt.

| File | What it is |
| --- | --- |
| `fields.md` | The project's values, one `## FIELD NAME` heading per placeholder. **Edit this one.** |
| `kickoff-prompt.md` | The finished prompt, built by `python3 fill.py projects/<name>`. Never edit it by hand. Paste it into a new session on the target repo, or commit it there as `docs/kickoff-prompt.md`. |
| `notes.md` | The target repo's facts as checked, open gaps with proposed answers, and the run's status (not run, gate 1, gate 2, building, done). |

## Starting a new project

1. Create `projects/<repo-name>/fields.md` with one `## FIELD NAME` heading per field (copy another project's file, or the headings of the field guide) and fill in the values. [`../fields.md`](../fields.md) says what goes in each field and what to check first. A draft on the live page can be copied over field by field instead.
2. Check the target repo against the "Check before kickoff" lines, and list what is still open in `notes.md`.
3. Run `python3 fill.py projects/<repo-name>`. It reports any field still empty.
4. When the run teaches something about the template, add a file to [`../lessons/`](../lessons/).

| Project | Repo | Status |
| --- | --- | --- |
| [Mech Game Dev](mech-game-ddev/notes.md) | Sun-flow/mech-game-ddev | Fields confirmed, prompt ready, not run |
