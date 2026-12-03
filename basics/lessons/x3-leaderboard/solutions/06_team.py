def by_score(p):
    return p["score"]
team = [
    {"name": "Mia", "score": 88},
    {"name": "Leo", "score": 95},
    {"name": "Ada", "score": 88},
    {"name": "Bo", "score": 70},
]
top = sorted(team, key=by_score, reverse=True)
rank = 0
for i in range(len(top)):
    if i == 0 or top[i]["score"] != top[i - 1]["score"]:
        rank = i + 1
    print(rank, top[i]["name"], top[i]["score"])
