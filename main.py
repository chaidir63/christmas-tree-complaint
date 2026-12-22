"""Write the Christmas tree complaint entry to the configured output file."""

from pathlib import Path

MESSAGE = "I’ve held the star crooked since Sunday without complaint; this morning it’s clearly filing for a recount."


def write_message() -> Path:
    assert 1 <= len(MESSAGE) <= 200, "The entry must be between 1 and 200 characters."

    destinations = (Path("/output/entry.txt"), Path("output/entry.txt"))
    for destination in destinations:
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(MESSAGE, encoding="utf-8")
            return destination
        except OSError:
            continue

    raise OSError("Could not write the entry file")


if __name__ == "__main__":
    write_message()
