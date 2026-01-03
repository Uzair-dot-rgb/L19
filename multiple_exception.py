try:
    num1, num2 = eval(input("Enter two numbers separated by a comma : "))
    result = num1 / num2
    print("The result is : ", result)

except ZeroDivisionError:
    print("Number cannot be divided by zero.")
except ValueError:
    print("Invalid input. Please enter integers only.")
except SyntaxError:
    print("Syntax is incorrect. Please write it like this: num1, num2.")
except:
    print("Wrong input.")
else:
    print("There is no error.")
finally:
    print("This will always execute.")
