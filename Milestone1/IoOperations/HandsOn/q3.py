text = input("Enter text to append: ")

file = open("sample.txt", "a")

file.write(text + "\n")

file.close()

print("Text appended successfully.")