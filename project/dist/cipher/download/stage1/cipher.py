# 密码小队 —— 第 1 关：字母和数字
# 你只改最下面“第 1 关：你来写”里的函数。
# 函数名和参数不能改：老师的测试按这些名字检查。
# 写完运行 test_stage1.py 检查；全部通过再运行 play.py 玩。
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


# ===== 第 1 关：你来写 =====
# 把下面函数里的 return 换成你的代码。现在的 return 只是占位，测试会不通过。

def letter_pos(ch):
    # 给它：一个字符 ch
    # 还给你：ch 是第几个小写字母（a 是 0，b 是 1，……，z 是 25）；不是小写字母，就还 -1
    # 提示：用 for 循环把 ALPHA 的 26 个字母一个一个和 ch 比，一样就记下是第几个
    # 例子：letter_pos('c') 还 2
    #       letter_pos('z') 还 25
    #       letter_pos(' ') 还 -1（空格不是字母）
    #       letter_pos('A') 还 -1（只认小写字母）
    return -1


def letter_at(p):
    # 给它：一个整数 p，可以比 25 大，也可以是负数
    # 还给你：第 p 个小写字母，转圈算：26 又是 a，27 是 b；-1 往回退一个，是 z
    # 提示：p % 26 一定在 0 到 25 之间（负数也是）
    # 例子：letter_at(2) 还 'c'
    #       letter_at(27) 还 'b'（转了一圈）
    #       letter_at(-1) 还 'z'（往回退一个）
    return 'a'


def shift_letter(ch, k):
    # 给它：一个字符 ch，钥匙 k（整数，可以是负数）
    # 还给你：ch 往后移 k 个以后的字母（k 是负数就往前移），过了 z 从 a 接着数
    # ch 不是小写字母（空格、标点、数字、大写字母），原样交回
    # 提示：用上面写好的 letter_pos 和 letter_at
    # 例子：shift_letter('a', 3) 还 'd'
    #       shift_letter('x', 3) 还 'a'（过了 z 从 a 接着数）
    #       shift_letter('d', -3) 还 'a'（往前移）
    #       shift_letter('!', 5) 还 '!'（不是字母，不移）
    return ch
