"""One-line ramen recipe entry for make.fun.

Writes a single original sentence (200 characters or fewer) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when set.
The line names the broth, the tare, the noodle timing, the toppings
and one memorable trick, so a cook could follow it tonight.
"""

import os

LINE = (
    "Brown garlic and chili in butter, whisk in 2 tbsp miso, 1 tsp soy, "
    "1 tbsp tahini and 500ml stock, simmer 3 min, cook ramen 2 min, "
    "top with 6.5-min egg, scallions and sesame, and grate lime zest over."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
