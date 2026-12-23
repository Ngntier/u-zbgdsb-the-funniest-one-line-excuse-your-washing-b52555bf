"""A drum-side confession, delivered after the final spin."""

import os

# Three years of grit went in; one grey sock stayed behind as rent.
ENTRY = (
    "Three years you fed me sandy gym kit and never cleaned my filter, "
    "so I kept the grey sock as rent — enjoy hopping, we both limp now."
)


class Drum:
    """The part of the machine that remembers every load."""

    def __init__(self, output_dir):
        self.output_dir = output_dir

    def confess(self, line):
        os.makedirs(self.output_dir, exist_ok=True)
        destination = os.path.join(self.output_dir, "entry.txt")
        with open(destination, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


if __name__ == "__main__":
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    Drum(target).confess(ENTRY)
