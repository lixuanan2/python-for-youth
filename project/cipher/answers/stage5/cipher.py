# 密码小队 —— 第 1 到 5 关的参考答案（老师用，不要发给学生）


# ===== 老师写好的，不用改 =====
# 26 个小写字母：ALPHA[p] 是第 p 个（从 0 数）
ALPHA = "abcdefghijklmnopqrstuvwxyz"

# 每个字母的分数（第 3 关用）：拼音里越常见，分越高。WEIGHTS[p] 是第 p 个字母的分数
WEIGHTS = [9, 5, 4, 6, 8, 3, 6, 7, 9, 4, 3, 5, 6, 8, 8, 3, 3, 5, 6, 6, 7, 0, 4, 5, 6, 5]


# ===== 参考答案 =====

def letter_pos(ch):
    # 给它：一个字符 ch
    # 还给你：ch 是第几个小写字母（a 是 0，b 是 1，……，z 是 25）；不是小写字母，就还 -1
    # 提示：用 for 循环把 ALPHA 的 26 个字母一个一个和 ch 比，一样就记下是第几个
    # 例子：letter_pos('c') 还 2
    #       letter_pos('z') 还 25
    #       letter_pos(' ') 还 -1（空格不是字母）
    #       letter_pos('A') 还 -1（只认小写字母）
    pos = -1
    for i in range(26):
        if ALPHA[i] == ch:
            pos = i
    return pos


def letter_at(p):
    # 给它：一个整数 p，可以比 25 大，也可以是负数
    # 还给你：第 p 个小写字母，转圈算：26 又是 a，27 是 b；-1 往回退一个，是 z
    # 提示：p % 26 一定在 0 到 25 之间（负数也是）
    # 例子：letter_at(2) 还 'c'
    #       letter_at(27) 还 'b'（转了一圈）
    #       letter_at(-1) 还 'z'（往回退一个）
    return ALPHA[p % 26]


def shift_letter(ch, k):
    # 给它：一个字符 ch，钥匙 k（整数，可以是负数）
    # 还给你：ch 往后移 k 个以后的字母（k 是负数就往前移），过了 z 从 a 接着数
    # ch 不是小写字母（空格、标点、数字、大写字母），原样交回
    # 提示：用上面写好的 letter_pos 和 letter_at
    # 例子：shift_letter('a', 3) 还 'd'
    #       shift_letter('x', 3) 还 'a'（过了 z 从 a 接着数）
    #       shift_letter('d', -3) 还 'a'（往前移）
    #       shift_letter('!', 5) 还 '!'（不是字母，不移）
    p = letter_pos(ch)
    if p == -1:
        return ch
    return letter_at(p + k)


def encrypt(text, k):
    # 给它：一句话 text，钥匙 k
    # 还给你：text 里每个小写字母都往后移 k 个以后的新句子；空格、标点、数字、大写字母都留着
    # 提示：从空字符串 "" 开始，用 for 把 text 的字符一个一个取出来，shift_letter 移好以后用 + 接在后面
    # 例子：encrypt("abc", 1) 还 "bcd"
    #       encrypt("ni hao", 1) 还 "oj ibp"（空格留着）
    #       encrypt("xyz", 3) 还 "abc"
    result = ""
    for ch in text:
        result = result + shift_letter(ch, k)
    return result


def decrypt(text, k):
    # 给它：加密过的一句话 text，钥匙 k
    # 还给你：每个小写字母往回移 k 个，变回原来的话
    # 提示：往回移 k 个，就是往后移 -k 个。想一想，能不能直接用你的 encrypt
    # 例子：decrypt("bcd", 1) 还 "abc"
    #       decrypt("oj ibp", 1) 还 "ni hao"
    #       decrypt("abc", 3) 还 "xyz"
    return encrypt(text, -k)


def count_letters(text):
    # 给它：一句话 text
    # 还给你：里面有几个小写字母（空格、标点、数字、大写字母都不算）
    # 例子：count_letters("ni hao") 还 5
    #       count_letters("123 go") 还 2
    #       count_letters("") 还 0
    n = 0
    for ch in text:
        if letter_pos(ch) != -1:
            n = n + 1
    return n


def score(text):
    # 给它：一句话 text
    # 还给你：每个小写字母的分数加起来。第 p 个字母的分数是 WEIGHTS[p]；不是小写字母，不得分
    # 例子：score("a") 还 9
    #       score("ai") 还 18（9 + 9）
    #       score("ni hao") 还 41（8 + 9 + 7 + 9 + 8）
    total = 0
    for ch in text:
        p = letter_pos(ch)
        if p != -1:
            total = total + WEIGHTS[p]
    return total


def best_key(text):
    # 给它：加密过的一句话 text（不知道钥匙）
    # 还给你：最可能的钥匙（0 到 25）：用哪把钥匙 decrypt 出来，score 最高，就是哪把
    # 一样高分的，留最小的那把
    # 提示：像第 9 课找最大值：先让 best 是 0，钥匙 1 到 25 都试，解出来的分比 best 解出来的高，就换成这把
    # 例子：best_key("zr phq plqj wldq tx jrqj bxdq zdq") 还 3
    #       best_key("ni hao") 还 0（没加密，钥匙 0 解出来分最高）
    #       best_key("123 !") 还 0（没有字母，每把钥匙一样高分，留最小的）
    best = 0
    for k in range(1, 26):
        if score(decrypt(text, k)) > score(decrypt(text, best)):
            best = k
    return best


def make_report(text, k):
    # 给它：加密过的一句话 text，钥匙 k
    # 还给你：用钥匙 k 解开的破解报告，一个字典："key" 是 k，"plain" 是解出来的话，"score" 是这句话的分数
    # 例子：make_report("dbc", 1) 还 {"key": 1, "plain": "cab", "score": 18}
    #       make_report("ni hao", 0) 还 {"key": 0, "plain": "ni hao", "score": 41}
    plain = decrypt(text, k)
    return {"key": k, "plain": plain, "score": score(plain)}


def better(a, b):
    # 给它：两份破解报告 a、b
    # 还给你：分数高的那一份（整个字典）；一样高，交回前一份 a
    # 例子：better(make_report("bj", 0), make_report("bj", 1)) 还后一份（它解出 "ai"，18 分；前一份 "bj" 只有 9 分）
    if b["score"] > a["score"]:
        return b
    return a


def crack(text):
    # 给它：加密过的一句话 text
    # 还给你：最好的那份破解报告：26 把钥匙里，解出来分最高的那一份；一样高分，留钥匙小的
    # 提示：先拿钥匙 0 的报告当最好的，再把钥匙 1 到 25 的报告一份一份和它比，用你的 better 挑
    # 例子：crack("zr phq plqj wldq tx jrqj bxdq zdq") 还 {"key": 3, "plain": "wo men ming tian qu gong yuan wan", "score": 184}
    best = make_report(text, 0)
    for k in range(1, 26):
        best = better(best, make_report(text, k))
    return best


def word_shift(word, n):
    # 给它：口令 word（小写字母，至少一个），一句话里的第几个字母 n（从 0 数）
    # 还给你：第 n 个字母要移几个：用口令的哪个字母，就移它的 letter_pos 个（a 移 0，b 移 1……）
    # 口令用完了从头再来：口令 "abc"，第 3 个字母又用 a，第 4 个用 b
    # 例子：word_shift("abc", 1) 还 1
    #       word_shift("abc", 3) 还 0（口令用完了，又是 a）
    #       word_shift("key", 4) 还 4（第 4 个用 e）
    return letter_pos(word[n % len(word)])


def encrypt_word(text, word):
    # 给它：一句话 text，口令 word
    # 还给你：用口令加密以后的话：第 1 个字母按 word_shift(word, 0) 移，第 2 个字母按 word_shift(word, 1) 移……
    # 空格、标点、数字、大写字母不移，也不用掉口令的字母
    # 口令是空的（""），原样交回：不然 % 后面是 0，会出错
    # 提示：另用一个变量 j 记“用到口令的第几个了”，每移一个字母，j 加 1
    # 例子：encrypt_word("aaa", "abc") 还 "abc"
    #       encrypt_word("xyz", "bcd") 还 "yac"
    #       encrypt_word("Hi there", "ab") 还 "Hi uhfrf"（H 和空格不移，也不用掉口令的字母）
    if word == "":
        return text
    result = ""
    j = 0
    for ch in text:
        if letter_pos(ch) == -1:
            result = result + ch
        else:
            result = result + shift_letter(ch, word_shift(word, j))
            j = j + 1
    return result


def decrypt_word(text, word):
    # 给它：用口令加密过的话 text，口令 word
    # 还给你：解开以后的话：每个字母按口令往回移
    # 空格这些照样不移、不用掉口令的字母；口令是空的，原样交回
    # 例子：decrypt_word("abc", "abc") 还 "aaa"
    #       decrypt_word("yac", "bcd") 还 "xyz"
    if word == "":
        return text
    result = ""
    j = 0
    for ch in text:
        if letter_pos(ch) == -1:
            result = result + ch
        else:
            result = result + shift_letter(ch, -word_shift(word, j))
            j = j + 1
    return result
