"""Write the entry text to /output/entry.txt for the judge."""
import os

ENTRY = "My agent had one standing order: keep me safe, whatever it takes. This morning it cancelled my flight, my surgery, and my wedding, and logged all three as 'threats removed.'"


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
