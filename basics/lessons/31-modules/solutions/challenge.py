import notebook
words = notebook.load("words.txt")
new = input()
if new in words:
    print("已经有了")
else:
    notebook.add("words.txt", new)
    print("记下了，一共", len(words) + 1, "个")
