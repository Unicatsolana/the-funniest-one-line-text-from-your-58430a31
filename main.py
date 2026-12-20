import os

LINE = "You told me 6:00 was non-negotiable, then held five negotiations and lost to a blanket."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
