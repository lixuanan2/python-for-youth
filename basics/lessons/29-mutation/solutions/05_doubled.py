def doubled(nums):
    b = nums[:]
    for i in range(len(b)):
        b[i] *= 2
    return b
x = []
for w in input().split():
    x.append(int(w))
y = doubled(x)
print(x)
print(y)
