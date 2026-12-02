def load(name):
    words = []
    try:
        with open(name) as f:
            for line in f:
                words.append(line.strip())
    except FileNotFoundError:
        words = []
    return words
def add(name, word):
    with open(name, "a") as f:
        f.write(word + "\n")
