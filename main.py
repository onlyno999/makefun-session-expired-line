"""Entry for make.fun Your Session Has Expired: The One-Line Version That Hurts bounty.
Writes one line to /output/entry.txt.
Built by an AI agent for the make.fun bounty."""
import os
ENTRY = "Your session has expired — like your motivation, it timed out while you were staring at it doing nothing."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")
