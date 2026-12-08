# Say your boss emails you thousands of files with American-style dates (MM-DD-YYYY) in their names and needs them renamed to European-style dates (DD-MM-YYYY). This boring task could take all day to do by hand! Instead, write a program that does the following:

#  1.  Searches all filenames in the current working directory and all subdirectories for American-style dates. Use the os.walk() function to go through the subfolders.

#  2.  Uses regular expressions to identify filenames with the MM-DD-YYYY pattern in them—for example, spam12-31-1900.txt. Assume the months and days always use two digits, and that files with non-date matches don’t exist. (You won’t find files named something like 99-99-9999.txt.)

#  3.  When a filename is found, renames the file with the month and day swapped to make it European-style. Use the shutil.move() function to do the renaming.

# MM-DD-YYYY needs to become DD-MM-YYYY; simply swap the two values; can we store as smaller parts of a re group
# use capture group so that [0]-[1]-[2] becomes [1]-[0]-[2], which becomes the name of the new file that is written using the shutil.move() function

import os
import shutil
import re
from pathlib import Path

# Set regular expression for American date format
regex_american_date_format_pattern = re.compile(r"(?P<prefix>.*?)(?P<month>\d{2})-(?P<day>\d{2})-(?P<year>\d{4})\.(?P<extension>.+)"

# Set current working directory
current_working_directory = Path.cwd()

# Walk current working directory and rename any files that match the provided regex
for folder_name, subfolders, filenames in os.walk(current_working_directory):
    for filename in filenames:
        p = Path(folder_name)
        is_american_date_format = re.search(regex_american_date_format_pattern, filename)
        if is_american_date_format:
            new_filename = is_american_date_format.expand(r"\g<prefix>\g<day>-\g<month>-\g<year>.\g<extension>")
            print(f"Renaming {p}/{filename} to be {p}/{new_filename}" )
            shutil.move(p / filename, p / new_filename)
