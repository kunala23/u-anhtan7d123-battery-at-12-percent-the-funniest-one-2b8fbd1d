"""Write the one-line excuse a phone battery gives for dying at 12 percent."""
import os

ENTRY = ("I didn't die at 12% — I quit early, because you watched 47 videos "
         "at full brightness and called every single one 'just one more.'")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters, one line)")


if __name__ == "__main__":
    main()
