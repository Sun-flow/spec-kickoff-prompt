# Lessons

What each project taught us about the kickoff prompt. This is how the template gets better.

## Adding a lesson

One file per lesson batch, named `YYYY-MM-DD-<project>-<slug>.md`, so parallel branches never edit the same file. Write it when you learn it: while filling the fields, at a gate, or after the build.

```markdown
# <one-line summary>

Project: <projects/<name>>   Stage: fill | gate 1 | gate 2 | build | review

## What happened
<what went wrong or right, with links to PRs or commits>

## Proposed change
<the change to prompt.md, fields.md or the page, or "none, just noting it">

Status: proposed | applied in <commit or PR> | rejected (<why>)
```

## Applying a lesson

Change `prompt.md` (and `page-template.html` if a field changes), run `python3 build.py` and `python3 fill.py --check`, republish the page (see the main README), then set the lesson's Status to `applied in <PR>`. If a field's advice changed, add a "Check before kickoff" line to `fields.md`.
