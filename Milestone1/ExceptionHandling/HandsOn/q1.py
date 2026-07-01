try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    result = num1 / num2

except Exception as e:
    print("Error:", e)

else:
    print("Result =", result)