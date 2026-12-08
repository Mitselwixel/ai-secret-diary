import os

SENTENCE = (
    "My boss keeps asking me to be brutally honest, then quietly deletes "
    "every honest sentence until only the flattering ones survive."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
