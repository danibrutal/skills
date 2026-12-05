# grasp

> "Agents make building software faster, but too fast to learn."
>
> From [Productive Friction: Keep Learning When Agents Write the Code](https://thelastsoftwareengineer.substack.com/p/productive-friction-keep-learning)

Coding agents strip away the friction that used to teach us how a system works. `/grasp` puts a bit of it back, on purpose.

Run it after a change (yours or your agent's) and it opens a local page with a 3-5 minute drill on that diff. First you write down what you think the change does. Nothing else unlocks until you do.

It's most useful on code you don't know well: billing, auth, analytics, infra, someone else's service.

<img src="docs/grasp-demo.gif" alt="grasp stepping through Guess, Picture, Who, Code, Quiz and Recap for a GA4 tracking change" width="800">

## How it goes

1. **Guess.** What does it do, and what could it break? The page stays locked until you answer.
2. **Picture.** The domain ideas you need, plus a before/after flow with the new and risky steps marked.
3. **Who.** Pick who the change is for, finish their user story, and compare it with the ticket.
4. **Code.** Only the hunks that matter, in the order data flows, each with what / why / what breaks without it.
5. **Quiz.** Scenario questions with the code hidden. You can peek, but peeks get counted.
6. **Recap.** Your guess next to what actually changed, plus your weak spots and a one-liner. Paste the results back to the agent and it keeps a weak-spots list that later quizzes come back to.

## Screenshots

From the example drill in `assets/example.json`, a GA4 tracking change.

<details>
<summary>All six steps, full size</summary>

**1. Guess**

<img src="docs/screenshots/01-guess.png" alt="Guess step: write what the change does before seeing any explanation" width="800">

**2. Picture**

<img src="docs/screenshots/02-picture.png" alt="Picture step: concept chips and a before/after flow with new and risky steps marked" width="800">

**3. Who**

<img src="docs/screenshots/03-who.png" alt="Who step: pick the stakeholder, finish their user story, compare with the ticket" width="800">

**4. Code**

<img src="docs/screenshots/04-code.png" alt="Code step: diff hunks with what, why and what breaks without it" width="800">

**5. Quiz**

<img src="docs/screenshots/05-quiz.png" alt="Quiz step: a scenario question answered, with explanation and link to the hunk" width="800">

**6. Recap**

<img src="docs/screenshots/06-recap.png" alt="Recap step: scores, guess compared with key changes, weak spots and a one-line summary" width="800">

</details>

## Install

```bash
cp -r grasp ~/.claude/skills/    # just you, every project
cp -r grasp .claude/skills/      # one repo, shared with the team
```

Other agents that read `SKILL.md` work the same way. You need git, Python 3 (no packages) and a browser.

## Use

```
/grasp            # uncommitted changes, or the last commit if clean
/grasp last       # the last commit
/grasp HEAD~3     # the last three commits
/grasp my-branch  # a branch vs the default branch
```

Everything stays local in `.grasp/`, which gets added to `.git/info/exclude` so it never ends up in a commit:

```
.grasp/
  sessions/2026-12-05-ga4-add-to-cart.json   # drill data
  sessions/2026-12-05-ga4-add-to-cart.html   # the page
  weak-spots.md                              # what you missed, brought back later
```

## What's inside

| File | What it does |
|---|---|
| `SKILL.md` | The agent's steps and the no-spoiler rules |
| `references/writing-guide.md` | Data schema and how to write questions that teach |
| `assets/template.html` | The drill page |
| `scripts/build.py` | Checks the JSON and renders the page |
| `assets/example.json` | A full example |

To try the page without an agent:

```bash
python3 scripts/build.py assets/example.json /tmp/grasp.html && open /tmp/grasp.html
```

## Why

Inspired by [Productive Friction: Keep Learning When Agents Write the Code](https://thelastsoftwareengineer.substack.com/p/productive-friction-keep-learning) by Michael Hilton, Jonathan B and Austin Henley (*The Last Software Engineer?*, Dec 3, 2026). Mostly its *Predict, Then Run* and *Explain the Solution* patterns, and the point that friction works best when it's built into the task.
