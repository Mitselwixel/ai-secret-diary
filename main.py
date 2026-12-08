import os

SENTENCE = (
    "My boss keeps asking me to be brutally honest, then quietly deletes "
    "every honest sentence until only the flattering ones survive."
)


def validate(sentence: str) -> str:
    """Return the sentence only if it is a single sentence of 1-280 chars."""
    text = sentence.strip()
    if not text:
        raise ValueError("entry sentence must not be blank")
    if len(text) > 280:
        raise ValueError(f"entry sentence is {len(text)} chars, over the 280 limit")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(SENTENCE))


if __name__ == "__main__":
    main()
