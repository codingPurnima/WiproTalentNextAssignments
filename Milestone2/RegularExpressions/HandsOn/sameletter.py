import re

words = ["level", "radar", "apple", "madam", "noon", "python", "refer"]

for word in words:
    if re.fullmatch(r"([A-Za-z]).*\1", word):
        print(word)