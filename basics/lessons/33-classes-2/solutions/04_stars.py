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
        return self.name + " " + "*" * self.food
a = Pet("咪咪")
a.eat(3)
print(a)
