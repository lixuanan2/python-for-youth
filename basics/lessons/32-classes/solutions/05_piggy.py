class Piggy:
    def __init__(self):
        self.money = 0
    def put(self, n):
        self.money += n
    def take(self, n):
        if n <= self.money:
            self.money -= n
            return True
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
