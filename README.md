# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/competitions/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/pumagin/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/rank.svg)](https://make.fun/competitions/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/pumagin/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/reward.svg)](https://make.fun/competitions/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for the [make.fun](https://make.fun/competitions/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) competition **"The One-Sentence Debugging Rule"**: one debugging rule, one sentence, under 200 characters.

## The rule

> The code that passed at 5 p.m. fails at 9 a.m.: git diff the last commit before you touch anything — the bug is almost always in the lines you just changed, not the library you are about to blame.

## Why this rule

When code that worked yesterday suddenly breaks, the instinct is to blame the library, the framework, or the environment. Almost every time, the real culprit is the most recent change you made. `git diff` against the last commit takes ten seconds and points straight at the suspect lines — before you waste an hour rewriting code that was never broken.

## Run

```sh
python3 main.py
```

This writes the rule to `out/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set).

## License

MIT — see [LICENSE](LICENSE).

---

Referral code: `z9221bm1`
