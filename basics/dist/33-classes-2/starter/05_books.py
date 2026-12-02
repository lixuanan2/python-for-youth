# 【图书馆的书】
# 写图纸 Book：造的时候记书名，在馆。borrow() 借出：
#   已经借出了就交回 False，不然借出、交回 True；
#   give_back() 还回来：本来就在馆就交回 False。
#   __str__ 交回“《西游记》借出”或“《西游记》在馆”。
# 输入几本书（一行一本），再输入几条“借 书名”“还 书名”。借不了、
#   还不了由外面说，最后一本一本 print。
# 例如输入（每个一行）：3、西游记、水浒传、红楼梦、3、借 西游记、借 西游记、还 红楼梦
# 应该输出（一共 5 行，这里用 / 隔开）：
#   西游记 已经借出了 / 红楼梦 本来就在馆 / 《西游记》借出
#   《水浒传》在馆 / 《红楼梦》在馆
# ↓ 从这里开始写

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
