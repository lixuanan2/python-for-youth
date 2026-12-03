# 【跳绳排行】
# 第一行输入 n，下面 n 行，每行“名字 跳绳次数”，
#   同一个人可能出现好几次。把每人的次数加起来，
#   从多到少输出前三（不到三人就全输出），每行“名字 次数”。
#   次数一样的，先出现的排前面。
# 例如输入（每个一行）：6、Mia 120、Leo 150、Ada 140、Mia 90、Bo 60、Leo 30
# 应该输出（每个一行）：Mia 210、Leo 180、Ada 140
# ↓ 从这里开始写

def by_count(p):
    return 0
total = {}
n = int(input())
for i in range(n):
    two = input().split()
top = sorted(total.items(), key=by_count, reverse=True)
for name, count in top[:3]:
    print(name, count)
