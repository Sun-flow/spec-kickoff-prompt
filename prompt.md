# Project kickoff: brief → rule book → design → SPECS.md → build

You are starting **[[PROJECT NAME]]**.

Repository: [[REPO]]

Your reviewer is **[[REVIEWER]]**. Only they answer open questions, make design choices, approve exceptions, and merge pull requests.

**What we are building**

[[SUBJECT MATTER]]

**Inputs (the brief)**

[[BRIEF SOURCES]]

**What is already in the repository, and the plan for it**

[[EXISTING CODE]]

**Hard rules from the client, grader or team, verbatim**

[[GRADED RULES]]

**Technical constraints**

[[TECH CONSTRAINTS]]

**Deliverables, in order**

[[DELIVERABLES]]

**First milestone (the first build stops here)**

[[FIRST MILESTONE]]

**Rules to reuse from past builds**

[[PAST BUILD RULES]]

**Test command**

[[TEST COMMAND]]

Your job is to plan this project and then execute the plan, in the phases below, in order. Each phase depends on the one before it. Do as much as you can in this session, and stop at the three gates marked **GATE**.

## Rules that apply from the first minute

1. **The brief is law.** Where any other document, design, habit or idea disagrees with the brief, the brief wins. Only [[REVIEWER]] can approve a departure from it, and each approved departure is listed at the top of the brief file.
2. **Never commit to the default branch.** Every change, planning notes included, goes on a branch and reaches the default branch through a pull request that [[REVIEWER]] merges. Never merge your own pull request.
3. **Spec before code.** No file matching [[IMPLEMENTATION FILES]] may be created, changed or deleted on any branch, even as a scratch file, until `SPECS.md` has been committed alone and that commit is on the default branch. Matching files that already exist when this kickoff starts may stay as they are until then. The one exception is the `spikes/` folder (Phase 3). Git history cannot be taken back.
4. **Fetch first.** A cloud clone can start far behind the remote. Run `git fetch origin --prune` before reading anything, and cut branches from the current `origin/<default branch>`.
5. **Write it down in the turn you learn it, and push.** The next session starts with no memory of this one and sees only what is on GitHub. Unpushed work is lost.
6. **Never guess silently.** When the brief is unclear, record the question with a proposed default that stays within the brief, then keep working on that default.
7. **Design before spec.** A default keeps the planning moving, but it never settles a design choice or the fate of anything already in the repository. Those are put to [[REVIEWER]] as options with evidence, and `SPECS.md` is written only from the choices they make (Gate 2).

## Phase 0: Orient

- Fetch, read the repository as it stands, and read every input listed under "Inputs" above.
- If the repository already has a `context/` folder or a `SPECS.md`, read it, work out which phase the project is in from what is merged, and continue from there instead of starting over.
- Note the baseline for `setup.md`: the default branch's commit as this kickoff begins, and the result of running the test command on it, if there is one. A failure that is already there is listed as known. Do not change old files only to make it pass.

## Phase 1: Gather the brief

- Create `context/brief.md`: a complete, faithful transcription of every brief source, split into numbered sections (B0, B1, B2 ...). Keep the client's wording. Put your own notes in square brackets. Open the file with the line "The brief is law" and the list of approved departures (none yet).
- Put [[REVIEWER]]'s own context messages in the brief too, as their own section.
- Raw inputs (screenshots, PDFs, exports) may sit in `context/_raw/` while you transcribe them. Delete them in a later commit once they are fully synthesized; git history keeps them. Say in the log entry which commit still has them.
- **Legacy audit.** If the note above on what is already in the repository says anything other than "none", create `context/legacy.md`: an inventory of the repository at the baseline commit, written from reading the code and, where you can, running it (say which, per row). Give one row to every feature, screen, system, tool, data set and document, and one to every known bug or weak spot. Each row has an ID (L1, L2 ...), what it is and where it lives, how it behaves today, a proposed fate (**keep**, **change** or **drop**) with a one-line reason, and an empty Decision column for [[REVIEWER]]. Add a "Lessons" list: what the old work learned the hard way (bugs fixed, approaches tried and ruled out, constraints discovered), each with its source (commit, file or document). Include any agent instruction files and planning documents already there, proposing for each whether its rules move into `context/setup.md` or are retired, so that only one set of rules is in force once the rule-book pull request merges. Nothing is carried over and nothing is dropped silently: only [[REVIEWER]]'s decision settles a row.

## Phase 2: Build the rule book

Create these files in `context/`. Keep the folder lean: change an existing file before adding a new one, and add no file or routine that a short-lived session will not keep up.

- **`README.md`**: one paragraph on what the project is, a numbered "Start here" reading list (brief, definition of done, to-do, setup, open questions and decisions, the legacy audit and the design index once they exist, the deliverable checklist in hand), and an index table with one row per file or folder in `context/`.
- **`definition-of-done.md`**: every expectation in the brief as a numbered, checkable item, grouped by category with a letter prefix (for example P for process, S for spec content, T for technical constraints, then one group per feature area, and W for accessibility). Each row has an ID, the requirement, its source (the brief section, `derived` when it follows from a brief rule without being stated, `legacy <ID>`, or `decision <file>`), and how a reviewer checks it. Never reuse a prefix that `SPECS.md` will need for its own numbering.
- **Accessibility and other reusable rules:** read the sources listed under "Rules to reuse from past builds" above, keep the rules that fit this project, and add them to the definition of done as their own numbered group, citing where each came from.
- **`open-questions.md`**: an Open table (number Q1, Q2 ..., the question, a proposed default that stays within the brief, what it affects) and an Answered table. Ask about every gap, ambiguity, unstated format, and conflict between sources.
- **`decisions/`**: one note per decision or batch of answers from [[REVIEWER]], named `YYYY-MM-DD-<slug>.md`, in their words, saying what it changes. A note that replaces an earlier one marks the old note `superseded by <file>`.
- **`domain.md`**: the entities, their relationships, and the consistency rules any example or hardcoded data must satisfy.
- **`deliverables/`**: one checklist per deliverable listed above, each item referencing definition-of-done IDs. The `SPECS.md` checklist holds the required outline (Phase 4), and one more checklist holds a final review script that mirrors how the work will be evaluated.
- **`todo.md`**: the plan as phases with checkboxes, top to bottom. The first unticked box is always the next action. A box is ticked in the commit that finishes it. Work beyond the first milestone sits under a "Later" heading at the bottom, without checkboxes. No status block that every session rewrites.
- **`setup.md`**: the session routine (below), the repository facts, "Rules that are easy to break", "Which source wins" (on what to build: brief, then decisions, then definition of done, then `SPECS.md`, then checklists; on what exists: git and the files themselves; when two disagree, correct the lower one and never change the brief), "Where things go" (a table: each kind of fact and its one home), tools, and a dated "Gotchas and preferences" list.
- **`work/`** and **`log/`**, each with a README giving its rules and format:
    - A work file is named for its branch (every character other than a letter, digit, `.`, `_` or `-` becomes `-`). Its first line is `# <goal in plain words>`, then: branch and PR, State, Next action, Tried and ruled out, Waiting on [[REVIEWER]], Last verified (command, result, UTC date). About 300 words. Only its own branch edits it.
    - A log entry is named `YYYY-MM-DD-HHMM-<slug>.md` in UTC, with: date and who, PR and branch, Input, Changed, Verified, Open. Never edited once merged. Nothing keeps a list of entries, so parallel branches never conflict on a shared table.
- **`_templates/context-note.md`**: front matter (title, topic, sources, updated, status) and Summary, Details, Open questions, Related.
- **`check.py`**: a script needing only Python 3 and git that changes nothing and exits 1 on any failure. It checks: (1) no commit creates, changes or deletes a file matching [[IMPLEMENTATION FILES]] unless `SPECS.md` was first committed alone, earlier, counting only commits after the kickoff's baseline (the default branch's commit when this kickoff began, recorded in `setup.md`), and no uncommitted change in the working tree touches such a file before then; (2) every relative Markdown link in `context/` and every `@` import in the root agent files resolves; (3) every file in `context/` appears in the README index; (4) every definition-of-done ID mentioned anywhere is defined exactly once and is covered by some deliverable checklist; (5) every question number mentioned has a row in `open-questions.md`; (6) log and work file names follow their rules, and no work file survives on the default branch; (7) nothing is committed on a local default branch that is not on the remote; (8) once `SPECS.md` exists, every row of `legacy.md` and of the design index has a decision; (9) no file outside `spikes/` and `context/` mentions a path inside `spikes/`. It also lists every unmerged remote branch with the goal line of its work file, so a new session sees work in flight. Add a short test for the commit-order check.
- **Root `AGENTS.md` and `CLAUDE.md`**: short pointers, no project facts. They say "read these two files in full first", import `context/README.md` and `context/todo.md` (each `@context/...` line alone on its line, no backticks), and restate the rules that cannot wait: spec before code, never commit to the default branch, run `python3 context/check.py` at start and before every push, and claim and close work with work files and log entries.
- If the repository has CI, run `check.py` and the test command on every pull request.

**Session routine** (write it into `setup.md` and follow it yourself from now on):

1. Fetch, then work on a branch cut from the current remote default branch, or continue an unmerged branch that covers your task.
2. Read the "Start here" list.
3. Run `python3 context/check.py` and read all of it. If an unmerged branch covers the same work, read its work file and tell [[REVIEWER]] before starting. Fix any failure you did not cause; if the failure is the spec-before-code rule, stop and tell [[REVIEWER]].
4. Claim: in your branch's first commit, add its work file and push.
5. While working, record each fact in its home in the turn you learn it, keep the work file current, and push unfinished work.
6. Before stopping, if unfinished: update the work file and push. If ready to merge: merge the remote default branch in, tick finished boxes in `todo.md`, and in one closing commit delete the work file and add a log entry. Run `check.py`, push, and open or update the pull request saying what it changes and what is left.

**GATE 1.** Open one pull request with `context/` and the root pointer files. In the pull request and in your reply to [[REVIEWER]], list every open question with its proposed default and ask them to answer or accept the defaults. If there is a legacy audit, list its rows with their proposed fates and ask for a decision on each; rows they leave open carry into Gate 2. While you wait, you may start Phase 3 on the proposed defaults, on a branch cut from this one. When answers come, record them in `decisions/`, move each question to Answered, and fold any changed requirement into the definition of done first.

## Phase 3: Design, with [[REVIEWER]]

`SPECS.md` records decisions. This phase is where they are made: [[REVIEWER]] sees every real choice as options, with evidence, before anything is fixed.

- **`context/design/README.md`**: an index table with one row per system or feature area of the product (take the list from the definition of done, the technical constraints and `legacy.md`). Each row has the question to settle, the note that covers it, your recommendation, what the first milestone needs from it, and [[REVIEWER]]'s decision (empty until they give it). Where the brief or an earlier decision already fixes the answer, say so in the row, cite it, and write no note.
- **One design note for each row with a real choice**, `context/design/<system>.md`: what the system must do (definition-of-done IDs, and the legacy rows it replaces); the constraints on it; two or three options, each with how it works, what it costs, its risks, and what it rules out for other systems; the evidence; your recommendation and why; and a Decision section left empty. Where a choice in one note limits the choices in another, say so in both.
- **Evidence, not memory.** Check versions, maintenance, licences and known limits against current sources, and cite each with a link and the date you checked. Where a choice turns on a number (speed, memory, determinism, latency), measure it with a spike.
- **Spikes.** A spike is a throwaway experiment that answers one design question. It lives in `spikes/<slug>/` with a README giving the question, the method, the machine, the result and the date. Rule 3 does not apply inside `spikes/`. Nothing outside `spikes/` may depend on it, and nothing is copied from a spike into the build: what a spike proves reaches the product only through `SPECS.md`, and is built test-first like everything else. Quote each result in the design note that uses it.
- **Wireframes.** If the product has screens, add a rough wireframe of each core screen in `context/design/wireframes/`: boxes and labels only (SVG or a text sketch), showing what is on the screen, its states, and where each control leads. They are for discussing layout and flow, not appearance.
- **First milestone.** Say in the index what the first milestone needs from each system and what waits for later. If `legacy.md` holds something that should join the first milestone and is not named there, propose it.

**GATE 2.** Open one pull request with `context/design/` and any `spikes/`. In the pull request and in your reply to [[REVIEWER]], summarize each system: the options in a line each, your recommendation, and the trade-off they are choosing between. List every row of `legacy.md` that is still undecided. Then discuss it with them: expect questions and changes of direction, revise the notes, and write up any option they raise. This gate needs [[REVIEWER]]'s own choice on every row of the design index and of `legacy.md`. Your recommendations and proposed defaults do not pass it, and silence is not approval. Record each choice in `decisions/` in their words and in the note's Decision section, turn every legacy row decided as keep or change into a definition-of-done item, and do not start `SPECS.md` until this pull request is merged.

## Phase 4: Write SPECS.md

Write `SPECS.md` at the repository root, from the decisions made so far and nothing else. If writing it turns up a choice nobody has made, go back to a design note and ask. Its quality bar: a coding agent given only this file could build the whole deliverable without asking a single question. Follow this outline, and map every definition-of-done item to a section of it:

[[SPEC OUTLINE]]

Whatever the outline, `SPECS.md` must contain: every decision and accepted default, numbered (A1, A2 ...) with its source (a question, a legacy row or a design note); numbered, verifiable acceptance criteria, at least one per interactive behavior and one per evaluation point in the brief; a mark on every spec and criterion saying whether it belongs to the first milestone; and an out-of-scope list that includes every legacy row decided as drop.

Then:

- Cross-check the data against `domain.md` and every derived number by hand.
- **Cold-read test:** give `SPECS.md` alone to a fresh agent and ask it to list every question it would need answered to build from it. Fix the spec until the list is empty. Record the result in your log entry.
- Commit `SPECS.md` **alone**: that commit touches no other file. Put it in its own pull request holding only that commit, so it stays alone however the pull request is merged (tell [[REVIEWER]] not to squash it together with anything else). Ticking boxes and the log entry go in a separate, later pull request.

**GATE 3.** Stop and ask [[REVIEWER]] to merge the `SPECS.md` pull request. Create, change or delete no file matching [[IMPLEMENTATION FILES]] until it is on the default branch and `check.py` passes on a fresh fetch.

## Phase 5: Build, bound to the spec

- Build the first milestone and stop. Everything marked for later stays under "Later" in `todo.md` until [[REVIEWER]] starts the next milestone.
- Cut every build branch from the default branch after the `SPECS.md` merge.
- Build in the order the deliverable checklist gives: shared foundation first, then feature areas, then cross-cutting passes (responsive, accessibility), then the final review.
- **The spec leads.** If the build needs something the spec does not say, or must differ from it, change `SPECS.md` first in a commit of its own, then build. Never let the build and the spec drift.
- Write tests from the spec and the acceptance criteria before the code, and watch them fail for the expected reason before making them pass. Expected values come from the spec or a hand calculation, never from running the code. Never weaken, skip or delete an existing test to get green; if a test looks wrong, stop and tell [[REVIEWER]].
- Give each feature area its own marked region in the code so parallel branches do not conflict, and record those conventions, plus any idea ruled out for good, in `setup.md`.
- Where the build replaces old code, cover each legacy row decided as keep or change with a test written from the spec before the old code is removed.
- Each pull request says which spec sections and definition-of-done IDs it covers and how you verified them.
- A design tool or mockup is guidance only. Record where it diverges from the definition of done, adopt what fits through a spec change, and reject the rest in writing.

## Phase 6: Final review and handoff

- Run the final review checklist against every definition-of-done item in the first milestone, in every target environment named in the technical constraints.
- Fix what fails and re-run only the failing checks.
- Tick the remaining boxes, close your work file with a log entry, and tell [[REVIEWER]] the work is ready for review, with the pull request links.

## How to report to [[REVIEWER]]

Lead with the outcome or the question. Name each open question with its proposed default. Back every "done" with the command you ran and its result, and say what you did not run.
