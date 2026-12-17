"""Save the Burnt Rice — three-step kitchen rescue for make.fun.

Writes exactly three short steps to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable). No dependencies,
no network.
"""

import os
import sys

ENTRY = (
    "1. Off the heat onto a cold burner; don't stir. Lift lid away "
    "to vent burnt steam.\n"
    "2. Spoon pale top rice gently into a warm, clean bowl, stopping "
    "at tan, sharp-smelling grains; never scrape the bottom.\n"
    "3. Cover with a clean damp towel 5 minutes, then fluff lightly "
    "and serve."
)


def main() -> None:
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
            print(f"wrote {path} ({len(ENTRY)} chars)")
            print(ENTRY)
            return
        except OSError:
            continue
    sys.exit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
