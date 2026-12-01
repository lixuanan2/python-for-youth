words = []
try:
    with open("words.txt") as f:
        for line in f:
            words.append(line.strip())
except FileNotFoundError:
    print("还没有生词本")
old = input()
if old in words:
    with open("words.txt", "w") as f:
        for word in words:
            if word != old:
                f.write(word + "\n")
    print("删掉了")
else:
    print("没有这个词")
