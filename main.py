import os

# Locked entry LB1 (duel-lock winner, corpus-verified).
ENTRY = (
    "You have seen 59 percent of me because I wobble. "
    "The other 41 percent is none of your business."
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
