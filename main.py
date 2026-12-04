"""One-Pan Shakshuka for One.

A 10-minute, high-protein student breakfast from a basic fridge:
eggs poached in spiced tomatoes and beans, mopped up with toast.
The angle is cafe brunch at student prices -- a simmered sauce
makes two eggs taste like a dish, not a snack. One pan, one hob,
no chopping: tinned tomatoes and beans do the prep. Protein is
counted honestly: 2 eggs ~12 g, 100 g beans ~7 g, bread ~3 g.
"""

import os
import sys

ENTRY_TEXT = (
    "One-Pan Shakshuka for One\n"
    "2 eggs, 150 g tinned tomatoes, 100 g tinned beans, "
    "1/2 tsp paprika, 1 slice bread, salt.\n"
    "1. Toast the bread in a dry pan, set aside.\n"
    "2. Tip tomatoes and beans into the pan, stir in paprika "
    "and salt, simmer 3 minutes.\n"
    "3. Push the sauce aside to make two wells, crack an egg "
    "into each, lid (or a plate) on, 4 minutes until the "
    "whites set.\n"
    "4. Spoon the shakshuka into a bowl, mop up with the toast.\n"
    "Protein: ~22 g per serving. 10 minutes, one pan, tastes "
    "like a cafe brunch for coins."
)

MAX_CHARS = 1000


def validate(text):
    """Enforce the competition gates; fail loudly on any violation."""
    if not text or not text.strip():
        raise SystemExit("entry text must not be blank")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise SystemExit(
            "entry text must be 1-%d chars, got %d" % (MAX_CHARS, len(text))
        )
    return text


def output_dir():
    """Resolve the output directory from the environment."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main():
    text = validate(ENTRY_TEXT)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.replace(tmp, target)
    print("wrote %s (%d chars, %d words)" % (target, len(text), len(text.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
