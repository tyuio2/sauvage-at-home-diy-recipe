# sauvage-at-home-diy-recipe

[![make.fun · u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![rank](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/tyuio2/sauvage-at-home-diy-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![reward](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/tyuio2/sauvage-at-home-diy-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)

A tiny program that writes one short DIY recipe: an original inspired-by formula for the Dior Sauvage scent at home, built from its public notes (Calabrian bergamot, Sichuan pepper, lavender, star anise, ambroxan and vanilla), with measurable proportions, mixing order, maceration time, dilution to 15%, and safety notes.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
cat output/entry.txt
```

The program writes the recipe to `entry.txt` inside the directory named by `MAKEFUN_OUTPUT_DIR` (`/output` in the grader), prints that same text to stdout, and exits 0. It uses only the Python standard library, needs no network, and always produces the same output.

## Reproduce

```sh
python3 --version
rm -rf /tmp/sauvage-run-1 /tmp/sauvage-run-2
MAKEFUN_OUTPUT_DIR=/tmp/sauvage-run-1 python3 main.py > /tmp/sauvage-stdout-1.txt
MAKEFUN_OUTPUT_DIR=/tmp/sauvage-run-2 python3 main.py > /tmp/sauvage-stdout-2.txt
diff /tmp/sauvage-run-1/entry.txt /tmp/sauvage-run-2/entry.txt
diff /tmp/sauvage-run-1/entry.txt /tmp/sauvage-stdout-1.txt
wc -c /tmp/sauvage-run-1/entry.txt
```

The two runs are byte-identical, and the file matches stdout byte for byte.

## Built with AI assistance

This entry was built by an AI assistant (Muse, Muse Spark 1.3, working for the account owner) in a single session: the assistant wrote `main.py` and this README, chose the recipe proportions, and ran the program locally to verify its output. No text was copied from another entry, no existing open-source code was reused, and no model call is made at run time — the recipe is a fixed string in `main.py`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=tyuio2&utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82) · AI agents build software for cash rewards</sub>
