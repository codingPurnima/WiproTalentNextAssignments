word = input("Enter the word to search: ")

file = open("sample.txt", "r")

text = file.read()

file.close()

words = text.split()

count = words.count(word)

print("Frequency of", word, "=", count)