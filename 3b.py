# Program 3(b): Frequency of Each Digit

num = input("Enter a number: ")
print("The number entered is:", num)

uDig = set(num)
for elem in uDig:
    print(elem, "occurs", num.count(elem), "times")
