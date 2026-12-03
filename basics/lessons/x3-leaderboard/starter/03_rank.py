top = [("Leo", 8100), ("Ada", 6300),
       ("Mia", 6300), ("Bo", 3000)]
rank = 0
for i in range(len(top)):
    if i == 0 or top[i][1] != top[i - 1][1]:
        rank = i + 1
    print(rank, top[i][0], top[i][1])
