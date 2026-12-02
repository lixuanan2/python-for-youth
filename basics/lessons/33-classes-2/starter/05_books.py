class Book:
    def __init__(self, title):
        self.title = title
        self.out = False
    def borrow(self):
        return True
    def give_back(self):
        return True
    def __str__(self):
        return f"《{self.title}》"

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
