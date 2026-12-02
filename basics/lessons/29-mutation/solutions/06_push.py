def push_right(road):
    p = 0
    for i in range(len(road)):
        if road[i] == "人":
            p = i
    if p + 1 < len(road) and road[p + 1] == "空":
        road[p], road[p + 1] = "空", "人"
    elif p + 2 < len(road) and road[p + 1] == "箱" and road[p + 2] == "空":
        road[p], road[p + 1], road[p + 2] = "空", "人", "箱"
road = input().split()
k = int(input())
for i in range(k):
    push_right(road)
print(" ".join(road))
