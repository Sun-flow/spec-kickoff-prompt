# Field guide

What to write in each `[[PLACEHOLDER]]` of `prompt.md`. A project's own `projects/<name>/fields.md` uses the same `## NAME` headings, and `python3 fill.py --check` fails if the lists drift apart. The live page shows the first line of each entry as its hint and the example as its "e.g." text (the `F` list in `page-template.html`).

Write "none" for a field that does not apply. An empty field stays as a placeholder in the prompt, and the agent will ask about it.

"Check before kickoff" lines come from past fills. Add one when a fill goes wrong (see `lessons/`).

## PROJECT NAME
The product or assignment name.

Example: Acme Billing Console

## SUBJECT MATTER
One or two sentences on what it is and who uses it.

Example: An internal admin panel where support staff look up customers, change subscription plans and issue refunds.

## REPO
GitHub owner/name, and the default branch.

Example: acme/billing-console, default branch main

Check before kickoff: name the default branch, and say whether the repo is public. A public repo changes what may be committed.

## REVIEWER
Who answers questions and merges pull requests.

Example: mae

## BRIEF SOURCES
Every input and where it is: files, links, screenshots, messages.

Example: brief.pdf and rubric.png attached to this message; the client email pasted below.

Check before kickoff: every source must be reachable by the session that runs the prompt. A cloud session cannot read a path on your own computer, so attach the file, commit it, or link it. If the repo already has docs or code that count as input, list them here too.

## GRADED RULES
Process rules from a client, grader or team, word for word.

Example: SPECS.md must be committed on its own before any code; reviewers read the git history.

## TECH CONSTRAINTS
Stack, banned tools, target devices.

Example: HTML, Tailwind via CDN and vanilla JS only; no backend; hardcoded data; desktop and tablet.

Check before kickoff: if the repo already has code, say which parts of its stack are kept and which are open to change.

## IMPLEMENTATION FILES
Glob of files that may not be created, changed or deleted before SPECS.md merges.

Example: *.html, *.js, src/**

Matching files that already exist at kickoff may stay; rule 3 and `check.py` only look at commits after the kickoff's baseline commit. If the repo already has code, say in the field what happens to it once the spec merges (rewritten in place, removed, or kept).

## DELIVERABLES
Each output the project must hand over.

Example: 1. SPECS.md  2. a visual proposal from a design tool  3. the working prototype

## PAST BUILD RULES
Repos or files whose rules carry over (accessibility, style).

Example: acme/old-dashboard: .agents/rules/accessibility.md

Check before kickoff: the session must be able to read the repos named here.

## TEST COMMAND
How tests run, or "none yet".

Example: node --test

Check before kickoff: run it on the current default branch. If it fails there, say so in the field, or the agent's first CI run will fail on code it did not write.
