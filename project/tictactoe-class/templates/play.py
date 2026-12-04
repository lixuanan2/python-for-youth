# 井字棋·类版 —— 老师的文字版前端（第 @STAGE@ 关）。学生不用改，也不用看懂。
# 先运行 test_stage@STAGE@.py，全部通过以后再运行这个文件。
# 关卡越往后，这里能玩的就越多：
#   第 1 关：试试 get_cell、can_put
#   第 2 关：两个人随便下（还不会判断输赢）
#   第 3 关：两个人对战，能判断输赢
#   第 4 关：用你的 turn、is_full 管轮流和平局；棋盘下面打出你的 __str__
#   第 5 关：可以和电脑下
# 这个文件只用 Board 的方法，不直接碰 cells。

import sys

from tictactoe import Board

for stream in (sys.stdout, sys.stderr):  # 有的电脑的控制台显示不了中文，换成 UTF-8；学生不用管
    try:
        "中文".encode(stream.encoding or "ascii")
    except (LookupError, UnicodeEncodeError):
        stream.reconfigure(encoding="utf-8")

STAGE = @STAGE@


def read_line(prompt):
    # 读一行；没有输入了就当作 q
    try:
        return input(prompt).strip()
    except EOFError:
        return "q"


def show(b):
    # 老师画的棋盘：用你的 get_cell 一格一格看，空格显示编号
    for r in range(3):
        cells = []
        for c in range(3):
            i = r * 3 + c
            if b.get_cell(i) == '.':
                cells.append(str(i))
            else:
                cells.append(b.get_cell(i))
        print(" " + " | ".join(cells))
        if r < 2:
            print("---+---+---")
    if STAGE >= 4:  # 第 4 关起，再打出你写的 __str__（第 4 关以前它还没写）
        print("你写的 __str__ 交回：")
        print(b)
    print()


def ask(b, who):
    # 问人下哪一格；输入 q 退出，返回 -1
    while True:
        s = read_line(who + " 下哪一格（0-8，q 退出）：")
        if s == "q":
            return -1
        if s.isdigit() and b.can_put(int(s)):
            return int(s)
        print("这一格不能下，换一格。")


def stage1():
    b = Board("X...O....")
    show(b)
    print("第 1 关：输入格子编号，看看你的 get_cell 和 can_put 怎么说。输入 q 退出。")
    while True:
        s = read_line("格子编号：")
        if s == "q":
            return
        try:
            n = int(s)
        except ValueError:
            print("请输入一个整数。")
            continue
        print("b.get_cell(" + str(n) + ") 还 " + repr(b.get_cell(n)) + "，b.can_put(" + str(n) + ") 还", b.can_put(n))


def one_game(computer):
    # computer 是电脑下的那一方 'X' 或 'O'；'.' 表示两个人对战
    # 返回赢家 'X'、'O'，平局 '.'，中途退出 'q'
    b = Board(".........")
    moves = 0
    who = 'X'
    while True:
        show(b)
        if STAGE >= 4:
            who = b.turn()
        if who == computer:
            i = b.computer_move()
            if not b.can_put(i):
                print("computer_move 还了", i, "，这一格不能下。先让 test_stage5.py 全部通过。")
                return 'q'
            print("电脑下在", i)
        else:
            i = ask(b, who)
            if i == -1:
                return 'q'
        if not b.put(i, who):
            print("put 没有下成。先让 test_stage2.py 全部通过。")
            return 'q'
        moves = moves + 1
        if STAGE >= 3 and b.winner() != '.':
            show(b)
            return b.winner()
        if STAGE >= 4:
            full = b.is_full()
        else:
            full = moves == 9
        if full:
            show(b)
            return '.'
        if STAGE < 4:
            if who == 'X':
                who = 'O'
            else:
                who = 'X'


def main():
    if STAGE == 1:
        stage1()
        return
    if STAGE == 2:
        print("第 2 关：两个人轮流下，还不会判断输赢（第 3 关做完就会了）。")
    computer = '.'
    if STAGE >= 5:
        s = read_line("1 = 两个人下，2 = 你先下（X）和电脑下，3 = 电脑先下：")
        if s == "2":
            computer = 'O'
        if s == "3":
            computer = 'X'
    score = {'X': 0, 'O': 0, '.': 0}
    again = True
    while again:
        result = one_game(computer)
        if result == 'q':
            again = False
        else:
            if STAGE == 2:
                print("下满了。")
            elif result == '.':
                print("平局！")
            else:
                print(result, "赢了！")
            score[result] = score[result] + 1
            print("比分：X", score['X'], "  O", score['O'], "  平局", score['.'])
            again = read_line("再来一局？（y/n）：") == "y"
    print("再见！")


main()
