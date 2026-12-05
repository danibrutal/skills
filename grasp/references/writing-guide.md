# Writing the drill data

The page renders a single JSON file. `scripts/build.py` checks the structure; this guide covers what makes the content teach. A complete example is in `assets/example.json`.

All text fields accept two bits of inline markup: `` `code` `` and `**bold**`. Everything else is shown as plain text.

## Schema

```jsonc
{
  "title": "feat(tracking): move add-to-cart to GA4 ecommerce",   // commit subject or readable branch name
  "range": "staged changes vs HEAD",                               // what was diffed, in words
  "files": [{"path": "src/a.ts", "add": 12, "del": 3}],            // from git diff --numstat, covered files only
  "concepts": [{"name": "Consent gate", "def": "One sentence.", "where": "src/consent.ts"}],  // 0–4; "where" optional
  "flow": {                                                        // or null
    "before": [{"t": "Button"}, {"t": "push(\"addToCart\")", "k": "removed"}],
    "after":  [{"t": "Button"}, {"t": "trackAddToCart()", "k": "new"}, {"t": "onConsent()", "k": "risky"}]
  },
  "stakeholder": {                                                 // or {"mode": "ask"}, or null to skip
    "mode": "pick",
    "options": [{"name": "Marketing analyst", "role": "Reads the funnel reports", "correct": true, "why": "One or two sentences."}],
    "story": {"as": "marketing analyst", "text": "As a marketing analyst, I can …, so I can …", "source": "issue #482"}
  },
  "hunks": [{
    "file": "src/a.ts", "line": 12, "risky": true,
    "lines": ["   context", "-removed", "+added"],                  // diff lines with their +/-/space prefix, max 20
    "what": "…", "why": "…", "breaks": "…"
  }],
  "quiz": [{
    "q": "Scenario question?", "options": ["…", "…", "…", "…"], "answer": 1,
    "why": "One or two sentences.", "hunk": 0, "topic": "Short name for the weak-spots list"
  }],
  "keyChanges": ["2–4 things a good guess would mention"],
  "notCovered": ["`package-lock.json`: dependency bump"]
}
```

## Concepts: the domain primer

Pick the 2–4 ideas from the domain (not from the language) that someone needs to follow *this* diff. One sentence each, plain words, no jargon you don't define. Link `where` to the file in the repository where the idea lives.

- Good: "**Idempotency key** — a value the client sends so the server can tell a retry from a new payment."
- Bad: "**useEffect** — a React hook." (language, not domain; the developer can look it up)

## Flow: before and after

3–8 nodes per side showing how data or control moves through the change. Mark `new` for added steps, `risky` for steps where a mistake hurts (also new), `removed` on the before side for what went away. Use names that appear in the code. Leave `flow` null when the change has no movement to show (a config value, a copy change).

## Stakeholder: who is this for?

**One** person or role the change was made for: who asked, or whose work it improves. Not everyone it touches.

Options (3–4):
- the correct one, from the evidence;
- one **close** wrong answer: someone genuinely affected, but not the reason for the change (a rule it must follow, a side effect). Its `why` explains the difference. This option is what makes the step teach;
- one or two plausible others, including someone not affected at all.

Never put "the next developer" or "the team" as an option. Every change touches them.

The story is one sentence, `As a <role>, I can <capability>, so <outcome>.` Bold the capability. `source` names where it came from (`issue #482`, `PR description`, `commit 3f2a1c`).

## Hunks: the walkthrough

- Order them the way data or control flows (entry point first), not by file name.
- Trim each to the lines that matter, up to 20, with 1–2 context lines.
- `what`: one sentence on what the hunk does.
- `why`: the reason, including any domain rule behind it. This is where the learning is.
- `breaks`: what would go wrong without it, preferably something silent. "Nothing errors, the report just stays empty" teaches more than "it would fail".
- Mark `risky` on at most two hunks: the ones a reviewer should read twice.

## Quiz: scenario questions

Each question makes the developer run the code in their head. Use a mix of these kinds:

| Kind | Pattern |
|---|---|
| Behaviour | "A user who … does … What happens?" |
| Failure mode | "You delete / a value is … What goes wrong?" |
| Where to change | "Someone wants … Where do you add it, once?" |
| Domain | "Why does … need …?" tied to a concept |

Rules:
- Never "what does line 42 do?" or anything answerable by matching words in the code.
- Exactly one option is right, and the code proves it. Wrong options are realistic mistakes someone new to the area would make, not jokes.
- Similar length and tone for every option, so the right one doesn't stand out.
- Put the correct answer at different positions across questions.
- `why`: one or two sentences, then `hunk` points to the hunk that proves it (or null).
- `topic`: a short name that will make sense months later in the weak-spots list.

## keyChanges

2–4 short statements that a good guess would have covered, most important first. The developer ticks which ones their guess mentioned, so make each one distinct and concrete.
