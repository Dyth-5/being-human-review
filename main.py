import os

TEXT = (
    "Great graphics, no save button, back pain unlocks at level 30, "
    "and the tutorial never explains taxes. ★★☆☆☆"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
