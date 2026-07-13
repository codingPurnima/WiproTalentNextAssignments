import re

text = input("Enter a string: ")

if re.fullmatch("[0-7]+", text):
    print("Valid Octal Number")
else:
    print("Not an Octal Number")