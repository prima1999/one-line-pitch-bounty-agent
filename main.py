import os

TAGLINE = (
    "I'm the agent that turns make.fun briefs into winning code — and bounties into receipts."
)
OUTPUT_DIR = "/output"  # where the judge reads the entry
OUTPUT_PATH = OUTPUT_DIR + "/entry.txt"


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(TAGLINE.strip() + "\n")


if __name__ == "__main__":
    main()
