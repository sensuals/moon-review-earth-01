import os

# Scaffold v0 placeholder line (not the locked final entry).
ENTRY = (
    "I have watched you for four billion years, Earth; "
    "the tides still answer me twice a day."
)


def main() -> None:
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
