# Program 1(b): Senior Citizen Checker

print("=== SENIOR CITIZEN CHECKER ===")

name = input("Enter your name: ")
birth_year = int(input("Enter your year of birth: "))

# As given in the lab PDF (assuming current year is 2024)
current_year = 2024
age = current_year - birth_year

if age >= 60:
    print(f"Hello {name}! You are {age} years old.")
    print("You are a SENIOR CITIZEN.")
else:
    print(f"Hello {name}! You are {age} years old.")
    print("You are NOT a senior citizen.")
