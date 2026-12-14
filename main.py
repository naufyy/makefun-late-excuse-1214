import os

ENTRY = (
    "A wedding procession blocked the crossing for photos, then the bouquet "
    "landed on my windshield and everyone made me catch it again."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
