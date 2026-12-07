# 仓库小帮手 —— 第 1 到 8 关的参考答案（老师用，不要发给学生）


# ===== 老师写好的，不用改 =====
# 第 7 关 __str__ 要拼的几段中文：直接用这几个名字，不用自己打中文
NOT_YET = "：还没过"
BEST_WORD = "：最好 "
STEPS_WORD = " 步"


# ===== 参考答案 =====

def count_cols(lines):
    # 给它：关卡 lines（字符串列表，一个字符串是一行）
    # 还给你：关卡有几列，也就是最长的一行有几个字符
    # 例子：count_cols(["#####", "#@$.#", "#####"]) 还 5
    #       count_cols(["###", "#@ ##", "####"]) 还 5（最长的一行在中间）
    cols = 0
    for line in lines:
        if len(line) > cols:
            cols = len(line)
    return cols


def blank_game(lines):
    # 给它：关卡 lines
    # 还给你：一盘空的游戏（字典）："rows" 是行数，"cols" 用 count_cols 算；"ground" 每格 ' '，"boxes" 每格 False，都是 rows 行 cols 列
    # "player" 是 [0, 0]，"steps" 是 0，"moves" 是 ""，"level" 就是 lines
    # 怎么造 rows 行 cols 列：每一行先造一个空列表，append 好 cols 格，再把这一行 append 进去
    # 注意：不要写 [[' '] * cols] * rows。那样每一行都是同一个列表，改一格，整列都跟着变（第 20 课小测“同一排装两次”）
    # 例子：blank_game(["#####", "#@$.#", "#####"])["cols"] 还 5
    cols = count_cols(lines)
    game = {"rows": len(lines), "cols": cols, "ground": [], "boxes": [],
            "player": [0, 0], "steps": 0, "moves": "", "level": lines}
    for r in range(len(lines)):
        ground_row = []
        boxes_row = []
        for c in range(cols):
            ground_row.append(' ')
            boxes_row.append(False)
        game["ground"].append(ground_row)
        game["boxes"].append(boxes_row)
    return game


def read_cell(game, r, c, ch):
    # 给它：一盘游戏 game，关卡里第 r 行第 c 列的字符 ch
    # 还给你：记好这一格的 game：'#' 记墙，'.' 记目标，'$' 记箱子，'@' 记人
    # '*' 是箱子在目标上：地面记目标，箱子记 True；'+' 是人在目标上：地面记目标，人记到这里
    # 例子：read_cell(game, 2, 3, '$') 以后，game["boxes"][2][3] 是 True
    #       read_cell(game, 2, 1, '+') 以后，game["player"] 是 [2, 1]，game["ground"][2][1] 是 '.'
    if ch == '#':
        game["ground"][r][c] = '#'
    if ch == '.' or ch == '*' or ch == '+':
        game["ground"][r][c] = '.'
    if ch == '$' or ch == '*':
        game["boxes"][r][c] = True
    if ch == '@' or ch == '+':
        game["player"] = [r, c]
    return game


def new_game(lines):
    # 给它：关卡 lines
    # 还给你：开局的一盘游戏：先用 blank_game 造一盘空的，再把每一格交给 read_cell
    # 提示：两层循环，外层 r 走每一行，里层 c 走这一行的每个字符；每行长短可能不一样，里层用 len(lines[r])
    # 例子：new_game(["#####", "#@$.#", "#####"])["player"] 还 [1, 1]
    game = blank_game(lines)
    for r in range(len(lines)):
        for c in range(len(lines[r])):
            game = read_cell(game, r, c, lines[r][c])
    return game


def cell(game, r, c):
    # 给它：一盘游戏 game，第 r 行第 c 列
    # 还给你：这一格画出来的字符：人 '@'、箱子 '$'，没有人和箱子就是地面 '#'、'.'、' '
    # 人站在目标上画 '+'，箱子在目标上画 '*'；地图外面（r、c 不在范围里）算空地 ' '
    # 例子：关卡 ["#####", "#@$.#", "#####"] 开局，cell(game, 1, 1) 还 '@'，cell(game, 1, 2) 还 '$'
    #       cell(game, -1, 0) 还 ' '（地图外面）
    if r < 0 or r >= game["rows"] or c < 0 or c >= game["cols"]:
        return ' '
    g = game["ground"][r][c]
    if game["player"][0] == r and game["player"][1] == c:
        if g == '.':
            return '+'
        return '@'
    if game["boxes"][r][c]:
        if g == '.':
            return '*'
        return '$'
    return g


def board_lines(game):
    # 给它：一盘游戏 game
    # 还给你：整张地图画出来的样子：字符串列表，一行一个字符串，每行都是 game["cols"] 个字符
    # 例子：开局画出来就是关卡本身；短的行后面补空格
    lines = []
    for r in range(game["rows"]):
        row = ""
        for c in range(game["cols"]):
            row = row + cell(game, r, c)
        lines.append(row)
    return lines


def step_row(d):
    # 给它：方向 d：'U' 上、'D' 下、'L' 左、'R' 右
    # 还给你：往这个方向走一步，行号变多少：'U' 是 -1，'D' 是 1，别的都是 0
    # 例子：step_row('U') 还 -1，step_row('L') 还 0
    if d == 'U':
        return -1
    if d == 'D':
        return 1
    return 0


def step_col(d):
    # 给它：方向 d
    # 还给你：往这个方向走一步，列号变多少：'L' 是 -1，'R' 是 1，别的都是 0
    # 例子：step_col('R') 还 1，step_col('U') 还 0
    if d == 'L':
        return -1
    if d == 'R':
        return 1
    return 0


def is_free(game, r, c):
    # 给它：一盘游戏 game，第 r 行第 c 列
    # 还给你：这一格能不能站人、放箱子：在地图里、不是墙、没有箱子，就是 True
    # 人自己站的格子也算能站；目标格也能站
    # 例子：关卡 A 开局，is_free(game, 1, 1) 还 True，is_free(game, 0, 0) 还 False（墙）
    if r < 0 or r >= game["rows"] or c < 0 or c >= game["cols"]:
        return False
    return game["ground"][r][c] != '#' and not game["boxes"][r][c]


def move(game, d):
    # 给它：一盘游戏 game，方向 d
    # 还给你：走完这一步的 game。按顺序查：
    #   1. 不认识的方向：走不成
    #   2. 前面是墙或地图外面：走不成
    #   3. 前面是箱子：箱子再往前一格能站，就把箱子推过去，人跟上；不能站，走不成
    #   4. 走成了：人挪过去，game["steps"] 加 1，game["moves"] 后面加上 d
    # 走不成就原样交回，什么都不变
    # 提示：用 step_row、step_col 算出要去的格子；用 cell 看那里是不是箱子（'$' 或 '*'），用 is_free 看能不能站
    # 例子：关卡 A 开局人在 (3, 3)，game = move(game, 'U') 以后，人在 (2, 3)，箱子被推到 (1, 3)
    dr = step_row(d)
    dc = step_col(d)
    if dr == 0 and dc == 0:
        return game
    r = game["player"][0] + dr
    c = game["player"][1] + dc
    if cell(game, r, c) == '$' or cell(game, r, c) == '*':
        if not is_free(game, r + dr, c + dc):
            return game
        game["boxes"][r][c] = False
        game["boxes"][r + dr][c + dc] = True
    elif not is_free(game, r, c):
        return game
    game["player"] = [r, c]
    game["steps"] = game["steps"] + 1
    game["moves"] = game["moves"] + d
    return game


def boxes_left(game):
    # 给它：一盘游戏 game
    # 还给你：还有几个目标上没有箱子
    # 例子：关卡 ["#####", "#@$.#", "#####"] 开局还 1；往右推一步以后还 0
    n = 0
    for r in range(game["rows"]):
        for c in range(game["cols"]):
            if game["ground"][r][c] == '.' and not game["boxes"][r][c]:
                n = n + 1
    return n


def is_won(game):
    # 给它：一盘游戏 game
    # 还给你：过关了没有：每个目标上都有箱子就是 True
    # 例子：关卡 ["######", "#@*  #", "######"] 开局就是 True（箱子一开始就在目标上）
    return boxes_left(game) == 0


def undo(game):
    # 给它：一盘游戏 game
    # 还给你：撤销最后一步以后的一盘游戏；一步都没走过，就原样交回
    # 提示：用 new_game(game["level"]) 重新开局，再用 move 把 game["moves"] 里除了最后一个的方向走一遍
    # 例子：走了 "LD" 再 undo，交回的一盘只走了 "L"，步数是 1
    moves = game["moves"]
    if moves == "":
        return game
    fresh = new_game(game["level"])
    for i in range(len(moves) - 1):
        fresh = move(fresh, moves[i])
    return fresh


def restart(game):
    # 给它：一盘游戏 game
    # 还给你：这一关重新开局的一盘游戏
    # 例子：走了几步再 restart，画出来和开局一样，步数是 0
    return new_game(game["level"])


def load_level(name, k):
    # 给它：关卡文件的名字 name，第几关 k（从 1 数）
    # 还给你：第 k 关的地图，字符串列表；没有这个文件、没有第 k 关，都交回 []
    # 关和关之间是空行，空几行都只算隔开；分号开头的一行是名字，不收
    # 提示：用一个变量 n 数读到了第几关，一个变量 inside 记现在在不在一关里面
    # 例子：test_levels.txt 的第 1 关是 ["#####", "#@$.#", "#####"]
    lines = []
    n = 0
    inside = False
    try:
        with open(name, encoding="utf-8") as f:
            for line in f:
                line = line.replace("\n", "")
                if line == "":
                    inside = False
                else:
                    if not inside:
                        n = n + 1
                        inside = True
                    if n == k and line[0] != ';':
                        lines.append(line)
    except FileNotFoundError:
        return []
    return lines


def count_levels(name):
    # 给它：关卡文件的名字 name
    # 还给你：文件里一共几关；没有这个文件就是 0
    # 提示：自己读一遍文件数段数，不要一关一关调用 load_level
    # 例子：test_levels.txt 一共 3 关
    n = 0
    inside = False
    try:
        with open(name, encoding="utf-8") as f:
            for line in f:
                if line.replace("\n", "") == "":
                    inside = False
                elif not inside:
                    n = n + 1
                    inside = True
    except FileNotFoundError:
        return 0
    return n


class Level:
    # 一关：名字、地图、最好成绩（最少几步，0 是还没过）。成绩要守规矩，外面只用方法
    def __init__(self, title, lines):
        # 给它：这一关的名字 title，地图 lines
        # 还给你：一个新的 Level 对象：记下名字和地图，最好成绩 best 从 0 开始
        # 例子：Level("小试身手", ["#####", "#@$.#", "#####"])
        self.title = title
        self.lines = lines
        self.best = 0

    def get_title(self):
        # 给它：（只有 self）
        # 还给你：这一关的名字
        # 例子：Level("小试身手", …).get_title() 还 "小试身手"
        return self.title

    def get_map(self):
        # 给它：（只有 self）
        # 还给你：这一关的地图（字符串列表）
        # 例子：造的时候给的是什么地图，就交回什么
        return self.lines

    def get_best(self):
        # 给它：（只有 self）
        # 还给你：最好成绩，最少几步；还没过是 0
        # 例子：刚造好的 Level，get_best() 还 0
        return self.best

    def set_best(self, steps):
        # 给它：这次过关用了几步 steps
        # 还给你：不交回东西；只记更好的成绩：steps 大于 0，而且还没过（best 是 0）或者比原来的少，才改 best
        # 例子：先 set_best(12)，再 set_best(15)，get_best() 还是 12；再 set_best(9)，变成 9
        #       set_best(0)、set_best(-3) 都不改
        if steps > 0 and (self.best == 0 or steps < self.best):
            self.best = steps

    def __str__(self):
        # 给它：（只有 self）
        # 还给你：一句介绍：还没过是 名字 + NOT_YET；过了是 名字 + BEST_WORD + 步数 + STEPS_WORD
        # NOT_YET、BEST_WORD、STEPS_WORD 是文件最上面老师给的，直接用
        # 步数是整数，要先用 str(...) 变成字符串才能拼：str(12) 是 "12"
        # 例子：还没过时 str(level) 是 "小试身手：还没过"；最好 12 步时是 "小试身手：最好 12 步"
        if self.best == 0:
            return self.title + NOT_YET
        return self.title + BEST_WORD + str(self.best) + STEPS_WORD

    def start(self):
        # 给它：（只有 self）
        # 还给你：用这一关的地图开局的一盘游戏（前段的字典）：调用 new_game
        # 例子：level.start() 每次都是新的一盘，步数是 0
        return new_game(self.lines)


def load_title(name, k):
    # 给它：关卡文件的名字 name，第几关 k
    # 还给你：第 k 关的名字：那一段里分号开头的一行，去掉分号；没有名字就交回 ""
    # 去掉分号用切片（第 12 课）：line[1:] 是从第 1 个字符一直到最后
    # 例子：test_levels.txt 第 1 关的名字是 "第一关"，第 2 关没有名字，交回 ""
    n = 0
    inside = False
    title = ""
    with open(name, encoding="utf-8") as f:
        for line in f:
            line = line.replace("\n", "")
            if line == "":
                inside = False
            else:
                if not inside:
                    n = n + 1
                    inside = True
                if n == k and line[0] == ';':
                    title = line[1:]
    return title


def load_pack(name):
    # 给它：关卡文件的名字 name
    # 还给你：一排 Level（列表），第几个就是第几关
    # 提示：用 count_levels 知道一共几关，用 load_title、load_level 拿到每关的名字和地图
    # 例子：load_pack("test_levels.txt") 有 3 个，第 1 个的 get_title() 是 "第一关"
    pack = []
    for k in range(1, count_levels(name) + 1):
        pack.append(Level(load_title(name, k), load_level(name, k)))
    return pack


def save_best(name, pack):
    # 给它：存档文件的名字 name，一排 Level
    # 还给你：不交回东西；把每关的最好成绩写进文件，一关一行（还没过就写 0）
    # 例子：三关成绩是 12、0、30，文件就是三行：12、0、30
    with open(name, "w") as f:
        for level in pack:
            f.write(str(level.get_best()) + "\n")


def load_best(name, pack):
    # 给它：存档文件的名字 name，一排 Level
    # 还给你：不交回东西；把存着的成绩读回来，第 i 行交给第 i 个 Level 的 set_best；没有存档就什么都不变
    # 例子：存档是 12、0、30，读回来以后第 1 关 get_best() 是 12，第 2 关还是 0
    try:
        with open(name) as f:
            i = 0
            for line in f:
                if i < len(pack):
                    pack[i].set_best(int(line))
                i = i + 1
    except FileNotFoundError:
        return
