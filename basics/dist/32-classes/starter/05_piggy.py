# 【存钱罐】
# 写一张存钱罐的图纸 Piggy：造的时候里面 0 元；put(n) 存 n 元；
#   take(n) 取 n 元，钱够才取，交回 True，不够就不取，交回 False。
# 第一行输入几条命令，下面每行一条：存 10 或 取 3。
#   取不到就说“不够，只有 几 元”，做完说“还剩 几 元”。
# 例如输入（每个一行）：4、存 10、取 3、取 20、存 5
# 应该输出：
#   不够，只有 7 元
#   还剩 12 元
# ↓ 从这里开始写

class Piggy:
    def __init__(self):
        self.money = 0
    def put(self, n):
        return None
    def take(self, n):
        return False

p = Piggy()
k = int(input())
for i in range(k):
    op = input().split()
    if op[0] == "存":
        p.put(int(op[1]))
    else:
        if not p.take(int(op[1])):
            print("不够，只有", p.money, "元")
print("还剩", p.money, "元")
