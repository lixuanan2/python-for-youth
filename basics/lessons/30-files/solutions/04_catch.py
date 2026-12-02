words = []
try:
    with open("words.txt") as f:
        for line in f:
            words.append(line.strip())
except FileNotFoundError:
    print("还没有生词本")
print(words)
