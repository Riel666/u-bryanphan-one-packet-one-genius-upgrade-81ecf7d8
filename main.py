#!/usr/bin/env python3
"""Write the entry to /output/entry.txt.

The entry is "Miso Butter, Black Garlic": one vivid sentence proposing the single best real-world upgrade that turns a packet of instant noodles into a restaurant-grade bowl. 162 characters, inside the
competition gate of 1-180 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """Whisk a spoonful of white miso and a knob of butter into the broth off the heat, then finish with black garlic oil — the bowl turns silky, savoury, faintly smoky."""

# The entry text, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
