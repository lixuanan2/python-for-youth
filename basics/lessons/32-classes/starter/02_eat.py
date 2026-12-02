class Pet:
    def __init__(self, name):
        self.name = name
        self.food = 0
    def eat(self, n):
        self.food += n

a = Pet("咪咪")
a.eat(3)
a.eat(2)
print(a.food)
