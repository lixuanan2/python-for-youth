def eat(pet, n):
    pet["food"] += n
game = {"name": "豆豆", "food": 0}
eat(game, 3)
eat(game, 2)
print(game["food"])
