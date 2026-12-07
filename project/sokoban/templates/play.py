# 仓库小帮手 —— 老师的文字版前端（第 @STAGE@ 关）。学生不用改，也不用看懂。
# 先运行 test_stage@STAGE@.py，全部通过以后再运行这个文件。关卡越往后，这里能玩的就越多：
#   第 1 关：看你的 new_game 读出来的地图          第 2 关：地图由你的 cell 画，打出 board_lines
#   第 3 关：w a s d 走，推箱子（move）           第 4 关：过关由你的 is_won 说了算
#   第 5 关：u 撤销、r 重来，就是完整的游戏了      第 6 关：关卡从 levels.txt 读
#   第 7 关：每关的名字和最好成绩（Level）         第 8 关：成绩存进 best.txt，下次还在
# 怎么玩：输入一串字母再按回车，一个字母一步。n 下一关，p 上一关，q 退出。

import os
import sys

import sokoban

for stream in (sys.stdout, sys.stderr):  # 有的电脑的控制台显示不了中文，换成 UTF-8；学生不用管
    try:
        "中文".encode(stream.encoding or "ascii")
    except (LookupError, UnicodeEncodeError):
        stream.reconfigure(encoding="utf-8")

os.chdir(os.path.dirname(os.path.abspath(__file__)))  # 在这个文件所在的文件夹里找 levels.txt、best.txt；学生不用管

STAGE = @STAGE@
HINT = "先让 test_stage@STAGE@.py 全部通过。"
LEVEL_FILE = "levels.txt"
BEST_FILE = "best.txt"
KEYS = {"w": "U", "s": "D", "a": "L", "d": "R"}
# 一格画成两个字符，看着更像方块。老师换图形前端时，只换这张表
TILES = {"#": "##", " ": "  ", ".": "<>", "$": "[]", "*": "{}", "@": "@@", "+": "@>"}

# 第 6 关以前，关卡写在这里（和 levels.txt 里的一样）
BUILT_IN = [
    ("小试身手", ["########",
              "#@  $ .#",
              "########"]),
    ("拐个弯", ["#######",
             "#@    #",
             "#  $  #",
             "### # #",
             "  #  .#",
             "  #####"]),
    ("三只箱子", ["########",
              "# .  . #",
              "# $##$ #",
              "#  @   #",
              "## $ ###",
              " # .  #",
              " ######"]),
    ("两头跑", ["########",
             "#  .   #",
             "# $##$ #",
             "#@  .  #",
             "########"]),
    ("绕远路", ["  #####",
             "###   #",
             "#  $# ##",
             "# #  . #",
             "#  $ # #",
             "##.@   #",
             " #######"]),
    ("大仓库", [" #######",
             " #  .  #",
             "##$# $ ##",
             "#  @  . #",
             "# $##.# #",
             "#.   $  #",
             "#########"]),
]


def read_line(prompt):
    # 读一行；没有输入了就当作 q
    try:
        return input(prompt).strip().lower()
    except EOFError:
        return "q"


def file_titles():
    # 第 7 关还没有 load_title：前端自己从 levels.txt 里找每关的名字
    heads = []
    fresh = True
    with open(LEVEL_FILE, encoding="utf-8") as f:
        for text in f:
            text = text.rstrip("\n")
            if text.strip() == "":
                fresh = True
            elif fresh:
                heads.append(text[1:] if text.startswith(";") else "第 %d 关" % (len(heads) + 1))
                fresh = False
    return heads


class Levels:
    # 前端自己的小帮手：不管学生做到第几关，都用同样的办法问“一共几关、第 k 关叫什么、怎么开局”
    def __init__(self):
        self.pack = []
        if STAGE >= 8:
            self.pack = sokoban.load_pack(LEVEL_FILE)
            sokoban.load_best(BEST_FILE, self.pack)
        elif STAGE == 7:
            names = file_titles()
            self.pack = [sokoban.Level(names[k], sokoban.load_level(LEVEL_FILE, k + 1)) for k in range(len(names))]

    def total(self):
        if STAGE >= 7:
            return len(self.pack)
        if STAGE == 6:
            return sokoban.count_levels(LEVEL_FILE)
        return len(BUILT_IN)

    def title(self, k):
        if STAGE >= 7:
            return str(self.pack[k - 1])
        if STAGE == 6:
            return "第 %d 关" % k
        return BUILT_IN[k - 1][0]

    def start(self, k):
        if STAGE >= 7:
            return self.pack[k - 1].start()
        if STAGE == 6:
            return sokoban.new_game(sokoban.load_level(LEVEL_FILE, k))
        return sokoban.new_game(BUILT_IN[k - 1][1])

    def won(self, k, steps):
        if STAGE >= 7:
            self.pack[k - 1].set_best(steps)
        if STAGE >= 8:
            sokoban.save_best(BEST_FILE, self.pack)
            print("成绩记下了：", self.pack[k - 1], sep="")
        elif STAGE == 7:
            print("这次打开以后的最好成绩：", self.pack[k - 1], sep="")


def look(game, y, x):
    # 一格画成什么字符。第 2 关起用你的 cell；第 1 关还没有 cell，前端自己看字典
    if STAGE >= 2:
        return sokoban.cell(game, y, x)
    if game["player"] == [y, x]:
        return "@"
    if game["boxes"][y][x]:
        return "$" if game["ground"][y][x] != "." else "*"
    return game["ground"][y][x]


def left(game):
    # 还差几个箱子。第 4 关起用你的 boxes_left；以前前端自己数画出来的 '$'
    if STAGE >= 4:
        return sokoban.boxes_left(game)
    count = 0
    for y in range(game["rows"]):
        for x in range(game["cols"]):
            if look(game, y, x) == "$":
                count = count + 1
    return count


def won(game):
    if STAGE >= 4:
        return sokoban.is_won(game)
    return left(game) == 0


def show(game, levels, k):
    print()
    for y in range(game["rows"]):
        print("  " + "".join(TILES.get(look(game, y, x), "??") for x in range(game["cols"])))
    print("第 %d/%d 关 %s   走了 %d 步   还差 %d 个箱子" % (k, levels.total(), levels.title(k), game["steps"], left(game)))
    if STAGE == 1:
        print("你的 new_game 读出来：%d 行 %d 列，人在第 %d 行第 %d 列" % (game["rows"], game["cols"], game["player"][0], game["player"][1]))
    if STAGE == 2:
        print("你的 board_lines 交回：")
        for text in sokoban.board_lines(game):
            print("  |" + text + "|")
    print("## 墙  <> 目标  [] 箱子  {} 箱子在目标上  @@ 你")


def main():
    levels = Levels()
    if levels.total() == 0:
        if STAGE >= 6 and os.path.isfile(LEVEL_FILE):
            print("读不出关卡：你的函数交回的是空的。" + HINT)
        else:
            print("找不到关卡：", LEVEL_FILE, "要和 play.py 放在同一个文件夹。")
        return
    for i in range(1, levels.total() + 1):
        if STAGE >= 4 and sokoban.boxes_left(levels.start(i)) == 0:
            print("第", i, "关一开局就过关了：要有目标 '.'，目标上不能已经都有箱子。先改好", LEVEL_FILE, "再玩。")
            return
    k = 1
    game = levels.start(k)
    show(game, levels, k)
    keys = "n、p 换关，q 退出" if STAGE < 3 else "w a s d 走，" + ("u 撤销，r 重来，" if STAGE >= 5 else "") + "n/p 换关，q 退出"
    while True:
        line = read_line(keys + "：")
        for ch in line:
            if ch in KEYS and STAGE >= 3:
                game = sokoban.move(game, KEYS[ch])
            elif ch == "u" and STAGE >= 5:
                game = sokoban.undo(game)
            elif ch == "r" and STAGE >= 5:
                game = sokoban.restart(game)
            elif ch == "q":
                print("再见！")
                return
            elif ch == "n" or ch == "p":
                if ch == "n" and k < levels.total():
                    k = k + 1
                if ch == "p" and k > 1:
                    k = k - 1
                game = levels.start(k)
            if STAGE >= 3 and won(game):
                show(game, levels, k)
                print("第 %d 关过关！一共走了 %d 步：%s" % (k, game["steps"], game["moves"]))
                levels.won(k, game["steps"])
                if k == levels.total():
                    print("全部 %d 关都过了，太厉害了！" % levels.total())
                    return
                k = k + 1
                game = levels.start(k)
                break
        show(game, levels, k)


main()
