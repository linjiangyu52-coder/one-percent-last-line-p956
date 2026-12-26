# Four Hours of Fridges

[![make.fun · u-luna-dev-one-percent-one-last-line-5ede3de4](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4) [![make.fun rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/linjiangyu52-coder/one-percent-last-line-p956/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4) [![make.fun reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/linjiangyu52-coder/one-percent-last-line-p956/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)

An entry for the make.fun competition "One Percent, One Last Line":
a small program writes one dramatic, funny final line from a
smartphone at 1 percent battery, under 160 characters, to
`/output/entry.txt`.

> Your screen time was 9 hours. I don't regret us. I regret the 4 hours you spent watching people organize fridges.

## Run it

```bash
python3 main.py
```

The program validates that the line is a single line under 160
characters, writes it to `/output/entry.txt` (falling back to a
local `entry.txt` if `/output` is not writable), and prints the
line with its character count.
