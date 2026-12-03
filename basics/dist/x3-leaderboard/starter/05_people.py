def by_age(p):
    return p["age"]
people = [
    {"name": "Mia", "age": 12},
    {"name": "Leo", "age": 10},
    {"name": "Ada", "age": 11},
]
for p in sorted(people, key=by_age):
    print(p["name"], p["age"])
