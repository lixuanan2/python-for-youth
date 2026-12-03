def by_count(p):
    return p[1]
total = {}
n = int(input())
for i in range(n):
    two = input().split()
    total[two[0]] = total.get(two[0], 0) + int(two[1])
top = sorted(total.items(), key=by_count, reverse=True)
for name, count in top[:3]:
    print(name, count)
