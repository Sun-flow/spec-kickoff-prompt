# Spec kickoff prompt

A one-shot prompt that starts a new project with an AI coding agent. The agent gathers the brief (and audits any code already in the repo), builds a rule book in `context/`, works out the design with the reviewer as options per system, writes and lands `SPECS.md` on its own, and only then builds the first milestone to the spec. It stops at three gates for review: the rule-book pull request, the design pull request, and the `SPECS.md` pull request.

It began as the pipeline used on AgentHub-Dashboard (Nov–Dec 2026), with everything specific to that project stripped out.

## The live page

**https://claude.ai/artifact/LYPZ2JBtNgndbPoB4uSwG2** (artifact slug `9e3f96f2-b7bd-4f36-bd07-5a237a259287`)

The page has a form with one field per placeholder, and it shows the finished prompt as you fill it in. Fields still empty are coral, and filled values are green. You can copy the result or download it as a `.md` file. Drafts are saved with the artifact, not in the browser, so they follow you between devices.

## Files

| File | What it is |
| --- | --- |
| `prompt.md` | The prompt text, with `[[PLACEHOLDER]]` fields. **Edit this one to change the prompt.** |
| `page-template.html` | The page, with `@@PROMPT@@` where the prompt goes. Edit it to change the form or the layout. |
| `build.py` | Puts `prompt.md` into the template and writes `index.html`. |
| `index.html` | The built page that gets published. Never edit it by hand. |
| `fields.md` | Field guide: what goes in each placeholder, with an example and what to check before kickoff. |
| `fill.py` | Fills `prompt.md` with one project's values: `python3 fill.py projects/<name>`. `python3 fill.py --check` checks that the prompt, the field guide, the page's form and every project list the same fields, that the page shows the guide's hints and examples, and that `index.html` and every project's prompt are freshly built. |
| `projects/` | One folder per project: its `fields.md` values, the built `kickoff-prompt.md`, and `notes.md` with open gaps. See [projects/README.md](projects/README.md). |
| `lessons/` | What each project taught us about the template, one file per lesson, with a proposed change and its status. See [lessons/README.md](lessons/README.md). |

## Writing a project's prompt

The live page is quick for a first draft. The repo is where a project's prompt is kept and reviewed: put its values in `projects/<name>/fields.md`, run `python3 fill.py projects/<name>`, and commit both files. Lessons from each run go in `lessons/`, and the ones that change the template land in `prompt.md`.

Placeholders: `PROJECT NAME`, `REPO`, `REVIEWER`, `SUBJECT MATTER`, `BRIEF SOURCES`, `EXISTING CODE`, `GRADED RULES`, `TECH CONSTRAINTS`, `DELIVERABLES`, `FIRST MILESTONE`, `PAST BUILD RULES`, `TEST COMMAND`, `IMPLEMENTATION FILES`, `SPEC OUTLINE`. If you add or rename one in `prompt.md`, also change `fields.md` and the `F` list at the top of the script in `page-template.html`, which builds the form. `python3 fill.py --check` tells you what is out of step.

## Changing the page (for an agent)

1. Edit `prompt.md` and/or `page-template.html`. Then run `python3 build.py`.
2. Republish `index.html` to the artifact slug above: `publish_files` with that `slug`, the live `base_version` from `get_artifact`, and the file served as `index.html`.
3. The page declares the `db` and `downloads` capabilities. A republish keeps them. Don't remove them, or the saved drafts stop loading.
4. Commit and push.

## Saved drafts (the artifact database)

Collection `drafts` holds one document per draft:

    { "name": "Mech Game Dev", "vals": { "PROJECT NAME": "...", "TEST COMMAND": "..." }, "updated": 1796789600000 }

- To read the drafts, use `db_list` on collection `drafts` (or `db_get` for `drafts/<id>`) with the slug.
- To fill in a field, use `db_write` with `op: "merge"`, the document's current `ifVersion`, the changed `vals` key, and an `updated` value later than the stored one. An open page then shows the change straight away. Always read a draft first, because the person may have edited it since you last looked.
- The page never overwrites a field that is in focus, and it ignores a remote copy that is older than its own unsaved edits.
