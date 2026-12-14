"""One-line excuse entry: writes the chosen line to the output file."""

import os

LINE = (
    "My 20-pound weighted blanket negotiated a second shift, "
    "and I was just the mattress."
)


def write_line(target):
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    # Primary gate path first; a local copy is best-effort only.
    written = False
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            write_line(target)
            written = True
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt anywhere")
    print(LINE)


if __name__ == "__main__":
    main()
