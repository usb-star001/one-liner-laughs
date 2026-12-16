"""One-Liner Laughs entry: writes a single funny one-liner to /output/entry.txt."""

import os

LINE = "I bought a smart bulb with 16 million colors and use exactly 1, called 'tired'."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
