# How to Make Madam Moiselle Perfume

[![make.fun · u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/arymel46-cmyk/perfume-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/arymel46-cmyk/perfume-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

An entry for the make.fun bounty
[How to Make Madam Moiselle Perfume](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374).

## What this is

A small Python program that writes one short DIY recipe for making Madam
Moiselle perfume at home — an original "inspired by" recreation of its scent
from the public notes. The recipe names all 14 notes in pyramid order, gives
drop-count proportions, the dilution, maceration steps and safety notes, in
279 characters.

## The recipe

Top: orange, mandarin, bergamot (bergapten-free), orange blossom. Heart:
Turkish rose, jasmine, ylang ylang, mimosa. Base: patchouli, white musk,
vanilla, vetiver, tonka, opoponax. 32 drops of oils in 8 ml ethanol — about
17% concentrate, eau de parfum strength. Macerate 4 weeks in the dark, shake
weekly, filter. Patch-test first, and keep perfumed skin out of the sun.

## Why these proportions

The 32 drops split 11 top / 10 heart / 11 base, close to the classic
30/50/20 beginner split but with a heavier patchouli-led base, because the
whole composition is built around patchouli. Bergamot is specified
bergapten-free (FCF): cold-pressed bergamot is phototoxic, and IFRA limits it
to 0.4% in leave-on products, so the FCF grade is the safe choice for a
skin-worn perfume. Four weeks of maceration sits in the middle of the 2–6
week consensus across the DIY perfumery guides.

## How it works

`main.py` holds the recipe as one text and writes it to `entry.txt` inside
the output directory. The program checks the kit's gate itself before writing:
1–280 characters, UTF-8, a single line, and all 14 public notes present.

## Run it

```sh
python3 main.py
```

That writes the recipe to `/output/entry.txt`. To write somewhere else instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Files

- `main.py` — the program; Python 3.13, standard library only
- `LICENSE` — MIT

## License

MIT. See `LICENSE`.
