# 【交回翻倍的新列表】
# 写 doubled(nums)：交回每个数乘 2 的新列表，原来的列表不变。
#   输入一行整数，用空格隔开。程序先算 y = doubled(x)，
#   再输出 x 和 y：x 还是原来的才对。
# 例如输入：1 5
# 应该输出（每个一行）：[1, 5] / [2, 10]
# 提示：先抄一份，改完交回去。
# ↓ 在下面这段程序上改

def doubled(nums):
    # 交回每个数乘 2 的新列表，原来的列表不变
    return []


x = []
for w in input().split():
    x.append(int(w))
y = doubled(x)
print(x)
print(y)
