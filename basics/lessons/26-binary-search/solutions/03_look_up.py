a = [2, 5, 9, 14, 20, 27, 33, 41]
target = int(input())
lo = 0
hi = len(a) - 1
mid = (lo + hi) // 2
print(a[mid])
while a[mid] != target:
    if a[mid] < target:
        lo = mid + 1
    else:
        hi = mid - 1
    mid = (lo + hi) // 2
    print(a[mid])
print("下标", mid)
