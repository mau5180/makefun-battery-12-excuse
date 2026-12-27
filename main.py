"""Battery at 12 Percent: The Funniest One-Line Excuse - entry.

Prints the entry (132 characters).
"""

ENTRY = 'I said 12 percent, not 12 percent of your plans - you opened the camera, the maps, and a group chat, so I chose an early retirement.'


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
