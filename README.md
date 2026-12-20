[![make.fun bounty](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![rank](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/WaterRainCat/out-of-office-one-liner/rank.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![reward](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/WaterRainCat/out-of-office-one-liner/reward.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)

# Out-of-Office One-Liner

> Out of office until Monday. This auto-reply read your email, marked it as handled, forwarded it to nobody, and executive-decided to do absolutely nothing.

The joke: the auto-reply itself becomes the smug coworker performing fake productivity. Every beat is a real office move that accomplishes nothing — it read the email, marked it *as handled*, forwarded it *to nobody* — and then, with full corporate ceremony compressed into one verb ("executive-decided"), chose to do "absolutely nothing." The escalating status-report rhythm builds through concrete actions and still lands on the strongest word last.

## How it runs

`main.py` writes the single line above to `/output/entry.txt` (UTF-8, no trailing newline, well under the 200-character limit), exactly as the competition rules require. No input files, no network, no dependencies — just Python 3 standard library.

```bash
python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
