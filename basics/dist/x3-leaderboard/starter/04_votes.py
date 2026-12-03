def by_votes(p):
    return p[1]
votes = {}
n = int(input())
for i in range(n):
    c = input()
    votes[c] = votes.get(c, 0) + 1
top = sorted(votes.items(), key=by_votes, reverse=True)
rank = 0
for i in range(len(top)):
    if i == 0 or top[i][1] != top[i - 1][1]:
        rank = i + 1
    print(rank, top[i][0], top[i][1])
