class Book:
    def __init__(self, title):
        self.title = title
        self.out = False
    def borrow(self):
        if self.out:
            return False
        self.out = True
        return True
    def give_back(self):
        if not self.out:
            return False
        self.out = False
        return True
    def __str__(self):
        if self.out:
            return f"《{self.title}》借出"
        return f"《{self.title}》在馆"

books = []
n = int(input())
for i in range(n):
    books.append(Book(input()))
k = int(input())
for i in range(k):
    op = input().split()
    for b in books:
        if b.title == op[1]:
            if op[0] == "借":
                if not b.borrow():
                    print(b.title, "已经借出了")
            else:
                if not b.give_back():
                    print(b.title, "本来就在馆")
for b in books:
    print(b)
