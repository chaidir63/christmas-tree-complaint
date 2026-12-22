import os

LINE = (
    "I’ve held the star crooked since Sunday without complaint; "
    "this morning it’s clearly filing for a recount."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
