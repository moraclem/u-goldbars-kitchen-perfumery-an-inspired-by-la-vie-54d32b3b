# Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe

[![make.fun bounty](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/moraclem/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/leaderboard)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/moraclem/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

Bounty: https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b

## Why it works

`main.py` (pure Python standard library) writes one short DIY perfume
recipe to `/output/entry.txt`. The blend is an original kitchen recipe
built only from La Vie Est Belle's public notes — blackcurrant and pear
on top, iris, jasmine and orange blossom in the heart, praline, vanilla,
patchouli and tonka bean in the base — not the proprietary formula.
Every ingredient is in grams a beginner can weigh on a kitchen scale:
4.0 g of fragrance oils (20% of the batch, sweet base heaviest,
patchouli lightest) plus 16.0 g of perfumer's alcohol, totalling
exactly 20.0 g. The method gives the weigh order, vessel, swirl,
14-day dark-and-cool maceration with daily shaking the first week, and
filtering into a spray bottle, and the text ends with a single
patch-test safety note. The proportions mirror how the scent wears:
the fruity top is a light 0.6 g accent, the floral heart sits in the
middle at 1.2 g, and the sweet gourmand base carries the blend at
2.2 g, with patchouli kept to 0.2 g so its earthiness grounds the
sweetness without taking over. Every amount is a 0.1 g step, the
smallest increment most kitchen scales display reliably, and weighing
base-first means the heaviest, least volatile oils go in before the
bright top notes that evaporate fastest. Before writing, the program
checks its own output: 1–800 characters, all nine notes present, patch
test last, and the grams summing to 20.0.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Output recipe (772 characters)

```text
La Vie Est Belle-inspired kitchen perfume: an original blend from its public notes, not the proprietary formula.
Top: blackcurrant oil 0.3 g, pear oil 0.3 g.
Heart: iris oil 0.4 g, jasmine oil 0.4 g, orange blossom oil 0.4 g.
Base: praline accord 0.8 g, vanilla oil 0.7 g, tonka bean oil 0.5 g, patchouli oil 0.2 g.
Carrier: perfumer's alcohol 16.0 g (total 20.0 g = 4.0 g oils + 16.0 g alcohol).
Method: put a clean glass bottle on a kitchen scale, zero it, add base oils, then heart, then top, checking each weight. Add the alcohol, cap, and swirl one minute. Rest dark and cool for 14 days, shaking gently daily the first week, then filter through a coffee filter into a spray bottle.
Patch test: dab some on your inner wrist, wait 24 hours, stop if irritation appears.
```
