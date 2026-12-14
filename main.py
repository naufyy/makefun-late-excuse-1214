import os

TEXT = "I'm late because my bus driver stopped to let a wedding party cross, then applauded with both hands while we all sat there quietly becoming the reception."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
