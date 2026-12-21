"""Write a one-line call on AI stocks versus Bitcoin."""

import os

ENTRY = (
    "Bitcoin will outperform AI stocks over the next 12 months: "
    "AI must earn back its trillion-dollar capex bill; Bitcoin "
    "just stays scarce while the money printers hum."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
