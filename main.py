"""Your session has expired: the version that hurts (make.fun bounty)."""
import os

ENTRY = "Your session has expired: like your motivation, it timed out while you were staring at it doing nothing."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
