import re

file = open("sample.html", "r")
html = file.read()
file.close()

texts = re.findall(r">([^<>]+)<", html)

for text in texts:
    if text.strip():
        print(text.strip())