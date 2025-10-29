with open("text.txt", "r", encoding="utf-8") as f:
    text = f.read()
words = text.split()
unique = set(words)
with open("output.txt", "w", encoding="utf-8") as f:
    for word in unique:
        f.write(word + "\n")
