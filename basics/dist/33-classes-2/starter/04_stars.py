# 【用星星介绍自己】
# 把 __str__ 改成交回名字、一个空格，再加 food 个星。
#   第 18 课学过，"*" * 3 是三个星。
# 运行后应该输出：咪咪 ***
# 提示：__str__ 交回一句话。
# ↓ 在下面这段程序上改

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
a = Pet("咪咪")
a.eat(3)
print(a)
