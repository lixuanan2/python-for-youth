name = input()
today = input()
steps = []
try:
    with open(name) as f:
        for line in f:
            steps.append(int(line))
except FileNotFoundError:
    print("新的记步本")
steps.append(int(today))
with open(name, "a") as f:
    f.write(today + "\n")
print("一共", len(steps), "天")
print("最多", max(steps), "步")
