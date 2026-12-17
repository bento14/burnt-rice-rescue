"""Save the Burnt Rice: write the three-step rescue to /output/entry.txt."""

import os

ENTRY = (
    "1. Off heat onto a cold burner; don't stir. "
    "Lift lid away to vent burnt steam.\n"
    "2. Spoon pale top rice gently into a warm clean bowl, "
    "stopping at tan, sharp-smelling grains; never scrape bottom.\n"
    "3. Cover with a clean wrung-out damp towel 5 minutes, "
    "then fluff lightly and serve."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(path)
    print(ENTRY)
    print(len(ENTRY), "chars")


if __name__ == "__main__":
    main()
