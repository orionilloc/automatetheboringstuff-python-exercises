# Write a program that finds all files with a given prefix, such as spam001.txt, spam002.txt, and so on, in a single folder and locates any gaps in the numbering (such as if there is a spam001.txt and a spam003.txt but no spam002.txt). Have the program rename all the later files to close this gap.

import re
import sys
from pathlib import Path

folder = Path(input("Enter a folder to check for any numbering gaps: ")).expanduser()
prefix = input("Enter the filename prefix: ")

if not folder.is_dir():
    sys.exit(f"Not a directory: {folder}")

pattern = re.compile(re.escape(prefix) + r"(\d+)(\.\w+)")

matches = []

for path in folder.iterdir():
    match = pattern.fullmatch(path.name)
    if path.is_file() and match:
        matches.append((int(match.group(1)), match.group(1), match.group(2), path))

if not matches:
    sys.exit("No matching files found...")

matches.sort()
print(len(matches), matches[0][0], matches[-1][0])
expected = matches[0][0]

for number, digits, extension, path in matches:
    if number != expected:
        new_name = f"{prefix}{str(expected).zfill(len(digits))}{extension}"
        print(f"{path.name} -> {new_name}")
    expected += 1
