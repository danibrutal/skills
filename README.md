# skills

Agent skills for software engineers. Small things that help me day to day, and hopefully you too.

They work with Claude Code and any other agent that reads `SKILL.md`.

## grasp

Your agent wrote the code. Do you actually get what it did?

`/grasp` turns the diff you just made into a 3-5 minute drill. You guess what the change does first, then walk through it, then take a short quiz with the code hidden.

<img src="grasp/docs/screenshots/01-guess.png" alt="grasp: write your guess before you see any explanation" width="800">

| | |
|---|---|
| <img src="grasp/docs/screenshots/05-quiz.png" alt="grasp quiz: scenario question with the code hidden" width="400"> | <img src="grasp/docs/screenshots/06-recap.png" alt="grasp recap: your guess vs what changed, plus weak spots" width="400"> |

**[More about grasp →](grasp/)**

## Install

Copy a skill folder into your agent's skills folder:

```bash
git clone https://github.com/danibrutal/skills
cp -r skills/grasp ~/.claude/skills/
```

## License

[MIT](LICENSE)
