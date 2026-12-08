# 密码小队 —— 老师的文字版前端（第 @STAGE@ 关）。学生不用改，也不用看懂。
# 先运行 test_stage@STAGE@.py，全部通过以后再运行这个文件。关卡越往后，这里能玩的就越多：
#   第 1 关：看密码转盘（shift_letter）            第 2 关：加密、解密一句话（encrypt、decrypt）
#   第 3 关：破解老师的密信，列出 26 把钥匙的分数    第 4 关：破解时给出破解报告（crack）
#   第 5 关：用口令加密、解密，打开最后一封信
# 怎么用：看菜单输入数字再按回车，q 退出。

import sys
import traceback

import cipher

for stream in (sys.stdout, sys.stderr):  # 有的电脑的控制台显示不了中文，换成 UTF-8；学生不用管
    try:
        "中文".encode(stream.encoding or "ascii")
    except (LookupError, UnicodeEncodeError):
        stream.reconfigure(encoding="utf-8")

STAGE = @STAGE@
HINT = "先让 test_stage@STAGE@.py 全部通过。"

# 老师的密信：前四封各用一把钥匙，钥匙不告诉学生；最后一封用了口令，口令藏在第 4 封里。
# 想换成自己的密信：用自己写好的 encrypt、encrypt_word 生成，再贴在这里
LETTERS = [
    "kxdq blqj mld ux pl pd aldr gxl",
    "xtyr etly qlyr ifp klt nlz nslyr ut sp",
    "fc qo wuha tuc dcui mbc bio gcuh xy aoc tc fc",
    "gbp ovb fp mlun epu kl rvb spun zop epun epun",
    "dwam uq ao jma cxv pnbvt rb yhgk jh xbv ja",
]


class Trouble(Exception):
    # 你的函数出错了
    pass


def call(function, *args):
    # 调用你写的函数；出错时说出是 cipher.py 的哪一行，回到菜单，不让整个程序停下
    try:
        return function(*args)
    except Exception as e:
        where = function.__name__
        for frame in traceback.extract_tb(e.__traceback__):
            if frame.filename.endswith("cipher.py"):
                where = "cipher.py 第 " + str(frame.lineno) + " 行：" + (frame.line or "")
        raise Trouble(where + "（" + type(e).__name__ + ": " + str(e) + "）")


def ask(prompt):
    try:
        return input(prompt)
    except EOFError:
        return "q"


def ask_key():
    while True:
        text = ask("钥匙（一个整数，比如 3）：").strip()
        if text == "q":
            return None
        try:
            return int(text)
        except ValueError:
            print("要输入整数。")


def wheel():
    k = ask_key()
    if k is None:
        return
    top = ""
    bottom = ""
    for p in range(26):
        ch = call(cipher.letter_at, p)
        top = top + ch + " "
        bottom = bottom + call(cipher.shift_letter, ch, k) + " "
    print("原来：" + top)
    print("变成：" + bottom)


def lock(how):
    k = ask_key()
    if k is None:
        return
    text = ask("一句话（小写拼音，比如 ni hao）：")
    if how == "加密":
        print("加密以后：" + call(cipher.encrypt, text, k))
    else:
        print("解密以后：" + call(cipher.decrypt, text, k))


def crack_one():
    for i in range(len(LETTERS)):
        print("  第 %d 封：%s" % (i + 1, LETTERS[i]))
    choice = ask("破解第几封：").strip()
    if not choice.isdigit() or not 1 <= int(choice) <= len(LETTERS):
        print("没有这一封。")
        return
    i = int(choice)
    text = LETTERS[i - 1]
    if i == len(LETTERS):
        if STAGE >= 5:
            print("这一封用的是口令，一把钥匙解不开。口令藏在第 4 封信里，用菜单 5 解。")
        else:
            print("这一封用的是口令，一把钥匙解不开，到第 5 关再拆。")
        return
    if STAGE >= 4:
        r = call(cipher.crack, text)
        if type(r) != dict or "key" not in r or "plain" not in r or "score" not in r:
            raise Trouble("crack 交回的不是破解报告（字典里要有 key、plain、score）：" + repr(r))
        print("破解报告：钥匙 %s，%s 分" % (r["key"], r["score"]))
        print("  " + str(r["plain"]))
        return
    best = call(cipher.best_key, text)
    for k in range(26):
        plain = call(cipher.decrypt, text, k)
        mark = "  <- 分最高" if k == best else ""
        print("  钥匙 %2d  %3s 分  %s%s" % (k, call(cipher.score, plain), plain, mark))
    print("最像真话的：钥匙 %s" % best)


def word_lock():
    how = ask("1 用口令加密  2 用口令解密：").strip()
    typed = ask("口令（小写字母，比如 mima）：")
    # 只留字母，大写当小写：打成 "xing xing" 或 "XingXing"，用的都是 xingxing
    word = ""
    for ch in typed.lower():
        if "a" <= ch <= "z":
            word = word + ch
    if word != typed:
        print("口令只算字母，用的是：" + word)
    text = ask("一句话：")
    if how == "1":
        got = call(cipher.encrypt_word, text, word)
        print("加密以后：" + got)
    elif how == "2":
        got = call(cipher.decrypt_word, text, word)
        print("解密以后：" + got)
        if text == LETTERS[-1] and got != text:
            print("（这是老师的最后一封信，解出来像话吗？）")
    else:
        print("要输入 1 或 2。")
        return
    moved = False  # 口令里有不是 a 的字母、句子里有字母，就该有字母变了
    for ch in word:
        if ch != "a":
            moved = True
    letters = False
    for c in text:
        if "a" <= c <= "z":
            letters = True
    if moved and letters and got == text:
        print("怎么一个字母都没变？" + HINT)


MENU = [
    (1, "1", "看密码转盘", wheel),
    (2, "2", "加密一句话", lambda: lock("加密")),
    (2, "3", "解密一句话", lambda: lock("解密")),
    (3, "4", "破解老师的密信", crack_one),
    (5, "5", "用口令加密、解密", word_lock),
]


def main():
    print("== 密码小队 ==（第 %d 关）" % STAGE)
    while True:
        print()
        for need, key, name, run in MENU:
            if STAGE >= need:
                print("  %s %s" % (key, name))
        print("  q 退出")
        choice = ask("选哪个：").strip()
        if choice == "q":
            print("再见！")
            return
        found = False
        for need, key, name, run in MENU:
            if STAGE >= need and choice == key:
                found = True
                try:
                    run()
                except Trouble as e:
                    print("出错了：" + str(e))
                    print(HINT)
        if not found:
            print("菜单里没有这一项。")


main()
