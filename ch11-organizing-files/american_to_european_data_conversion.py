# Say your boss emails you thousands of files with American-style dates (MM-DD-YYYY) in their names and needs them renamed to European-style dates (DD-MM-YYYY). This boring task could take all day to do by hand! Instead, write a program that does the following:

#  1.  Searches all filenames in the current working directory and all subdirectories for American-style dates. Use the os.walk() function to go through the subfolders.

#  2.  Uses regular expressions to identify filenames with the MM-DD-YYYY pattern in them—for example, spam12-31-1900.txt. Assume the months and days always use two digits, and that files with non-date matches don’t exist. (You won’t find files named something like 99-99-9999.txt.)

#  3.  When a filename is found, renames the file with the month and day swapped to make it European-style. Use the shutil.move() function to do the renaming.

# check current working directory then walk folderso
# regex for american
# regex for european?

# MM-DD-YYYY needs to become DD-MM-YYYY; simply swap the two values; can we store as smaller parts of a re group
# use capture group so that [0]-[1]-[2] becomes [1]-[0]-[2], which becomes the name of the new file that is written using the shutil.move() function


import os
import shutil
import re
from pathlib import Path
# regex 1. PREFIX 2. MONTH 3. DAY 4. YEAR  stem
regex_american_date_format = re.compile(r"(?P<prefix>\D+)(?P<month>\w+)\-(?P<day>\w+)\-(?P<year>\w+)\.(?P<extension>\w+)")

current_working_directory = pathlib.Path.cwd()

for folder_name, subfolders, filenames in os.walk(current_working_directory):
    for filename in filenames:
        p = Path(folder_name)
        f = Path(filenames)
        is_american_date_format = # re.search(pattern, filename) whatever makes the regex true # also break apart filesystem naming here so it gets reassembled properly?
        if is_american_date_format:
            print(f"Renaming {p}/{filename} to be {new_filename}" )
            #shutil.move()
