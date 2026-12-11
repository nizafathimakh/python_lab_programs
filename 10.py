# Program 10: Data Summary Generator

import csv

filename = input("Enter CSV file name (with .csv extension): ")

# Read the CSV file into a list of dictionaries.
data = []
with open(filename, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        data.append(row)

if not data:
    print("The CSV file is empty or has no data rows.")
else:
    print("\\nAvailable columns:")
    columns = list(data[0].keys())
    for col in columns:
        print("-", col)

    col_name = input("\\nEnter the column name to summarize: ")

    if col_name not in columns:
        print("Column not found!")
    else:
        values = []
        for row in data:
            try:
                values.append(float(row[col_name]))
            except (ValueError, TypeError):
                pass

        if len(values) > 0:
            maximum = max(values)
            minimum = min(values)
            average = sum(values) / len(values)

            print("\\n===== Summary Report =====")
            print(f"Column: {col_name}")
            print(f"Maximum value: {maximum}")
            print(f"Minimum value: {minimum}")
            print(f"Average value: {average:.2f}")
        else:
            print("No numeric data found in this column!")
