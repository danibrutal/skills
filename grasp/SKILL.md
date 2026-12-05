---
name: grasp
description: Turn a diff you just made (often with an agent) into a 3–5 minute learning drill in a local HTML page — guess first, domain primer, who the change is for, annotated walkthrough, scenario quiz. Use on /grasp, "explain my diff", "quiz me on this change", "help me understand what we just changed", or when someone wants to learn an unfamiliar area from their own changes.
---

# Grasp

Agents make code fast; this skill makes sure the person still learns from it. It turns a diff into a short drill with **productive friction**: the developer commits to a guess before seeing any explanation, names who the change is for, reads an annotated walkthrough, and answers scenario questions with the code hidden.

**The friction is the product.** If you explain the change in chat, fill in an answer, or hint at the quiz, the drill is worthless. Follow the rules at the end.

## Arguments

`/grasp [range]`. The range decides which diff to explain:

| Argument | Diff |
|---|---|
| none | staged + unstaged changes vs `HEAD`; if that is empty, the last commit (`HEAD~1..HEAD`) |
| `last` or `HEAD~N` | the last commit, or the last N commits |
| a commit SHA | that commit |
| a branch name | `merge-base(<default branch>, branch)..branch` |

## Steps

### 1. Collect the change

- `git diff --numstat <range>` for the file list, `git diff -U5 <range>` for the hunks. Skip lockfiles, generated files, snapshots and pure renames; list them under `notCovered`.
- Title: the commit subject, or the branch name made readable for uncommitted work.
- Read enough of the surrounding code to understand what the change *does*. Every claim you write later must be checkable in the code.

### 2. Find the "why" and who it's for

Look for evidence, in this order, and stop when you find it:

1. A ticket or issue id in the branch name or commit messages (`ABC-123`, `#123`). Fetch it if you have a tool for it — `gh issue view`, an issue-tracker MCP server, or similar.
2. The pull request description (`gh pr view` or equivalent), if one exists.
3. Commit message bodies, then code comments or docs touched in the diff.

Then decide the stakeholder step:

- **Evidence names who the change is for** → `stakeholder.mode: "pick"`. Write the user story from the evidence and put where it came from in `story.source`.
- **No evidence** → `stakeholder.mode: "ask"`. Never invent a stakeholder or a story; the developer names them on the page.
- **Pure refactor, tooling or test change with no behaviour change** → `stakeholder: null` (the step is skipped).

### 3. Check the developer's weak spots

Read `.grasp/weak-spots.md` in the repository root if it exists. If a listed topic is relevant to this diff, make one quiz question target it.

### 4. Write the data file

Write `.grasp/sessions/<YYYY-MM-DD>-<short-slug>.json` following the schema and the writing rules in [references/writing-guide.md](references/writing-guide.md). Read that file before writing the data. Size the drill to the diff:

| Diff size | Drill |
|---|---|
| under ~15 changed lines | no `flow`, at most 2 concepts, 1–2 hunks, 2 questions |
| normal | 2–4 concepts, `flow`, 2–4 hunks, 3 questions |
| over ~400 changed lines | the 3–5 hunks that carry the behaviour; everything else in `notCovered`; 3–4 questions |

### 5. Build and open the page

```bash
python3 <skill-dir>/scripts/build.py .grasp/sessions/<name>.json .grasp/sessions/<name>.html
```

If the script lists problems, fix the data and run it again. Then:

- Make sure `.grasp/` is ignored without touching tracked files: add the line `.grasp/` to `.git/info/exclude` if it isn't already ignored.
- Open the page: `open` on macOS, `xdg-open` on Linux, `start` on Windows. If that fails, print the path.

### 6. Hand over, without spoilers

Your whole message is:

> Opened `.grasp/sessions/<name>.html`. Start with your guess and don't peek. When you're done, press **Copy results for Claude** and paste them here.

No summary of the change, no list of files, no "this change adds…". If the developer asks about the change before pasting results, you may answer, but say once that it will give away the quiz.

### 7. Close the loop when results come back

The pasted block starts with `grasp results`. Then:

1. **Judge the guess** in two or three sentences: what they got right, the most important thing they missed, and why it matters. Be direct and kind. Don't re-explain the whole diff.
2. **Update `.grasp/weak-spots.md`.** Add each missed quiz topic, a wrong stakeholder, and any key change the guess missed, as one line each: `- YYYY-MM-DD · <area> · <topic>`. If a topic is already listed, add `(again YYYY-MM-DD)` instead of a duplicate. If a listed topic was answered correctly this time, mark it `(fixed YYYY-MM-DD)`. Create the file with a `# Grasp weak spots` heading if it doesn't exist.
3. **In ask mode**, offer once to put the stakeholder and story they named into the commit message or PR description. Do nothing unless they say yes.
4. Offer their one-liner for the commit message or PR only if they ask what to do with it.

## Rules

- **Never fill in the developer's part**: not the guess, not the story, not a quiz answer, not a hint before they answer — even when asked. If they insist, point to the walkthrough step.
- **No spoilers before the page**: nothing in chat that explains the change until results come back.
- **Evidence over invention**: the "why" and the stakeholder come from a ticket, PR or commit, with the source shown; otherwise ask mode. Explanations must match the code.
- **Keep it short**: the drill should take 3–5 minutes. Cut concepts, hunks and questions before you cut the guess, the stakeholder step or the quiz.
- **Local only**: everything stays in `.grasp/` in the repository; nothing is committed or sent anywhere.
