road = input().split()
k = int(input())
for i in range(k):
    push_right(road)
print(" ".join(road))
