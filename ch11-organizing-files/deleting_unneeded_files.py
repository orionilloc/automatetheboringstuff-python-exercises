# It’s not uncommon for a few unneeded but humongous files or folders to take up the bulk of the space on your hard drive. If you’re trying to free up room on your computer, it’s more effective to identify the largest unneeded files first.

# Write a program that walks through a folder tree and searches for exceptionally large files or folders—say, ones that have a file size of more than 100MB. (Remember that, to get a file’s size, you can use os.path.getsize() from the os module.) Print these files with their absolute path to the screen.

import os, shutil
from pathlib import Path

# Calculate 100 MB for the Linux file system
large_file_size = 100 * 1024 * 1024

specified_folder_tree = input("Enter a folder tree to walk for large file deletion: ")

h = Path.home()

for folder_name, subfolders, filenames in os.walk(h / specified_folder_tree):
    for filename in filenames:
        p = Path(folder_name)
        is_large_file = os.path.getsize(p / filename) > large_file_size
        if is_large_file:
            print(f"Deleting {p}/{filename}" )
            # Uncomment the line below for irreversible, destructive actions
            #os.unlink(p/filename)
