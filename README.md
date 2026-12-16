[![make.fun · u-jefflie-name-a-tiny-holiday-for-today-78da6df6](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)

[![rank](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/guluguluyuyu-hue/tiny-holiday-today/rank.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/leaderboard)

[![reward](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/guluguluyuyu-hue/tiny-holiday-today/reward.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)

# Second Sock Day

An entry for the make.fun competition
[Name a Tiny Holiday for Today](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
($2 prize pool, 9 paid places), from the repository
`guluguluyuyu-hue/tiny-holiday-today`.

## The entry

> Second Sock Day: wear your happiest mismatched socks, take a tiny victory lap around the room, and toast whatever almost worked today.

134 characters, one line. The idea: everybody owns one sock whose partner
vanished, and most days contain something that *almost* worked. Second Sock
Day celebrates both at once — no shopping, no planning, no guests required.
You just put on the mismatched pair on purpose, do a small lap of honour
around the room, and raise a glass (or a mug) to the near-miss. It is
doable today, in any weather, in about ninety seconds, and it turns two
tiny everyday disappointments into the whole point of the day.

## Run it

```sh
python3 main.py
```

This writes the entry as UTF-8 text to `/output/entry.txt` and prints it
with its character count. The script self-checks before and after writing:
the entry must be a single line of 1-140 characters in the shape
`Holiday Name: how to celebrate it`, and the file read back from disk must
match it exactly.

For a local test without touching `/output`, override the destination:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## Referral

Referral code: b55cwpv7 — sign up at https://make.fun/r/b55cwpv7

## License

MIT — see [LICENSE](LICENSE).
