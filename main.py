"""Print a one-line entry and write it to the output directory."""

import os

ENTRY = "She typed for a full minute, then vanished; even my cold tea felt less abandoned, and it had been waiting since the meeting ended."

assert len(ENTRY) <= 140


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
# Entry polished after a first run.
# Entry polished after a first run.
