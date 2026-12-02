class Pet:
    def __init__(self, name):
        self.name = name
        self.food = 0
    def set_food(self, n):
        if n >= 0 and n <= 10:
            self.food = n
    def get_food(self):
        return self.food
    def eat(self, n):
        self.set_food(self.food + n)
    def __str__(self):
        if self.food == 0:
            return f"{self.name}（饿了）"
        if self.food == 10:
            return f"{self.name}（饱了）"
        return f"{self.name}（吃过了）"
pets = [Pet("咪咪"), Pet("球球"), Pet("豆豆")]
k = int(input())
for i in range(k):
    op = input().split()
    for p in pets:
        if p.name == op[0]:
            p.eat(int(op[1]))
for p in pets:
    print(p)
