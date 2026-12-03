# 【队员排名】
# 写 by_score，让队员按分数从高到低排，再照第 7 页写出名次，
#   分数一样就并列。这回每个人是一本字典，
#   分数要写 top[i]["score"]。
# 运行后应该输出（每个一行）：1 Leo 95、2 Mia 88、2 Ada 88、4 Bo 70
# 提示：名次那段，照第 7 页改。
# ↓ 在下面这段程序上改

team = [
    {"name": "Mia", "score": 88},
    {"name": "Leo", "score": 95},
    {"name": "Ada", "score": 88},
    {"name": "Bo", "score": 70},
]
top = team
for p in top:
    print(p["name"], p["score"])
