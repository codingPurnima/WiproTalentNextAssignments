import re

email = input("Enter email: ")

match = re.match(r"(\w+)@(\w+)\.(\w+)", email)

if match:
    print("User ID :", match.group(1))
    print("Domain  :", match.group(2))
    print("Suffix  :", match.group(3))
else:
    print("Invalid Email")