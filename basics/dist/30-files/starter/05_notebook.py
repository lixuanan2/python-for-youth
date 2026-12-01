words = []
try:
    with open("words.txt") as f:
        for line in f:
            words.append(line.strip())
except FileNotFoundError:
    print("还没有生词本")
new = input()
if new in words:
    print("已经有了")
else:
    with open("words.txt", "a") as f:
        f.write(new + "\n")
    print("记下了")
