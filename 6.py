# Program 6: Sort the Contents of a Text File into a Separate File

import sys
import os

fname = input("Enter the filename whose contents are to be sorted: ")

if not os.path.isfile(fname):
    print("File", fname, "doesn't exist")
    sys.exit(0)

with open(fname, "r", encoding="utf-8") as infile:
    myList = infile.readlines()

lineList = []
for line in myList:
    lineList.append(line.strip())

lineList.sort()

with open("sorted.txt", "w", encoding="utf-8") as outfile:
    for line in lineList:
        outfile.write(line + "\\n")

if os.path.isfile("sorted.txt"):
    print("\\nFile containing sorted content sorted.txt created successfully")
    print("sorted.txt contains", len(lineList), "lines")
    print("Contents of sorted.txt")
    print("=" * 65)

    with open("sorted.txt", "r", encoding="utf-8") as rdFile:
        for line in rdFile:
            print(line, end="")
