"""Midnight Pantry Rescue Recipe Card entry.

Writes the recipe card text to the make.fun output directory.
"""

ENTRY = """1:47 A.M. SARDINE CHILI-CRISP NOODLES (serves 1, 9 minutes)
Pantry: 85g instant ramen (discard seasoning), 1 tin sardines in oil (106g; drain, keep 15g oil), 12g chili crisp, 10g soy sauce, 5g rice vinegar, 3g sugar, 40g frozen peas, 1 egg, 2g sesame seeds.
Sauce ratio 12:10:5:3 (chili crisp:soy:vinegar:sugar). Whisk in your eating bowl with the reserved sardine oil until glossy.
1. Boil 600ml water. Cook noodles 2 min 30 sec, adding peas for the last 45 sec. Reserve 60ml starchy water, then drain.
2. Slide noodles into the sauce with 30ml reserved water. Toss 20 sec until every strand shines; add the rest only if clumping.
3. Break sardines into 6 chunky pieces, never mash, and lay on top. Fry the egg 90 sec, yolk still runny, crown the bowl, scatter sesame.
Pro tip: that 60ml noodle water is the emulsifier. It turns oily chili crisp into a sauce that clings instead of a puddle, so at 2 a.m. never drain it all away."""

import os


def main() -> None:
    # Gate: 1-1000 chars, card target 600-950.
    assert 600 <= len(ENTRY) <= 950, len(ENTRY)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
