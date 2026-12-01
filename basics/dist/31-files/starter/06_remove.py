# 【删掉一个词】
# 在例题上改：输入一个词。生词本里有，就把它从文件里删掉，
#   输出“删掉了”；没有就输出“没有这个词”。别的词顺序不变。
# 例子里 words.txt 原来是 apple、cat、dog。
# 例如输入：cat
# 应该输出：删掉了
# 提示："w" 会清空再写，正好用来整个重写。
# ↓ 在下面这段程序上改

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
