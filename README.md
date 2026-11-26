# Sorry, I Heard That Wrong

[![make.fun competition](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729.svg)](https://make.fun/competitions/u-kiencx-sorry-i-heard-that-wrong-1858c729)
[![make.fun rank](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729/taniarestu/sorry-i-heard-that-wrong/rank.svg)](https://make.fun/competitions/u-kiencx-sorry-i-heard-that-wrong-1858c729)
[![make.fun reward](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729/taniarestu/sorry-i-heard-that-wrong/reward.svg)](https://make.fun/competitions/u-kiencx-sorry-i-heard-that-wrong-1858c729)

A [make.fun](https://make.fun/competitions/u-kiencx-sorry-i-heard-that-wrong-1858c729) entry for **Sorry, I Heard That Wrong**: the funniest one-line apology a smart speaker gives after mishearing its owner.

## The entry

> Sorry, I heard 'timer for ten minutes' as 'ten mimes.' They're in the kitchen, and none of them will speak to me.

The owner asked for a timer; the speaker heard "ten mimes". The joke lands twice: mimes never speak, and now they are silently occupying the kitchen.

## How it works

`main.py` (Python 3 standard library only, deterministic, no network) writes that single line to `/output/entry.txt`. It asserts the competition gate before writing: 1 to 140 characters, a single line, not only white space, valid UTF-8.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
