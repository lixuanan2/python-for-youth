def add_five_copy(scores):
    b = scores[:]
    for i in range(len(b)):
        b[i] += 5
    return b
a = [80, 95]
c = add_five_copy(a)
print(a, c)
