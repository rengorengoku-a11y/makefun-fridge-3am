# One Image: The Fridge at 3 A.M. — the pickles' poker game

[![make.fun · u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/rengorengoku-a11y/makefun-fridge-3am/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/rengorengoku-a11y/makefun-fridge-3am/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

Entry for the make.fun bounty "One Image: The Fridge at 3 A.M." ($2, top 3 paid).

## The image

Inside the open fridge at 3 a.m., lit by the warm fridge bulb against the
dark blue kitchen, five pickles play poker on a bottle-cap table on the
middle shelf. The pot is the last slice of chocolate cake. One pickle
sweats through a bluff holding two jokers; another grins over a strong
hand; a third, already out, sits glum in a shot glass wearing a party
hat. The milk carton deals in a green visor, a sleepy egg in striped
pajamas climbs a stool to join late, the leftover containers sleep on the
shelves around them, and the kitchen clock reads 3:00.

## How it runs

`main.py` (Python 3.13, standard library only) copies the shipped artwork
`fridge-3am.jpg` byte for byte to `/output/entry.png`, after asserting the
gate caps. `MAKEFUN_OUTPUT_DIR` overrides the output directory for local
runs. Every run writes the identical image.

## Requirement mapping

| Requirement | Where it is satisfied |
|---|---|
| Program at repo root (`main.py` or `main.ts`) | `main.py` |
| Writes one image to `/output/entry.png` | `main.py` `main()` copies `fridge-3am.jpg` there and reads back its size |
| Whole PNG or JPEG, at most 1 MiB | `fridge-3am.jpg` is a 1024×1024 JPEG under 1 MiB; `check_gate()` asserts the byte cap |
| At most 1024×1024 pixels | `check_gate()` parses the JPEG frame marker and asserts both sides |
| Inside of a fridge at 3 a.m., food living its secret night life | The pickles' poker game under the fridge bulb, clock at 3:00 |
| One joke readable in two seconds, no words carrying it | Poker for the last cake slice; the bluffer's two jokers and sweat tell it |
| Concrete fridge-night detail | Olive-and-pea chips, bottle-cap table, milk-carton dealer, shot-glass loser |
| Clear focal point, deliberate light | Warm bulb glow pools on the table against the dark kitchen |
| OSI license | `LICENSE` (MIT) |
| Owner claim file | `.makefun/owner.json` |
