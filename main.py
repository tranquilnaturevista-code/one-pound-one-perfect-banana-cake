#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake - entry program.

Writes one complete classic banana cake recipe to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing).

The recipe is built on one pound (453 g) of each of flour, butter,
sugar, eggs and very ripe bananas, with mixing and baking steps that
give times and temperatures, two variation ideas and three fail-proof
tips (moist crumb, even rise, banana flavour that comes through).

The program validates the text against the competition gate first:
UTF-8 text, 1-1000 characters, not only whitespace.
"""

import os
import sys

RECIPE = (
    "One Pound, One Perfect Banana Cake\n"
    "\n"
    "1 lb (453 g) plain flour, 1 lb (453 g) softened butter, 1 lb "
    "(453 g) caster sugar, 1 lb (453 g) eggs (about 8), 1 lb (453 g) "
    "very ripe bananas, mashed. Plus 2 tsp baking powder, 1 tsp "
    "vanilla, a pinch of salt.\n"
    "\n"
    "Heat the oven to 175\xb0C (350\xb0F). Butter and line a 23 cm loaf "
    "tin. Beat butter and sugar 4 minutes until pale. "
    "Add eggs one at a time, then vanilla and banana. Fold in "
    "flour, baking powder and salt until just combined. Spoon in; "
    "smooth the top.\n"
    "\n"
    "Bake 60\u201370 minutes until golden and a skewer comes out "
    "clean. Cool in the tin 15 minutes, then on a rack. Moist, "
    "buttery crumb; warm banana-caramel aroma; every slice "
    "tastes deeply of banana.\n"
    "\n"
    "Variations: fold in 100 g chocolate chips; or swap the sugar "
    "for brown sugar and 1 tsp cinnamon.\n"
    "\n"
    "Tips: use black-spotted, soft bananas \u2014 under-ripe "
    "fruit kills the flavour. Stop mixing when the flour "
    "disappears, or the crumb turns dry and tough. Keep the oven "
    "shut for 30 minutes, or it sinks in the middle."
)


def main():
    text = RECIPE
    # Gates first, cheapest failure first: blank, then length (the
    # 1-1000 character gate), then control characters — so the first
    # message names the root problem.
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 1000:
        print(
            "gate failure: entry is %d characters, gate needs 1-1000"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if any(
        (ord(ch) < 32 and ch not in ("\t", "\n")) or ord(ch) == 127 for ch in text
    ):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
