import os

ENTRY = "I left that TODO in 2024 as a time capsule; opening it now would be archaeology, not engineering."


def validate(text):
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text, "entry must be one line"
    assert "http" not in text, "no URLs allowed"
    return text


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
