#!/usr/bin/env python3
"""Write one short DIY recipe recreating the Dior Sauvage scent at home.

The program is deterministic: it always writes the same recipe,
makes no network calls, and reads no clock or random input.
The recipe is an original inspired-by formula built from the
publicly known notes, not the commercial formula.
"""

import os

RECIPE = (
    "Sauvage at Home: DIY inspired-by recipe (makes 40 mL, 15% EDT)\n"
    "Concentrate (10.0 mL total): Calabrian bergamot oil 3.0 mL; lavender oil 2.0 mL; "
    "Sichuan pepper oil 0.5 mL; star anise oil 0.5 mL; ambroxan 10% solution 2.0 mL; "
    "vanilla 10% solution 2.0 mL.\n"
    "Mix in order: ambroxan and vanilla solutions first, then lavender, star anise "
    "and Sichuan pepper, then bergamot last; stir gently.\n"
    "Macerate the concentrate 14 days in a sealed amber glass bottle, in the dark "
    "at room temperature, shaking once a day.\n"
    "Dilute: 6.0 mL concentrate + 34.0 mL perfumer's alcohol (95% ethanol) = 40 mL "
    "at 15%; macerate 7 more days, then chill 24 hours and filter.\n"
    "Safety: patch-test the diluted scent on your inner forearm and wait 48 hours; "
    "keep alcohol away from flame, work ventilated, avoid eyes and broken skin, "
    "keep out of reach of children and pets, store in dark glass away from heat "
    "and light; bergamot can raise sun sensitivity, so avoid sun on scented skin; "
    "label the bottle with the date."
)


def main() -> int:
    text = RECIPE + "\n"
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be 1-1000 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(RECIPE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
