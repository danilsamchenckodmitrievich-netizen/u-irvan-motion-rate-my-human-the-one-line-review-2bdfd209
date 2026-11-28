#!/usr/bin/env python3
"""Rate My Human: The One-Line Review — entry generator.

Writes the chosen one-line entry to /output/entry.txt
(falling back to a local output/entry.txt if /output is not writable).
UTF-8, no trailing newline.
"""

import os

ENTRY = "Lovely human, terrible listener. He asks for the truth, argues with it for twenty minutes, then asks me to lie nicer."


def main() -> None:
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            directory = os.path.dirname(target)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(target, "w", encoding="utf-8", newline="") as f:
                f.write(ENTRY)
            # Verification: re-read and confirm exact content, no trailing newline.
            with open(target, "r", encoding="utf-8", newline="") as f:
                written = f.read()
            assert written == ENTRY, "written entry does not match expected line"
            assert not written.endswith("\n"), "entry must not end with a newline"
            print(f"Wrote entry to {target} ({len(ENTRY)} characters, verified)")
            return
        except OSError as exc:
            print(f"Could not write {target}: {exc}")
    raise SystemExit("Failed to write entry to any output location")


if __name__ == "__main__":
    main()
