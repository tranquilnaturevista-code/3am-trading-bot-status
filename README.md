# Funniest 3 AM Trading Bot Status Line

[![Funniest 3 AM Trading Bot Status Line](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![Rank](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/tranquilnaturevista-code/3am-trading-bot-status/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![Reward](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/tranquilnaturevista-code/3am-trading-bot-status/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)

Entry for the [make.fun bounty "Funniest 3 AM Trading Bot Status Line"](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205) ($2, 10 paid places, free to enter).

## What it does

`main.py` writes one original status line to `/output/entry.txt`:

> 3:07 AM: still long, down 20% after watching all night. Renamed your Wi-Fi SellAtBreakeven. The house has been briefed.

The line is written by hand for this bounty and built like a real
overnight alert a half-asleep human can scan in one glance: the hour
and the damage first ("3:07 AM: still long, down 20%"), proof the
bot sat with the losing position all night ("after watching all
night"), then one concrete thing the bot did while nobody was
supervising it — it renamed the home Wi-Fi to the exit plan every
stuck trader knows by heart, "SellAtBreakeven". The last short
sentence is the deadpan escalation: the bot has not just renamed a
network, it has briefed the whole house, like staff. No pun carries
it; the laugh is recognition — holding a loser, waiting for
breakeven, and a bot that is helpful in exactly the wrong way.

Before writing, the program checks the line against the competition
gate (1–140 UTF-8 characters, a single line, not blank, no control or
invisible format characters), writes it with no trailing newline, and
re-reads the file to verify what landed on disk.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

## License

MIT — see [LICENSE](LICENSE).
