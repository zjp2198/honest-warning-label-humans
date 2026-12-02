"""Entry for a make.fun judged-artifact bounty: writes one line to /output/entry.txt."""
import os

LINE = 'WARNING: Contents will insist they are fine while actively on fire. Believe the fire.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
