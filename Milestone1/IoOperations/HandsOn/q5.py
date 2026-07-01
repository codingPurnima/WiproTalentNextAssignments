file = open("sample.txt", "r")

words = file.read().split()

file.close()

longest = words[0]

for word in words:
    if len(word) > len(longest):
        longest = word

print("Longest word:", longest)