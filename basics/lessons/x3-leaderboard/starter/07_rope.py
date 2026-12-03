def by_count(p):
    return 0
total = {}
n = int(input())
for i in range(n):
    two = input().split()
top = sorted(total.items(), key=by_count, reverse=True)
for name, count in top[:3]:
    print(name, count)
