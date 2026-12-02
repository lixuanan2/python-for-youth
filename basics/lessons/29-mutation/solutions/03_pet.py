def eat(pet, n):
    pet["food"] += n
    pet["mood"] += 1
def play(pet):
    if pet["food"] > 0:
        pet["food"] -= 1
        pet["mood"] += 2
    else:
        print(pet["name"], "饿了")
game = {"name": "豆豆", "food": 0, "mood": 0}
play(game)
eat(game, 2)
play(game)
print(game)
