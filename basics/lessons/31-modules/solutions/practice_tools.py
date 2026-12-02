def count_long(words, n):
    count = 0
    for w in words:
        if len(w) >= n:
            count += 1
    return count


def count_start(words, ch):
    count = 0
    for w in words:
        if w[0] == ch:
            count += 1
    return count
