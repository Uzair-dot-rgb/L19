try:
    age = int(input("Enter your age: "))

    if age < 0 or age > 150:
        print("Error: Age value out of a realistic range.")
    else:
        print(f"Age entered: {age}")
        if age % 2 == 0:
            print("The age is even.")
        else:
            print("The age is odd.")
except ValueError:
    print("Error: Invalid input. Please enter a numerical value for age.")