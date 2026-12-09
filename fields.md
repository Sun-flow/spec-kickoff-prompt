# Field guide

What to write in each `[[PLACEHOLDER]]` of `prompt.md`. A project's own `projects/<name>/fields.md` uses the same `## NAME` headings.

Each entry here is the field's hint (its first line), then its example (the text after `Example:`, up to the next blank line). The live page shows the same hint and example, from the `F` list in `page-template.html`. `python3 fill.py --check` fails if the field lists, hints or examples drift apart.

Write "none" for a field that does not apply. An empty field stays as a placeholder in the prompt, and the agent will ask about it.

`REVIEWER` and `IMPLEMENTATION FILES` are used in the middle of sentences, so keep each to one line. Every other field sits in its own block at the top of the prompt and can be as long as it needs, lists included.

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

Check before kickoff: every source must be reachable by the session that runs the prompt. A cloud session cannot read a path on your own computer unless it is given a remote session there, so attach the file, commit it, link it, or say how the session gets access. A source that is only a reference (another product to learn from, not to copy) should say so.

## EXISTING CODE
What is already in the repo and the plan for it, or "none".

Example: A working prototype in src/ and notes in docs/. Rewrite it from the ground up, keeping its behaviour unless decided otherwise. The old code stays untouched until SPECS.md merges.

Anything other than "none" makes the agent write a legacy audit (`context/legacy.md`): every feature, system and known bug, each proposed as keep, change or drop, for the reviewer to decide. Say here how far the plan goes (extend it, refactor it, or rewrite it), and name anything already known to be kept or dropped, including old agent instruction files.

## GRADED RULES
Process rules from a client, grader or team, word for word.

Example: SPECS.md must be committed on its own before any code; reviewers read the git history.

## TECH CONSTRAINTS
Stack, banned tools, target devices.

Example: HTML, Tailwind via CDN and vanilla JS only; no backend; hardcoded data; desktop and tablet.

Check before kickoff: say what is fixed and what is open. Each open choice becomes a design note with options at Gate 2. If the repo already has code, its stack is not assumed to stay unless this field says so.

## IMPLEMENTATION FILES
Glob of files that may not be created, changed or deleted before SPECS.md merges.

Example: *.html, *.js, src/**

Matching files that already exist at kickoff may stay; rule 3 and `check.py` only look at commits after the kickoff's baseline commit. The `spikes/` folder is exempt. Cover the places a rewrite could start under a new name (a new folder, the build manifest), not only where the code is today.

## DELIVERABLES
Each output the project must hand over.

Example: 1. SPECS.md  2. a visual proposal from a design tool  3. the working prototype

## FIRST MILESTONE
The smallest slice the first build must deliver. The rest waits.

Example: Log in, look up a customer and change their plan, end to end. Refunds and reports wait for later.

The spec covers the whole product and marks what belongs to the first milestone. The build stops when the first milestone passes review. Write "everything in the deliverables" if there is no split.

## SPEC OUTLINE
The numbered outline SPECS.md must follow.

Example:
1. Product description: what it is, who uses it, what this deliverable is for.
2. Tech stack and constraints, exact (versions, URLs, banned tools).
3. Decisions and assumptions: every answered question, design choice and accepted default, numbered (A1, A2 ...) with its source.
4. Visual or interface system, if any: colors, type, spacing, states, both themes if there are two.
5. One section per feature area, each with numbered specs. Each spec names a component, lists its contents, and defines its behavior.
6. Component inventory: purpose, anatomy, states, where used.
7. Interaction rules: exactly how each interactive pattern opens, closes, animates, and persists.
8. Accessibility rules, from the reusable rules group in the definition of done.
9. Data: the complete example or hardcoded dataset written out, plus derived values and formats, satisfying every rule in `domain.md`.
10. Acceptance criteria: a numbered list of verifiable conditions, at least one per interactive behavior and one per evaluation point in the brief.
11. Milestones and out of scope.

The example is the standard outline for an app with a user interface. Use it as it is, or replace it with one shaped for the product (a game, a library, a service). Whatever the outline, the prompt itself requires numbered decisions, acceptance criteria, milestone marks and an out-of-scope list.

## PAST BUILD RULES
Repos or files whose rules carry over (accessibility, style).

Example: acme/old-dashboard: .agents/rules/accessibility.md

Check before kickoff: the session must be able to read the repos named here.

## TEST COMMAND
How tests run, or "none yet".

Example: node --test

Check before kickoff: run it on the current default branch. If it fails there, say so in the field and say whether the old code is exempt.
