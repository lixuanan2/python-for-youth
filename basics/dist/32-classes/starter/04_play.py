# 【加一个 play】
# 在图纸里加方法 play(self)：吃过东西（food 大于 0）就少一份，
#   交回“咪咪 玩得很开心”；没吃过就交回“咪咪 饿了，不想玩”。
# 运行后应该输出：
#   咪咪 玩得很开心
#   咪咪 饿了，不想玩
# 提示：方法交回一句话，外面 print。
# ↓ 在下面这段程序上改

class Pet:
    def __init__(self, name):
        self.name = name
        self.food = 0
    def eat(self, n):
        self.food += n

a = Pet("咪咪")
a.eat(1)
print(a.play())
print(a.play())
