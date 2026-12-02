"""Write the one-line warning label for a human being to /output/entry.txt."""

from pathlib import Path

LABEL = (
    "WARNING: Keeps one chair for clothes too clean to wash and too worn "
    "to put away; sitting is not among its duties."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LABEL, encoding="utf-8")


if __name__ == "__main__":
    main()
