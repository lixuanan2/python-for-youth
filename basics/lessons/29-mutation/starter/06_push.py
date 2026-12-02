def push_right(road):
    # 让人往右走一步：前面是空就走过去，前面是箱子、箱子后面是空就推过去
    return


road = input().split()
k = int(input())
for i in range(k):
    push_right(road)
print(" ".join(road))
