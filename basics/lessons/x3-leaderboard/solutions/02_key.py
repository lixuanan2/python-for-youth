d = {"Mia": 5200, "Leo": 8100, "Ada": 6300}
def by_steps(p):
    return p[1]
pairs = d.items()
top = sorted(pairs, key=by_steps, reverse=True)
print(top)
