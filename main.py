"""Write one calm line for an outage status page at 3 A.M."""

from pathlib import Path

LINE = (
    "We're down, your data isn't, and the humans are awake so you "
    "don't have to be — next update in 15 minutes."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")

    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE, encoding="utf-8")
        except OSError:
            continue
        print(f"wrote {len(LINE)} characters to {target}")
        return
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
