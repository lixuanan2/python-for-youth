class Pet:
    def __init__(self, name):
        self.name = name
        self.food = 0
    def eat(self, n):
        self.food += n
    def play(self):
        if self.food > 0:
            self.food -= 1
            return f"{self.name} 玩得很开心"
        return f"{self.name} 饿了，不想玩"

a = Pet("咪咪")
a.eat(1)
print(a.play())
print(a.play())
