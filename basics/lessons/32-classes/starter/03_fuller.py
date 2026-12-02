class Pet:
    def __init__(self, name):
        self.name = name
        self.food = 0
    def eat(self, n):
        self.food += n

a = Pet("咪咪")
b = Pet("球球")
for i in range(3):
    two = input().split()
    a.eat(int(two[0]))
    b.eat(int(two[1]))
if a.food > b.food:
    print(a.name, "更饱")
elif b.food > a.food:
    print(b.name, "更饱")
else:
    print("一样饱")
