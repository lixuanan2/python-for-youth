# 密码小队 —— 第 3 关：给一句话打分
# 你只改最下面“第 3 关：你来写”里的函数。
# 函数名和参数不能改：老师的测试按这些名字检查。
# 写完运行 test_stage3.py 检查；全部通过再运行 play.py 玩。
#
# 字母从 0 数，一共 26 个：
#
#      a  b  c  d  e  f  g  h  i  j  k  l  m
#      0  1  2  3  4  5  6  7  8  9 10 11 12
#      n  o  p  q  r  s  t  u  v  w  x  y  z
#     13 14 15 16 17 18 19 20 21 22 23 24 25
#
# 钥匙 k = 3：每个字母往后移 3 个，过了 z 从 a 接着数。
#
#     原来：a b c d e … w x y z
#     变成：d e f g h … z a b c
#
# 只移小写字母 a 到 z；空格、标点、数字、大写字母原样不动。例如 "ni hao" 用钥匙 1 加密，是 "oj ibp"。


# ===== 老师写好的，不用改 =====
# 26 个小写字母：ALPHA[p] 是第 p 个（从 0 数）
ALPHA = "abcdefghijklmnopqrstuvwxyz"

# 每个字母的分数（第 3 关用）：拼音里越常见，分越高。WEIGHTS[p] 是第 p 个字母的分数
WEIGHTS = [9, 5, 4, 6, 8, 3, 6, 7, 9, 4, 3, 5, 6, 8, 8, 3, 3, 5, 6, 6, 7, 0, 4, 5, 6, 5]


# ===== 老师写好的：前几关的参考答案，不用改 =====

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


# ===== 第 3 关：你来写 =====
# 把下面函数里的 return 换成你的代码。现在的 return 只是占位，测试会不通过。

def count_letters(text):
    # 给它：一句话 text
    # 还给你：里面有几个小写字母（空格、标点、数字、大写字母都不算）
    # 例子：count_letters("ni hao") 还 5
    #       count_letters("123 go") 还 2
    #       count_letters("") 还 0
    return 0


def score(text):
    # 给它：一句话 text
    # 还给你：每个小写字母的分数加起来。第 p 个字母的分数是 WEIGHTS[p]；不是小写字母，不得分
    # 例子：score("a") 还 9
    #       score("ai") 还 18（9 + 9）
    #       score("ni hao") 还 41（8 + 9 + 7 + 9 + 8）
    return 0


def best_key(text):
    # 给它：加密过的一句话 text（不知道钥匙）
    # 还给你：最可能的钥匙（0 到 25）：用哪把钥匙 decrypt 出来，score 最高，就是哪把
    # 一样高分的，留最小的那把
    # 提示：像第 9 课找最大值：先让 best 是 0，钥匙 1 到 25 都试，解出来的分比 best 解出来的高，就换成这把
    # 例子：best_key("zr phq plqj wldq tx jrqj bxdq zdq") 还 3
    #       best_key("ni hao") 还 0（没加密，钥匙 0 解出来分最高）
    #       best_key("123 !") 还 0（没有字母，每把钥匙一样高分，留最小的）
    return 0
