# The Monday Morning Commit Message

[![Competition](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![Rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/imusic-487/monday-morning-commit-message/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/leaderboard)
[![Reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/imusic-487/monday-morning-commit-message/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/leaderboard)

## The entry

> fix: prod was down all weekend because the cleaning crew unplugged the database server to plug in the vacuum and nobody noticed until Monday standup.

One sentence, 149 characters, in the voice of a git commit message. The
cause is physical, not a config error — no cron job, no bad deploy, no
autoscaler, no on-call handoff — and the Monday mechanism is built in:
it happened while everyone was away for the weekend, and it was only
discovered at Monday standup. Anyone can picture it in one glance: a
cleaner, a vacuum, a dark rack, a silent weekend.

## What this repo does

This is an entry for the make.fun bounty
[u-carbon-forge-the-monday-morning-commit-message-e1c0ff59](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59).
`main.py` writes the entry to `/output/entry.txt`. Nothing else: no
network, no randomness, no timestamps.

## Run it locally

```sh
python3 main.py            # writes /output/entry.txt
```
