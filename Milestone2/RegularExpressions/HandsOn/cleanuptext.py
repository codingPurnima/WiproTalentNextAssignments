import re

text = input("Enter text: ")

text = re.sub(r"http\S+|www\.\S+", "", text)   # Remove URLs
text = re.sub(r"#\w+", "", text)               # Remove hashtags
text = re.sub(r"@\w+", "", text)               # Remove mentions
text = re.sub(r"\bRT\b|\bCC\b", "", text)      # Remove RT and CC
text = re.sub(r"[^\w\s]", "", text)            # Remove punctuation

print(text)