# Write a program that finds all files with a given prefix, such as spam001.txt, spam002.txt, and so on, in a single folder and locates any gaps in the numbering (such as if there is a spam001.txt and a spam003.txt but no spam002.txt). Have the program rename all the later files to close this gap.


import re
import sys
from pathlib import Path

folder = Path(input("Enter a folder to check for numbering gaps: ")).expanduser()
prefix = input("Enter the filename prefix: ")

if not folder.is_dir():
    sys.exit(f"Not a directory: {folder}")

pattern = re.compile(re.escape(prefix) + r"(\d+)(\.\w+)")

for path in folder.iterdir():
    match = pattern.fullmatch(path.name) # whole name must fit
    if path.is_file() and match:
        print(path.name, match.groups())


# regex for wordNUMBERS
# walk through the folder
# how do i do a comparison between 001 and 002? like a basic count to check against?
# then file for this type gets saved as the new file so how does this look in a loop

# walk the folder
# for file_name in file_names
# mv file to the corrected number and move on; so how does it work once vs multiple times if it gets inevitably corrected
# retain the same print function before introducing anything on an os or shutil level
# man this addles my brain a bit
