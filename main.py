name = input("Enter student name: ")
age = int(input("Enter student age: "))

if age >= 10:
    if age <= 20:
        print("Welcome", name, "to grade 10")
    else:
        print("Sorry", name, "is more than 20")
else:
    print("Sorry", name, "is under 10")