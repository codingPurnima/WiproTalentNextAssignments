import re

sentence = input("Enter sentence: ")

words = re.findall(r"[A-Za-z]+", sentence)

clean_sentence = " ".join(words)

print(clean_sentence)