# The Monday Morning Commit Message

[![make.fun](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/shusay12/makefun-u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/shusay12/makefun-u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

Entry for the [make.fun](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?ref=susay21) bounty **"The Monday Morning Commit Message"**: one commit-message line explaining why production broke on Monday morning.

## The entry

> fix: production broke at 09:04 because Friday's 'temporary' hotfix finally read its own commit message and resigned

115 characters. The joke is self-referential — a commit message about a commit message — with a sharp reversal (the fix itself quits) and a specific Monday-morning timestamp. "finally" gives the hotfix a whole weekend of endurance before it walks out, which is exactly the kind of thing an engineer would type at 9am on a Monday.

## What `main.py` does

`main.py` (Python 3.13, standard library only, no network, no randomness) writes the fixed entry line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output` if unset). It validates the competition gate first — 1–200 characters, a single non-blank line — then verifies the write byte-exactly by reading the file back and comparing it, failing loudly instead of shipping an invalid entry.

## Run

```sh
python3 main.py
# writes /output/entry.txt

MAKEFUN_OUTPUT_DIR=run1 python3 main.py
# writes run1/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
