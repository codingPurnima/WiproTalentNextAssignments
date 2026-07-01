# Read the file
file = open("sample.txt", "r")

lines = file.readlines()
file.close()

# Find meeting time
time = len(lines)

if time > 12:
    time = time - 12

# Find meeting place
text = " ".join(lines)
words = text.split()

freq = {}

for word in words:
    word = word.strip(".,!?").capitalize()
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

place = ""
max_count = 0

for word in freq:
    if freq[word] > max_count:
        max_count = freq[word]
        place = word

# Display secret message
print("Meeting Time:", time, "o'clock")
print("Meeting Place:", place + " Street")