num1 = int(input("What would you like the first number to be?"))
num2 = int(input("What would you like the second number to be?"))
calc = input("What calculation do you want performed?")
if calc == "+":
    print(f"the result of the adition is {num1 + num2}")
elif calc == "-":
    print(f"the result of the subtraction is {num1 - num2}")
elif calc == "*":
    print(f"the result of the multiplication is {num1 * num2}")
elif calc == "/":
    print(f"the result of the division is {num1 / num2}")
else:
    print("error")
