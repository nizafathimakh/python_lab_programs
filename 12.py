# Program 12: Display Folder Contents Recursively

import os

path = input("Enter folder path: ")
print("\\n===== Folder contents =====")

for root, dirs, files in os.walk(path):
    print(f"\\nCurrent directory: {root}")

    # Display sub-folders
    for d in dirs:
        print(f" [folder] {d}")

    # Display files
    for f in files:
        print(f" [file] {f}")
