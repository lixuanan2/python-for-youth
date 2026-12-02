class Pet:
    def __init__(self, name):
        self.name = name
        self.food = 0
    def set_food(self, n):
        if n >= 0 and n <= 10:
            self.food = n
    def get_food(self):
        return self.food
a = Pet("咪咪")
a.set_food(5)
a.set_food(-3)
a.set_food(12)
print(a.get_food())
