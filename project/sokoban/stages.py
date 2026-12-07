# 仓库小帮手（推箱子类）：每一关的函数、说明、占位、参考答案、测试、引导文档内容。
# project/tools/build.py 读这个文件，生成发给学生的关卡文件夹、老师的参考答案和课件里的规格页。
# 改内容只改这里（和 slides.html、templates/），再运行 build.py。格式和井字棋一样，测试用“几步再查一样”的写法
# （见 tools/stagefiles.py 的 “tests in steps”），同一张表生成 Python 和 C++ 的测试；C++ 的字段留给 C++ 课填。
#
# 老师 2026-12-07 定：名字“仓库小帮手”；第 1–5 关学完第 20 课做，第 6 关学完第 30 课，第 7、8 关学完第 33 课；
# 撤销以后步数退回去；后段用 Level 类加关卡名字和最好成绩；前端做网页版。设计稿在 project-research/sokoban/design.md。
#
# 前段（第 1–6 关）不用类：一盘游戏是一个字典 game，函数“交进来一盘，改好了交回去”：game = move(game, 'U')。
# 后段（第 7、8 关）用类 Level 记每一关的名字和最好成绩，存进文件。


# ---------------------------------------------------------------- 测试用的小地图和写测试的小帮手

TEST_LEVELS = {
    "A": ["#######",
          "#     #",
          "#  $  #",
          "#  @  #",
          "#  $. #",
          "#  $# #",
          "#######"],
    "B": ["######",
          "#+*. #",
          "# $  #",
          "######"],
    "C": ["####",
          "#@ ###",
          "#  $.#",
          "######"],
    "D": ["###",
          "#@ ##",
          "# $.#",
          "####"],
    "E": ["#####",
          "#   #",
          "#@$.#",
          "#####"],
    "W": ["#####",
          "#@$.#",
          "#####"],
    "S": ["######",
          "#@*  #",
          "######"],
}
TEST_FILE = "test_levels.txt"  # 第 6、8 关的测试读它；内容在 templates/test_levels.txt
F1 = ["#####", "#@$.#", "#####"]
F2 = ["######", "#@ $.#", "#    #", "######"]
F3 = ["  ###", "###.#", "#@$ #", "#####"]


def fn(name, *args):
    return ("fn", name) + args


def G(level):
    """g = new_game(LEVEL_x)"""
    return ("let", "g", fn("new_game", ("lvl", level)))


def mv(*dirs):
    """g = move(g, d)，一个方向一步"""
    return [("let", "g", fn("move", "g", d)) for d in dirs]


def at(r, c):
    """测试里直接把人放到 (r, c)：前段的字典外面能改"""
    return ("put", "g", r, c)


def field(name):
    return ("field", "g", name)


def grid(name, r, c):
    return ("grid", "g", name, r, c)


def cl(r, c):
    return fn("cell", "g", r, c)


def t(what, steps, check, kind, want):
    return {"what": what, "steps": steps, "check": check, "kind": kind, "want": want}


UNDO = ("let", "g", fn("undo", "g"))
BA = ("let", "g", fn("blank_game", ("lvl", "A")))
LV = ("let", "lv", ("new", "Level", "小试身手", ("lvl", "W")))
PK = ("let", "pack", fn("load_pack", TEST_FILE))


def lv(method, *args):
    return ("call", "lv", method) + args


def pk(i, method, *args, var="pack"):
    return ("call", ("index", var, i), method) + args


# 网页版前端：每关都发，从 templates/ 来；网页只用到这一关和前面几关的函数，后面的显示“第 N 关解锁”
WEB_PY = ["play_web.py", "web/index.html", "web/assets/wall.png", "web/assets/floor.png", "web/assets/target.png",
          "web/assets/box.png", "web/assets/box_on.png", "web/assets/player.png"]
FILES_6 = ["levels.txt", "test_levels.txt"]  # 第 6 关起：关卡文件和测试用的小关卡文件

SAVE = [PK, ("do", pk(0, "set_best", 12)), ("do", pk(2, "set_best", 30)), ("do", fn("save_best", "test_best.txt", "pack")),
        ("let", "again", fn("load_pack", TEST_FILE)), ("do", fn("load_best", "test_best.txt", "again"))]
R5 = [G("A")] + mv("U", "L", "L", "D", "R") + [("let", "g", fn("restart", "g"))]


STAGES = [
    # ------------------------------------------------------------ 第 1 关
    {
        "id": 1,
        "title": "开局",
        "extra_py": WEB_PY,
        "minutes": "约 1 到 2 节课：其中 15 分钟认识项目、文件夹和怎么运行测试",
        "needs_py": ["20-2d-lists 二维列表（两个下标、两层循环）", "17-dict-basics 字典基础", "15-params-return 参数与返回值", "12-string-basics 字符串基础（下标）"],
        "needs_cpp": ["24-string-plus string 进阶", "19-struct 结构体入门", "23-vector vector 入门", "14-2d-array 二维数组入门"],
        "goal": "把一张关卡（字符串列表）读进一盘游戏：地面、箱子、人在哪，都记进字典 game。",
        "before_py": [
            "**新的东西**：",
            "- 关卡是字符串列表：`lines[r]` 是第 r 行，`lines[r][c]` 是第 r 行第 c 个字符，`len(lines[r])` 是这一行有几格。第 20 课的二维列表是“列表套列表”，这里是“列表套字符串”，两个下标的用法一样，只是每行可以不一样长。" + "\n" + "- 字典和列表都能交进函数，也能交回来。第 14–20 课的函数只交过数和字符串；这个项目的函数交进来一个字典 `game`，改好了 `return game`，外面写 `game = read_cell(game, 1, 2, '$')` 接回来。" + "\n" + "- 字典 `game` 里有：`\"rows\"`、`\"cols\"` 几行几列；`\"ground\"` 地面，二维列表，每格 `'#'`、`'.'` 或 `' '`；`\"boxes\"` 箱子，二维列表，每格 `True` 或 `False`；`\"player\"` 人在哪，`[行, 列]`；`\"steps\"` 走了几步；`\"moves\"` 走成的方向连起来；`\"level\"` 开局的关卡。",
        ],
        "functions": [
            {
                "name": "count_cols",
                "say": "一行一行看长度，记住最长的那个。最长的一行不一定在最后。",
                "py_sig": "def count_cols(lines):",
                "doc": [
                    "给它：关卡 lines（字符串列表，一个字符串是一行）",
                    "还给你：关卡有几列，也就是最长的一行有几个字符",
                    "例子：count_cols([\"#####\", \"#@$.#\", \"#####\"]) 还 5",
                    "      count_cols([\"###\", \"#@ ##\", \"####\"]) 还 5（最长的一行在中间）",
                ],
                "py_stub": ["    return 0"],
                "py_body": [
                    "    cols = 0",
                    "    for line in lines:",
                    "        if len(line) > cols:",
                    "            cols = len(line)",
                    "    return cols",
                ],
            },
            {
                "name": "blank_game",
                "say": "先按大小造一盘空的：rows 行、cols 列，地面全是空地，箱子全是 False。后面再一格一格填。",
                "py_sig": "def blank_game(lines):",
                "doc": [
                    "给它：关卡 lines",
                    "还给你：一盘空的游戏（字典）：\"rows\" 是行数，\"cols\" 用 count_cols 算；\"ground\" 每格 ' '，\"boxes\" 每格 False，都是 rows 行 cols 列",
                    "\"player\" 是 [0, 0]，\"steps\" 是 0，\"moves\" 是 \"\"，\"level\" 就是 lines",
                    "怎么造 rows 行 cols 列：每一行先造一个空列表，append 好 cols 格，再把这一行 append 进去",
                    "注意：不要写 [[' '] * cols] * rows。那样每一行都是同一个列表，改一格，整列都跟着变（第 20 课小测“同一排装两次”）",
                    "例子：blank_game([\"#####\", \"#@$.#\", \"#####\"])[\"cols\"] 还 5",
                ],
                "py_stub": ["    return {}"],
                "py_body": [
                    "    cols = count_cols(lines)",
                    "    game = {\"rows\": len(lines), \"cols\": cols, \"ground\": [], \"boxes\": [],",
                    "            \"player\": [0, 0], \"steps\": 0, \"moves\": \"\", \"level\": lines}",
                    "    for r in range(len(lines)):",
                    "        ground_row = []",
                    "        boxes_row = []",
                    "        for c in range(cols):",
                    "            ground_row.append(' ')",
                    "            boxes_row.append(False)",
                    "        game[\"ground\"].append(ground_row)",
                    "        game[\"boxes\"].append(boxes_row)",
                    "    return game",
                ],
            },
            {
                "name": "read_cell",
                "say": "一个字符可能同时说两件事：'*' 是目标加箱子，'+' 是目标加人。所以用几个 if，不用 elif。",
                "py_sig": "def read_cell(game, r, c, ch):",
                "doc": [
                    "给它：一盘游戏 game，关卡里第 r 行第 c 列的字符 ch",
                    "还给你：记好这一格的 game：'#' 记墙，'.' 记目标，'$' 记箱子，'@' 记人",
                    "'*' 是箱子在目标上：地面记目标，箱子记 True；'+' 是人在目标上：地面记目标，人记到这里",
                    "例子：read_cell(game, 2, 3, '$') 以后，game[\"boxes\"][2][3] 是 True",
                    "      read_cell(game, 2, 1, '+') 以后，game[\"player\"] 是 [2, 1]，game[\"ground\"][2][1] 是 '.'",
                ],
                "py_stub": ["    return game"],
                "py_body": [
                    "    if ch == '#':",
                    "        game[\"ground\"][r][c] = '#'",
                    "    if ch == '.' or ch == '*' or ch == '+':",
                    "        game[\"ground\"][r][c] = '.'",
                    "    if ch == '$' or ch == '*':",
                    "        game[\"boxes\"][r][c] = True",
                    "    if ch == '@' or ch == '+':",
                    "        game[\"player\"] = [r, c]",
                    "    return game",
                ],
            },
            {
                "name": "new_game",
                "say": "先 blank_game 造一盘空的，再两层循环把每个字符交给 read_cell。短的那一行只循环到它自己的长度。",
                "py_sig": "def new_game(lines):",
                "doc": [
                    "给它：关卡 lines",
                    "还给你：开局的一盘游戏：先用 blank_game 造一盘空的，再把每一格交给 read_cell",
                    "提示：两层循环，外层 r 走每一行，里层 c 走这一行的每个字符；每行长短可能不一样，里层用 len(lines[r])",
                    "例子：new_game([\"#####\", \"#@$.#\", \"#####\"])[\"player\"] 还 [1, 1]",
                ],
                "py_stub": ["    return {}"],
                "py_body": [
                    "    game = blank_game(lines)",
                    "    for r in range(len(lines)):",
                    "        for c in range(len(lines[r])):",
                    "            game = read_cell(game, r, c, lines[r][c])",
                    "    return game",
                ],
            },
        ],
        "tests": [
            t("关卡 A 每行 7 格，有 7 列", [], fn("count_cols", ("lvl", "A")), "int", 7),
            t("关卡 C 最长的一行有 6 格，所以 6 列", [], fn("count_cols", ("lvl", "C")), "int", 6),
            t("关卡 D 中间两行最长，有 5 格，所以 5 列", [], fn("count_cols", ("lvl", "D")), "int", 5),
            t("空的一盘：关卡 A 有 7 行", [BA], field("rows"), "int", 7),
            t("空的一盘：关卡 A 有 7 列", [BA], field("cols"), "int", 7),
            t("空的一盘：关卡 C 有 4 行", [("let", "g", fn("blank_game", ("lvl", "C")))], field("rows"), "int", 4),
            t("空的一盘：关卡 C 有 6 列（列数看最长的一行）", [("let", "g", fn("blank_game", ("lvl", "C")))], field("cols"), "int", 6),
            t("空的一盘：步数是 0", [BA], field("steps"), "int", 0),
            t("空的一盘：还没走过，moves 是空的", [BA], field("moves"), "text", ""),
            t("空的一盘：(0, 0) 先是空地", [BA], grid("ground", 0, 0), "char", " "),
            t("空的一盘：(2, 3) 先没有箱子", [BA], grid("boxes", 2, 3), "bool", False),
            t("read_cell 记一面墙 '#'", [BA, ("let", "g", fn("read_cell", "g", 0, 0, "#"))], grid("ground", 0, 0), "char", "#"),
            t("read_cell 记一个目标 '.'", [BA, ("let", "g", fn("read_cell", "g", 4, 4, "."))], grid("ground", 4, 4), "char", "."),
            t("read_cell 记一个箱子 '$'", [BA, ("let", "g", fn("read_cell", "g", 2, 3, "$"))], grid("boxes", 2, 3), "bool", True),
            t("read_cell 记箱子 '$'：地面还是空地", [BA, ("let", "g", fn("read_cell", "g", 2, 3, "$"))], grid("ground", 2, 3), "char", " "),
            t("read_cell 记 '*'：地面是目标", [BA, ("let", "g", fn("read_cell", "g", 1, 2, "*"))], grid("ground", 1, 2), "char", "."),
            t("read_cell 记 '*'：上面有箱子", [BA, ("let", "g", fn("read_cell", "g", 1, 2, "*"))], grid("boxes", 1, 2), "bool", True),
            t("read_cell 记人 '@'：人到了 (3, 4)", [BA, ("let", "g", fn("read_cell", "g", 3, 4, "@"))], "g", "pos", (3, 4)),
            t("read_cell 记 '+'：人到了 (2, 1)", [BA, ("let", "g", fn("read_cell", "g", 2, 1, "+"))], "g", "pos", (2, 1)),
            t("read_cell 记 '+'：地面是目标", [BA, ("let", "g", fn("read_cell", "g", 2, 1, "+"))], grid("ground", 2, 1), "char", "."),
            t("read_cell 记空地 ' '：什么都不变", [BA, ("let", "g", fn("read_cell", "g", 1, 1, " "))], grid("ground", 1, 1), "char", " "),
            t("开局：关卡 A 人在 (3, 3)", [G("A")], "g", "pos", (3, 3)),
            t("开局：关卡 E 人在第 2 行第 1 列（行和列别弄反）", [G("E")], "g", "pos", (2, 1)),
            t("开局：关卡 B 人站在目标上，在 (1, 1)", [G("B")], "g", "pos", (1, 1)),
            t("开局：(0, 0) 是墙", [G("A")], grid("ground", 0, 0), "char", "#"),
            t("开局：(2, 3) 有箱子", [G("A")], grid("boxes", 2, 3), "bool", True),
            t("开局：(4, 4) 是目标", [G("A")], grid("ground", 4, 4), "char", "."),
            t("开局：人站的 (3, 3) 地面是空地", [G("A")], grid("ground", 3, 3), "char", " "),
            t("开局：关卡 C 第 0 行只有 4 格，(0, 5) 是空地", [G("C")], grid("ground", 0, 5), "char", " "),
            t("开局：步数是 0", [G("A")], field("steps"), "int", 0),
        ],
    },
    # ------------------------------------------------------------ 第 2 关
    {
        "id": 2,
        "title": "画出来",
        "extra_py": WEB_PY,
        "minutes": "约 1 节课",
        "needs_py": ["20-2d-lists 二维列表", "12-string-basics 字符串基础（+ 拼字符串）", "10-list-basics 列表基础（append）"],
        "needs_cpp": ["24-string-plus string 进阶（+ 拼字符串）", "23-vector vector 入门（push_back）"],
        "goal": "把一盘游戏画成字符：每一格是什么字符，整张地图是哪几行。",
        "functions": [
            {
                "name": "cell",
                "say": "先挡住地图外面；再看人，再看箱子，最后才是地面。人和箱子站在目标上，换成 '+' 和 '*'。",
                "py_sig": "def cell(game, r, c):",
                "doc": [
                    "给它：一盘游戏 game，第 r 行第 c 列",
                    "还给你：这一格画出来的字符：人 '@'、箱子 '$'，没有人和箱子就是地面 '#'、'.'、' '",
                    "人站在目标上画 '+'，箱子在目标上画 '*'；地图外面（r、c 不在范围里）算空地 ' '",
                    "例子：关卡 [\"#####\", \"#@$.#\", \"#####\"] 开局，cell(game, 1, 1) 还 '@'，cell(game, 1, 2) 还 '$'",
                    "      cell(game, -1, 0) 还 ' '（地图外面）",
                ],
                "py_stub": ["    return ' '"],
                "py_body": [
                    "    if r < 0 or r >= game[\"rows\"] or c < 0 or c >= game[\"cols\"]:",
                    "        return ' '",
                    "    g = game[\"ground\"][r][c]",
                    "    if game[\"player\"][0] == r and game[\"player\"][1] == c:",
                    "        if g == '.':",
                    "            return '+'",
                    "        return '@'",
                    "    if game[\"boxes\"][r][c]:",
                    "        if g == '.':",
                    "            return '*'",
                    "        return '$'",
                    "    return g",
                ],
            },
            {
                "name": "board_lines",
                "say": "一行一行拼：每一格交给 cell，拼成一个字符串，再 append 进列表。",
                "py_sig": "def board_lines(game):",
                "doc": [
                    "给它：一盘游戏 game",
                    "还给你：整张地图画出来的样子：字符串列表，一行一个字符串，每行都是 game[\"cols\"] 个字符",
                    "例子：开局画出来就是关卡本身；短的行后面补空格",
                ],
                "py_stub": ["    return []"],
                "py_body": [
                    "    lines = []",
                    "    for r in range(game[\"rows\"]):",
                    "        row = \"\"",
                    "        for c in range(game[\"cols\"]):",
                    "            row = row + cell(game, r, c)",
                    "        lines.append(row)",
                    "    return lines",
                ],
            },
        ],
        "tests": [
            t("(0, 0) 画墙 '#'", [G("A")], cl(0, 0), "char", "#"),
            t("(1, 1) 画空地 ' '", [G("A")], cl(1, 1), "char", " "),
            t("(2, 3) 画箱子 '$'", [G("A")], cl(2, 3), "char", "$"),
            t("(3, 3) 画人 '@'", [G("A")], cl(3, 3), "char", "@"),
            t("(4, 4) 画目标 '.'", [G("A")], cl(4, 4), "char", "."),
            t("人站在目标上画 '+'", [G("B")], cl(1, 1), "char", "+"),
            t("箱子在目标上画 '*'", [G("B")], cl(1, 2), "char", "*"),
            t("地图上面外头 (-1, 0) 算空地 ' '", [G("A")], cl(-1, 0), "char", " "),
            t("地图下面外头 (7, 0) 算空地 ' '", [G("A")], cl(7, 0), "char", " "),
            t("地图右边外头 (0, 7) 算空地 ' '", [G("A")], cl(0, 7), "char", " "),
            t("人挪到 (1, 1) 以后，(1, 1) 画 '@'", [G("A"), at(1, 1)], cl(1, 1), "char", "@"),
            t("人挪走以后，(3, 3) 画空地 ' '", [G("A"), at(1, 1)], cl(3, 3), "char", " "),
            t("关卡 A 画出来和关卡一样", [G("A")], fn("board_lines", "g"), "map", TEST_LEVELS["A"]),
            t("关卡 B 画出来和关卡一样（有 '+' 和 '*'）", [G("B")], fn("board_lines", "g"), "map", TEST_LEVELS["B"]),
            t("关卡 C 短的那行补上空格，每行都是 6 格", [G("C")], fn("board_lines", "g"), "map", ["####  ", "#@ ###", "#  $.#", "######"]),
            t("关卡 D 第一行和最后一行补上空格", [G("D")], fn("board_lines", "g"), "map", ["###  ", "#@ ##", "# $.#", "#### "]),
        ],
    },
    # ------------------------------------------------------------ 第 3 关
    {
        "id": 3,
        "title": "走一步、推箱子",
        "extra_py": WEB_PY,
        "minutes": "约 2 节课",
        "needs_py": ["20-2d-lists 二维列表（改一个格子）", "05-logic 逻辑运算", "15-params-return 参数与返回值（函数里调用函数）"],
        "needs_cpp": ["24-string-plus string 进阶", "19-struct 结构体入门", "05-logic 逻辑运算与复合条件"],
        "goal": "让人走一步：前面是空地就走过去，前面是箱子就推，推不动或撞墙就不动。",
        "functions": [
            {
                "name": "step_row",
                "say": "往上行号少 1，往下行号多 1，左右行号不变。",
                "py_sig": "def step_row(d):",
                "doc": [
                    "给它：方向 d：'U' 上、'D' 下、'L' 左、'R' 右",
                    "还给你：往这个方向走一步，行号变多少：'U' 是 -1，'D' 是 1，别的都是 0",
                    "例子：step_row('U') 还 -1，step_row('L') 还 0",
                ],
                "py_stub": ["    return 0"],
                "py_body": [
                    "    if d == 'U':",
                    "        return -1",
                    "    if d == 'D':",
                    "        return 1",
                    "    return 0",
                ],
            },
            {
                "name": "step_col",
                "say": "往左列号少 1，往右列号多 1，上下列号不变。",
                "py_sig": "def step_col(d):",
                "doc": [
                    "给它：方向 d",
                    "还给你：往这个方向走一步，列号变多少：'L' 是 -1，'R' 是 1，别的都是 0",
                    "例子：step_col('R') 还 1，step_col('U') 还 0",
                ],
                "py_stub": ["    return 0"],
                "py_body": [
                    "    if d == 'L':",
                    "        return -1",
                    "    if d == 'R':",
                    "        return 1",
                    "    return 0",
                ],
            },
            {
                "name": "is_free",
                "say": "先挡住地图外面，再看是不是墙、有没有箱子。",
                "py_sig": "def is_free(game, r, c):",
                "doc": [
                    "给它：一盘游戏 game，第 r 行第 c 列",
                    "还给你：这一格能不能站人、放箱子：在地图里、不是墙、没有箱子，就是 True",
                    "人自己站的格子也算能站；目标格也能站",
                    "例子：关卡 A 开局，is_free(game, 1, 1) 还 True，is_free(game, 0, 0) 还 False（墙）",
                ],
                "py_stub": ["    return False"],
                "py_body": [
                    "    if r < 0 or r >= game[\"rows\"] or c < 0 or c >= game[\"cols\"]:",
                    "        return False",
                    "    return game[\"ground\"][r][c] != '#' and not game[\"boxes\"][r][c]",
                ],
            },
            {
                "name": "move",
                "say": "有箱子就看箱子前面空不空；走不成都原样交回。",
                "py_sig": "def move(game, d):",
                "doc": [
                    "给它：一盘游戏 game，方向 d",
                    "还给你：走完这一步的 game。按顺序查：",
                    "  1. 不认识的方向：走不成",
                    "  2. 前面是墙或地图外面：走不成",
                    "  3. 前面是箱子：箱子再往前一格能站，就把箱子推过去，人跟上；不能站，走不成",
                    "  4. 走成了：人挪过去，game[\"steps\"] 加 1，game[\"moves\"] 后面加上 d",
                    "走不成就原样交回，什么都不变",
                    "提示：用 step_row、step_col 算出要去的格子；用 cell 看那里是不是箱子（'$' 或 '*'），用 is_free 看能不能站",
                    "例子：关卡 A 开局人在 (3, 3)，game = move(game, 'U') 以后，人在 (2, 3)，箱子被推到 (1, 3)",
                ],
                "py_stub": ["    return game"],
                "py_body": [
                    "    dr = step_row(d)",
                    "    dc = step_col(d)",
                    "    if dr == 0 and dc == 0:",
                    "        return game",
                    "    r = game[\"player\"][0] + dr",
                    "    c = game[\"player\"][1] + dc",
                    "    if cell(game, r, c) == '$' or cell(game, r, c) == '*':",
                    "        if not is_free(game, r + dr, c + dc):",
                    "            return game",
                    "        game[\"boxes\"][r][c] = False",
                    "        game[\"boxes\"][r + dr][c + dc] = True",
                    "    elif not is_free(game, r, c):",
                    "        return game",
                    "    game[\"player\"] = [r, c]",
                    "    game[\"steps\"] = game[\"steps\"] + 1",
                    "    game[\"moves\"] = game[\"moves\"] + d",
                    "    return game",
                ],
                "reveal": [("算出要去的格子", 6), ("有箱子：前面空才推", 5), ("走不过去就不动", 2), ("走成了：挪人、加步数、记方向", 4)],
            },
        ],
        "tests": ([t("往 '%s' 走一步，行号变 %d" % (d, r), [], fn("step_row", d), "int", r)
                   for d, r in (("U", -1), ("D", 1), ("L", 0), ("R", 0), ("X", 0))]
                  + [t("往 '%s' 走一步，列号变 %d" % (d, c), [], fn("step_col", d), "int", c)
                     for d, c in (("U", 0), ("D", 0), ("L", -1), ("R", 1), ("X", 0))]
                  + [
            t("(1, 1) 是空地，能站", [G("A")], fn("is_free", "g", 1, 1), "bool", True),
            t("(0, 0) 是墙，不能站", [G("A")], fn("is_free", "g", 0, 0), "bool", False),
            t("(2, 3) 有箱子，不能站", [G("A")], fn("is_free", "g", 2, 3), "bool", False),
            t("(4, 4) 是目标，能站", [G("A")], fn("is_free", "g", 4, 4), "bool", True),
            t("地图外头 (-1, 3) 不能站", [G("A")], fn("is_free", "g", -1, 3), "bool", False),
            t("地图外头 (3, 7) 不能站", [G("A")], fn("is_free", "g", 3, 7), "bool", False),
            t("上面是空地：人往上走到 (2, 4)", [G("A"), at(3, 4)] + mv("U"), "g", "pos", (2, 4)),
            t("走成一步，步数是 1", [G("A"), at(3, 4)] + mv("U"), field("steps"), "int", 1),
            t("走成一步，moves 记下 \"U\"", [G("A"), at(3, 4)] + mv("U"), field("moves"), "text", "U"),
            t("往左走：(1, 2) 走到 (1, 1)", [G("A"), at(1, 2)] + mv("L"), "g", "pos", (1, 1)),
            t("往右走：(1, 1) 走到 (1, 2)", [G("A"), at(1, 1)] + mv("R"), "g", "pos", (1, 2)),
            t("往下走：(1, 1) 走到 (2, 1)", [G("A"), at(1, 1)] + mv("D"), "g", "pos", (2, 1)),
            t("上面是墙：人不动", [G("A"), at(1, 1)] + mv("U"), "g", "pos", (1, 1)),
            t("撞墙不算步数", [G("A"), at(1, 1)] + mv("U"), field("steps"), "int", 0),
            t("不认识的方向 'X'：不动，也不算步数", [G("A")] + mv("X"), field("steps"), "int", 0),
            t("往上推箱子：人走到箱子原来的 (2, 3)", [G("A")] + mv("U"), "g", "pos", (2, 3)),
            t("往上推箱子：箱子到了 (1, 3)", [G("A")] + mv("U"), cl(1, 3), "char", "$"),
            t("往上推箱子：画出来的地图", [G("A")] + mv("U"), fn("board_lines", "g"), "map",
              ["#######", "#  $  #", "#  @  #", "#     #", "#  $. #", "#  $# #", "#######"]),
            t("箱子顶到墙，再推：人还在 (2, 3)", [G("A")] + mv("U", "U"), "g", "pos", (2, 3)),
            t("箱子顶到墙，再推：步数还是 1", [G("A")] + mv("U", "U"), field("steps"), "int", 1),
            t("两个箱子挨着，推不动：人还在 (3, 3)", [G("A")] + mv("D"), "g", "pos", (3, 3)),
            t("两个箱子挨着，推不动：下面的箱子还在 (4, 3)", [G("A")] + mv("D"), cl(4, 3), "char", "$"),
            t("往下推箱子：箱子从 (2, 3) 到了 (3, 3)", [G("A"), at(1, 3)] + mv("D"), cl(3, 3), "char", "$"),
            t("往左推箱子：箱子从 (2, 3) 到了 (2, 2)", [G("A"), at(2, 4)] + mv("L"), cl(2, 2), "char", "$"),
            t("往右把箱子推上目标：那一格画 '*'", [G("A"), at(4, 2)] + mv("R"), cl(4, 4), "char", "*"),
            t("走成的方向连起来；撞墙那次不记", [G("A"), at(1, 1)] + mv("R", "R", "D", "U", "U"), field("moves"), "text", "RRDU"),
        ]),
    },
    # ------------------------------------------------------------ 第 4 关
    {
        "id": 4,
        "title": "过关了吗",
        "extra_py": WEB_PY,
        "minutes": "约半节课",
        "needs_py": ["20-2d-lists 二维列表（走遍每一格）", "08-loop-tally 累加和计数"],
        "needs_cpp": ["24-string-plus string 进阶", "09-tally 累加和计数"],
        "goal": "数一数还有几个目标没盖上箱子；一个都不差，就过关。",
        "functions": [
            {
                "name": "boxes_left",
                "say": "走遍每一格：地面是目标、上面没有箱子，就数一个。",
                "py_sig": "def boxes_left(game):",
                "doc": [
                    "给它：一盘游戏 game",
                    "还给你：还有几个目标上没有箱子",
                    "例子：关卡 [\"#####\", \"#@$.#\", \"#####\"] 开局还 1；往右推一步以后还 0",
                ],
                "py_stub": ["    return 0"],
                "py_body": [
                    "    n = 0",
                    "    for r in range(game[\"rows\"]):",
                    "        for c in range(game[\"cols\"]):",
                    "            if game[\"ground\"][r][c] == '.' and not game[\"boxes\"][r][c]:",
                    "                n = n + 1",
                    "    return n",
                ],
            },
            {
                "name": "is_won",
                "say": "一个都不差，就是过关：用 boxes_left 就一行。",
                "py_sig": "def is_won(game):",
                "doc": [
                    "给它：一盘游戏 game",
                    "还给你：过关了没有：每个目标上都有箱子就是 True",
                    "例子：关卡 [\"######\", \"#@*  #\", \"######\"] 开局就是 True（箱子一开始就在目标上）",
                ],
                "py_stub": ["    return False"],
                "py_body": [
                    "    return boxes_left(game) == 0",
                ],
            },
        ],
        "tests": [
            t("关卡 W 开局：还差 1 个目标", [G("W")], fn("boxes_left", "g"), "int", 1),
            t("关卡 W 开局：还没过关", [G("W")], fn("is_won", "g"), "bool", False),
            t("关卡 W 往右推一步：一个都不差了", [G("W")] + mv("R"), fn("boxes_left", "g"), "int", 0),
            t("关卡 W 往右推一步：过关", [G("W")] + mv("R"), fn("is_won", "g"), "bool", True),
            t("关卡 B 三个目标，一个上面有箱子：还差 2 个", [G("B")], fn("boxes_left", "g"), "int", 2),
            t("关卡 B 还没过关", [G("B")], fn("is_won", "g"), "bool", False),
            t("关卡 S 箱子一开始就在目标上：算过关", [G("S")], fn("is_won", "g"), "bool", True),
            t("关卡 S 把箱子推下目标：还差 1 个", [G("S")] + mv("R"), fn("boxes_left", "g"), "int", 1),
            t("关卡 S 把箱子推下目标：不算过关了", [G("S")] + mv("R"), fn("is_won", "g"), "bool", False),
            t("关卡 A 走三步把箱子推上目标：过关", [G("A")] + mv("L", "D", "R"), fn("is_won", "g"), "bool", True),
        ],
    },
    # ------------------------------------------------------------ 第 5 关
    {
        "id": 5,
        "title": "撤销和重来",
        "extra_py": WEB_PY,
        "minutes": "约 1 节课",
        "needs_py": ["12-string-basics 字符串基础（下标）", "06-for-loop for 循环", "20-2d-lists 二维列表"],
        "needs_cpp": ["24-string-plus string 进阶", "06-for-loop for 循环"],
        "goal": "撤销最后一步、重来这一关。做完这一关，就是一个能玩的完整游戏。",
        "before_py": [
            "**撤销怎么做**：不用记“推没推箱子”，也不用倒着放回去。`game[\"level\"]` 记着开局的关卡，`game[\"moves\"]` 记着走过的方向：重新开局，把除了最后一个的方向再走一遍，就是撤销了一步。步数也跟着退回去。",
        ],
        "functions": [
            {
                "name": "undo",
                "say": "没走过就原样交回。不然从开局重来，把 moves 里除了最后一个的方向，一个一个交给 move。",
                "py_sig": "def undo(game):",
                "doc": [
                    "给它：一盘游戏 game",
                    "还给你：撤销最后一步以后的一盘游戏；一步都没走过，就原样交回",
                    "提示：用 new_game(game[\"level\"]) 重新开局，再用 move 把 game[\"moves\"] 里除了最后一个的方向走一遍",
                    "例子：走了 \"LD\" 再 undo，交回的一盘只走了 \"L\"，步数是 1",
                ],
                "py_stub": ["    return game"],
                "py_body": [
                    "    moves = game[\"moves\"]",
                    "    if moves == \"\":",
                    "        return game",
                    "    fresh = new_game(game[\"level\"])",
                    "    for i in range(len(moves) - 1):",
                    "        fresh = move(fresh, moves[i])",
                    "    return fresh",
                ],
            },
            {
                "name": "restart",
                "say": "用开局的关卡再开一盘。",
                "py_sig": "def restart(game):",
                "doc": [
                    "给它：一盘游戏 game",
                    "还给你：这一关重新开局的一盘游戏",
                    "例子：走了几步再 restart，画出来和开局一样，步数是 0",
                ],
                "py_stub": ["    return game"],
                "py_body": [
                    "    return new_game(game[\"level\"])",
                ],
            },
        ],
        "tests": [
            t("一步没走就撤销：地图不变", [G("A"), UNDO], fn("board_lines", "g"), "map", TEST_LEVELS["A"]),
            t("往左走再撤销：人回到 (3, 3)", [G("A")] + mv("L") + [UNDO], "g", "pos", (3, 3)),
            t("往左走再撤销：步数回到 0", [G("A")] + mv("L") + [UNDO], field("steps"), "int", 0),
            t("往左走再撤销：moves 又是空的", [G("A")] + mv("L") + [UNDO], field("moves"), "text", ""),
            t("往右走再撤销：人回到 (3, 3)", [G("A")] + mv("R") + [UNDO], "g", "pos", (3, 3)),
            t("往左再往下，撤销一步：人在 (3, 2)", [G("A")] + mv("L", "D") + [UNDO], "g", "pos", (3, 2)),
            t("往左再往下，撤销一步：moves 是 \"L\"", [G("A")] + mv("L", "D") + [UNDO], field("moves"), "text", "L"),
            t("往上推了箱子再撤销：箱子回到 (2, 3)", [G("A")] + mv("U") + [UNDO], cl(2, 3), "char", "$"),
            t("往上推了箱子再撤销：(1, 3) 空出来", [G("A")] + mv("U") + [UNDO], cl(1, 3), "char", " "),
            t("没走成的那次不算：推一下、撞墙、撤销，人回到 (3, 3)", [G("A")] + mv("U", "U") + [UNDO], "g", "pos", (3, 3)),
            t("走四步撤两步：人在 (3, 1)", [G("A")] + mv("L", "L", "U", "U") + [UNDO, UNDO], "g", "pos", (3, 1)),
            t("走四步撤两步：步数是 2", [G("A")] + mv("L", "L", "U", "U") + [UNDO, UNDO], field("steps"), "int", 2),
            t("推上目标再撤销：目标又空出来 '.'", [G("A")] + mv("L", "D", "R") + [UNDO], cl(4, 4), "char", "."),
            t("推上目标再撤销：又没过关", [G("A")] + mv("L", "D", "R") + [UNDO], fn("is_won", "g"), "bool", False),
            t("走了五步再重来：地图和开局一样", R5, fn("board_lines", "g"), "map", TEST_LEVELS["A"]),
            t("重来以后：步数是 0", R5, field("steps"), "int", 0),
            t("重来以后：moves 是空的", R5, field("moves"), "text", ""),
        ],
    },
    # ------------------------------------------------------------ 第 6 关
    {
        "id": 6,
        "title": "从文件读关卡",
        "extra_py": WEB_PY + FILES_6,
        "minutes": "约 1 节课",
        "needs_py": ["30-files 读写文件", "22-try-except 接住报错", "13-string-methods 字符串常用方法（replace）"],
        "needs_cpp": ["31-files 读写文件", "24-string-plus string 进阶（getline）"],
        "goal": "从关卡文件 levels.txt 里读出第几关，数出一共几关。做完以后，可以自己画关卡给同学玩。",
        "before_py": [
            "**关卡文件长这样**：关和关之间空一行；分号开头的一行是这一关的名字，不算地图。行开头的空格是地图的一部分，要留着。",
            "```\n;小试身手\n########\n#@  $ .#\n########\n\n;拐个弯\n#######\n…\n```",
            "**新的东西**：",
            "- 关卡名字是中文，打开文件要多写一个 `encoding=\"utf-8\"`：`open(name, encoding=\"utf-8\")`。第 30 课的“后面再学”页提过这一句。" + "\n" + "- 文件名可以是变量：第 30 课写的是 `open(\"words.txt\")`，这里写 `open(name, …)`，`name` 是交进来的文件名。" + "\n" + "- 读到的每一行最后带着换行。不能用 `strip()` 去掉：它会把行开头的空格也去掉，地图就歪了。用 `line.replace(\"\\n\", \"\")` 只去掉换行。" + "\n" + "- 自己改 `levels.txt` 时，在 Windows 记事本里“另存为”，编码选“UTF-8”，不要选“带 BOM 的 UTF-8”：带 BOM 时第一行开头多出三个看不见的字符，名字那行就不再是分号开头了。",
        ],
        "functions": [
            {
                "name": "load_level",
                "say": "一行一行读：空行就“出了这一关”；遇到不是空行、又不在关里，就数到下一关。数到第 k 关时，不是分号开头的行都收下。",
                "py_sig": "def load_level(name, k):",
                "doc": [
                    "给它：关卡文件的名字 name，第几关 k（从 1 数）",
                    "还给你：第 k 关的地图，字符串列表；没有这个文件、没有第 k 关，都交回 []",
                    "关和关之间是空行，空几行都只算隔开；分号开头的一行是名字，不收",
                    "提示：用一个变量 n 数读到了第几关，一个变量 inside 记现在在不在一关里面",
                    "例子：test_levels.txt 的第 1 关是 [\"#####\", \"#@$.#\", \"#####\"]",
                ],
                "py_stub": ["    return []"],
                "py_body": [
                    "    lines = []",
                    "    n = 0",
                    "    inside = False",
                    "    try:",
                    "        with open(name, encoding=\"utf-8\") as f:",
                    "            for line in f:",
                    "                line = line.replace(\"\\n\", \"\")",
                    "                if line == \"\":",
                    "                    inside = False",
                    "                else:",
                    "                    if not inside:",
                    "                        n = n + 1",
                    "                        inside = True",
                    "                    if n == k and line[0] != ';':",
                    "                        lines.append(line)",
                    "    except FileNotFoundError:",
                    "        return []",
                    "    return lines",
                ],
                "reveal": [("准备：收到的行、数到第几关、在不在关里", 3), ("打开文件，一行一行读，去掉换行", 4),
                           ("空行就出了这一关；新的一段就数下一关", 6), ("数到第 k 关：不是名字的行都收下", 2),
                           ("没有这个文件：交回空的", 3)],
            },
            {
                "name": "count_levels",
                "say": "和 load_level 一样数段，只是不收行，最后交回数到几。自己读一遍文件，不靠 load_level。",
                "py_sig": "def count_levels(name):",
                "doc": [
                    "给它：关卡文件的名字 name",
                    "还给你：文件里一共几关；没有这个文件就是 0",
                    "提示：自己读一遍文件数段数，不要一关一关调用 load_level",
                    "例子：test_levels.txt 一共 3 关",
                ],
                "py_stub": ["    return 0"],
                "py_body": [
                    "    n = 0",
                    "    inside = False",
                    "    try:",
                    "        with open(name, encoding=\"utf-8\") as f:",
                    "            for line in f:",
                    "                if line.replace(\"\\n\", \"\") == \"\":",
                    "                    inside = False",
                    "                elif not inside:",
                    "                    n = n + 1",
                    "                    inside = True",
                    "    except FileNotFoundError:",
                    "        return 0",
                    "    return n",
                ],
            },
        ],
        "tests": [
            t("读第 1 关：分号开头那行是名字，不算地图", [], fn("load_level", TEST_FILE, 1), "map", F1),
            t("读第 2 关（这一关没有名字）", [], fn("load_level", TEST_FILE, 2), "map", F2),
            t("读第 3 关：前面空了两行也只算隔开；行开头的空格要留着", [], fn("load_level", TEST_FILE, 3), "map", F3),
            t("没有第 4 关：交回空的", [], fn("load_level", TEST_FILE, 4), "map", []),
            t("第 0 关不存在：交回空的", [], fn("load_level", TEST_FILE, 0), "map", []),
            t("没有这个文件：交回空的", [], fn("load_level", "no_such_file.txt", 1), "map", []),
            t("读进来的第 1 关能玩：往右推一步就过关", [("let", "g", fn("new_game", fn("load_level", TEST_FILE, 1)))] + mv("R"),
              fn("is_won", "g"), "bool", True),
            t("test_levels.txt 里有 3 关", [], fn("count_levels", TEST_FILE), "int", 3),
            t("没有这个文件：一共 0 关", [], fn("count_levels", "no_such_file.txt"), "int", 0),
        ],
    },
    # ------------------------------------------------------------ 第 7 关
    {
        "id": 7,
        "title": "一关是一个对象",
        "summary": "Level 类：getter、setter、__str__",
        "extra_py": WEB_PY + FILES_6,
        "minutes": "约 1 到 2 节课",
        "needs_py": ["32-classes 类（上）", "33-classes-2 类（下）（getter、setter、__str__）"],
        "needs_cpp": ["32-classes 类（上）", "33-classes-2 类（下）"],
        "goal": "写一个 Level 类：一关的名字、地图和最好成绩放在一个对象里，成绩只记更好的。",
        "before_py": [
            "**这一关开始用类**：前 6 关的函数都留着，`Level` 把一关的名字、地图和最好成绩装进一个对象。成绩要守规矩（只记更好的），所以外面只用方法，接第 33 课的 `get_food`、`set_food`、`__str__`。",
            "**中文由老师给**：文件最上面“老师写好的”一段有三个名字，`__str__` 直接拼它们，不用自己打中文，也就不会打错全角、半角冒号：`NOT_YET` 是 `\"：还没过\"`，`BEST_WORD` 是 `\"：最好 \"`，`STEPS_WORD` 是 `\" 步\"`。`sokoban.py` 要存成 UTF-8（PyCharm、VS Code、IDLE 默认就是）。",
        ],
        "functions": [
            {
                "name": "__init__",
                "show": "Level(title, lines)",
                "say": "构造函数记下名字和地图；成绩从 0 开始，0 表示还没过。",
                "py_before": ["class Level:", "    # 一关：名字、地图、最好成绩（最少几步，0 是还没过）。成绩要守规矩，外面只用方法"],
                "py_sig": "    def __init__(self, title, lines):",
                "doc": [
                    "给它：这一关的名字 title，地图 lines",
                    "还给你：一个新的 Level 对象：记下名字和地图，最好成绩 best 从 0 开始",
                    "例子：Level(\"小试身手\", [\"#####\", \"#@$.#\", \"#####\"])",
                ],
                "py_stub": ["        pass"],
                "py_body": [
                    "        self.title = title",
                    "        self.lines = lines",
                    "        self.best = 0",
                ],
            },
            {
                "name": "get_title",
                "show": "Level.get_title",
                "say": "getter：交出名字。",
                "py_sig": "    def get_title(self):",
                "doc": ["给它：（只有 self）", "还给你：这一关的名字", "例子：Level(\"小试身手\", …).get_title() 还 \"小试身手\""],
                "py_stub": ["        return \"\""],
                "py_body": ["        return self.title"],
            },
            {
                "name": "get_map",
                "show": "Level.get_map",
                "say": "getter：交出地图。",
                "py_sig": "    def get_map(self):",
                "doc": ["给它：（只有 self）", "还给你：这一关的地图（字符串列表）", "例子：造的时候给的是什么地图，就交回什么"],
                "py_stub": ["        return []"],
                "py_body": ["        return self.lines"],
            },
            {
                "name": "get_best",
                "show": "Level.get_best",
                "say": "getter：交出最好成绩。",
                "py_sig": "    def get_best(self):",
                "doc": ["给它：（只有 self）", "还给你：最好成绩，最少几步；还没过是 0", "例子：刚造好的 Level，get_best() 还 0"],
                "py_stub": ["        return -1"],
                "py_body": ["        return self.best"],
            },
            {
                "name": "set_best",
                "show": "Level.set_best",
                "say": "setter 先检查再改：步数大于 0，而且还没过、或者比原来少，才记下。",
                "py_sig": "    def set_best(self, steps):",
                "doc": [
                    "给它：这次过关用了几步 steps",
                    "还给你：不交回东西；只记更好的成绩：steps 大于 0，而且还没过（best 是 0）或者比原来的少，才改 best",
                    "例子：先 set_best(12)，再 set_best(15)，get_best() 还是 12；再 set_best(9)，变成 9",
                    "      set_best(0)、set_best(-3) 都不改",
                ],
                "py_stub": ["        pass"],
                "py_body": [
                    "        if steps > 0 and (self.best == 0 or steps < self.best):",
                    "            self.best = steps",
                ],
            },
            {
                "name": "__str__",
                "show": "Level.__str__",
                "say": "还没过：名字加 NOT_YET；过了：名字、BEST_WORD、步数、STEPS_WORD 拼起来，步数要 str 一下。",
                "py_sig": "    def __str__(self):",
                "doc": [
                    "给它：（只有 self）",
                    "还给你：一句介绍：还没过是 名字 + NOT_YET；过了是 名字 + BEST_WORD + 步数 + STEPS_WORD",
                    "NOT_YET、BEST_WORD、STEPS_WORD 是文件最上面老师给的，直接用",
                    "步数是整数，要先用 str(...) 变成字符串才能拼：str(12) 是 \"12\"",
                    "例子：还没过时 str(level) 是 \"小试身手：还没过\"；最好 12 步时是 \"小试身手：最好 12 步\"",
                ],
                "py_stub": ["        return \"\""],
                "py_body": [
                    "        if self.best == 0:",
                    "            return self.title + NOT_YET",
                    "        return self.title + BEST_WORD + str(self.best) + STEPS_WORD",
                ],
            },
            {
                "name": "start",
                "show": "Level.start",
                "say": "用前段写好的 new_game，拿这一关的地图开一盘。",
                "py_sig": "    def start(self):",
                "doc": [
                    "给它：（只有 self）",
                    "还给你：用这一关的地图开局的一盘游戏（前段的字典）：调用 new_game",
                    "例子：level.start() 每次都是新的一盘，步数是 0",
                ],
                "py_stub": ["        return {}"],
                "py_body": ["        return new_game(self.lines)"],
            },
        ],
        "tests": [
            t("Level 记住名字", [LV], lv("get_title"), "text", "小试身手"),
            t("Level 记住地图", [LV], lv("get_map"), "map", TEST_LEVELS["W"]),
            t("刚造好：最好成绩是 0（还没过）", [LV], lv("get_best"), "int", 0),
            t("刚造好：介绍自己是“还没过”", [LV], ("str", "lv"), "text", "小试身手：还没过"),
            t("set_best(12)：记下 12", [LV, ("do", lv("set_best", 12))], lv("get_best"), "int", 12),
            t("set_best(12) 以后介绍自己", [LV, ("do", lv("set_best", 12))], ("str", "lv"), "text", "小试身手：最好 12 步"),
            t("先 12 再 15：15 不如 12，不改", [LV, ("do", lv("set_best", 12)), ("do", lv("set_best", 15))], lv("get_best"), "int", 12),
            t("先 12 再 9：9 更好，改成 9", [LV, ("do", lv("set_best", 12)), ("do", lv("set_best", 9))], lv("get_best"), "int", 9),
            t("set_best(0)：0 步不算成绩，不改", [LV, ("do", lv("set_best", 0))], lv("get_best"), "int", 0),
            t("set_best(-3)：负数不合理，不改", [LV, ("do", lv("set_best", -3))], lv("get_best"), "int", 0),
            t("start() 开一盘，往右推一步就过关", [LV, ("let", "g", lv("start"))] + mv("R"), fn("is_won", "g"), "bool", True),
            t("start() 每次开的都是新的一盘", [LV, ("let", "g", lv("start"))] + mv("R") + [("let", "g", lv("start"))],
              field("steps"), "int", 0),
        ],
    },
    # ------------------------------------------------------------ 第 8 关
    {
        "id": 8,
        "title": "关卡包和最好成绩",
        "extra_py": WEB_PY + FILES_6,
        "minutes": "约 1 到 2 节课",
        "needs_py": ["33-classes-2 类（下）（一排对象）", "30-files 读写文件（写文件）", "12-string-basics 字符串基础（切片）"],
        "needs_cpp": ["33-classes-2 类（下）", "31-files 读写文件", "25-reference 引用", "24-string-plus string 进阶（substr）"],
        "goal": "把关卡文件整个读成一排 Level，最好成绩存进文件，下次打开还在。",
        "functions": [
            {
                "name": "load_title",
                "say": "和 load_level 一样数段；数到第 k 关时，分号开头的那一行去掉分号，就是名字。",
                "py_sig": "def load_title(name, k):",
                "doc": [
                    "给它：关卡文件的名字 name，第几关 k",
                    "还给你：第 k 关的名字：那一段里分号开头的一行，去掉分号；没有名字就交回 \"\"",
                    "去掉分号用切片（第 12 课）：line[1:] 是从第 1 个字符一直到最后",
                    "例子：test_levels.txt 第 1 关的名字是 \"第一关\"，第 2 关没有名字，交回 \"\"",
                ],
                "py_stub": ["    return \"\""],
                "py_body": [
                    "    n = 0",
                    "    inside = False",
                    "    title = \"\"",
                    "    with open(name, encoding=\"utf-8\") as f:",
                    "        for line in f:",
                    "            line = line.replace(\"\\n\", \"\")",
                    "            if line == \"\":",
                    "                inside = False",
                    "            else:",
                    "                if not inside:",
                    "                    n = n + 1",
                    "                    inside = True",
                    "                if n == k and line[0] == ';':",
                    "                    title = line[1:]",
                    "    return title",
                ],
            },
            {
                "name": "load_pack",
                "say": "一共几关就循环几次：每关用 load_title、load_level 造一个 Level，放进列表。",
                "py_sig": "def load_pack(name):",
                "doc": [
                    "给它：关卡文件的名字 name",
                    "还给你：一排 Level（列表），第几个就是第几关",
                    "提示：用 count_levels 知道一共几关，用 load_title、load_level 拿到每关的名字和地图",
                    "例子：load_pack(\"test_levels.txt\") 有 3 个，第 1 个的 get_title() 是 \"第一关\"",
                ],
                "py_stub": ["    return []"],
                "py_body": [
                    "    pack = []",
                    "    for k in range(1, count_levels(name) + 1):",
                    "        pack.append(Level(load_title(name, k), load_level(name, k)))",
                    "    return pack",
                ],
            },
            {
                "name": "save_best",
                "say": "打开文件写，每个 Level 的最好成绩写一行。",
                "py_sig": "def save_best(name, pack):",
                "doc": [
                    "给它：存档文件的名字 name，一排 Level",
                    "还给你：不交回东西；把每关的最好成绩写进文件，一关一行（还没过就写 0）",
                    "例子：三关成绩是 12、0、30，文件就是三行：12、0、30",
                ],
                "py_stub": ["    pass"],
                "py_body": [
                    "    with open(name, \"w\") as f:",
                    "        for level in pack:",
                    "            f.write(str(level.get_best()) + \"\\n\")",
                ],
            },
            {
                "name": "load_best",
                "say": "一行一行读回来，第 i 行交给第 i 个 Level 的 set_best；setter 会管着，不如现在的不改。",
                "py_sig": "def load_best(name, pack):",
                "doc": [
                    "给它：存档文件的名字 name，一排 Level",
                    "还给你：不交回东西；把存着的成绩读回来，第 i 行交给第 i 个 Level 的 set_best；没有存档就什么都不变",
                    "例子：存档是 12、0、30，读回来以后第 1 关 get_best() 是 12，第 2 关还是 0",
                ],
                "py_stub": ["    pass"],
                "py_body": [
                    "    try:",
                    "        with open(name) as f:",
                    "            i = 0",
                    "            for line in f:",
                    "                if i < len(pack):",
                    "                    pack[i].set_best(int(line))",
                    "                i = i + 1",
                    "    except FileNotFoundError:",
                    "        return",
                ],
            },
        ],
        "tests": [
            t("第 1 关的名字是“第一关”", [], fn("load_title", TEST_FILE, 1), "text", "第一关"),
            t("第 2 关没有名字：交回空的", [], fn("load_title", TEST_FILE, 2), "text", ""),
            t("第 3 关的名字是“第三关”", [], fn("load_title", TEST_FILE, 3), "text", "第三关"),
            t("关卡包里有 3 关", [PK], ("len", "pack"), "int", 3),
            t("关卡包第 1 个的名字", [PK], pk(0, "get_title"), "text", "第一关"),
            t("关卡包第 3 个的地图", [PK], pk(2, "get_map"), "map", F3),
            t("关卡包刚读进来：成绩都是 0", [PK], pk(1, "get_best"), "int", 0),
            t("存了再读回来：第 1 关最好 12 步", SAVE, pk(0, "get_best", var="again"), "int", 12),
            t("存了再读回来：第 2 关还是 0", SAVE, pk(1, "get_best", var="again"), "int", 0),
            t("存了再读回来：第 3 关最好 30 步", SAVE, pk(2, "get_best", var="again"), "int", 30),
            t("读回来的成绩不如现在的：不改（setter 管着）",
              SAVE[:4] + [("let", "again", fn("load_pack", TEST_FILE)), ("do", pk(0, "set_best", 10, var="again")),
                          ("do", fn("load_best", "test_best.txt", "again"))], pk(0, "get_best", var="again"), "int", 10),
            t("没有存档：成绩不变", [PK, ("do", fn("load_best", "no_such_best.txt", "pack"))], pk(0, "get_best"), "int", 0),
        ],
    },
]


# ---------------------------------------------------------------- 整个项目

PROJECT = {
    "title": "仓库小帮手",
    "module": "sokoban",  # 学生改的文件：sokoban.py / sokoban.h
    "lead": "在仓库里推箱子，把每个箱子推到目标格上就过关。分 8 关：前 5 关用二维列表和字典做出能玩的游戏，第 6 关从文件读关卡，最后两关用类给每关记名字和最好成绩。",
    "start": {"python": "20-2d-lists", "cpp": "24-string-plus"},
    # 每一关的文件最上面都有这一段（第 7 关的 __str__ 用）
    "given_py": [
        "# 第 7 关 __str__ 要拼的几段中文：直接用这几个名字，不用自己打中文",
        "NOT_YET = \"：还没过\"",
        "BEST_WORD = \"：最好 \"",
        "STEPS_WORD = \" 步\"",
    ],
    "tests_chdir": True,                      # 第 6、8 关的测试要读同一个文件夹里的 test_levels.txt
    "test_vars": ["g", "lv", "pack", "again"],  # 测试里的变量名（别的字符串都是字面量）
    "test_file": TEST_FILE,
    "pos_field": {"py": "player", "cpp": ["pr", "pc"]},
}

BOARD_PICTURE = [
    "地图是一张字符画，一个字符一格。下面这张叫“关卡 A”，测试里也用它：",
    "",
    "    #######      '#' 墙     ' ' 空地    '.' 目标",
    "    #     #      '$' 箱子   '*' 箱子在目标上",
    "    #  $  #      '@' 人     '+' 人站在目标上",
    "    #  @  #",
    "    #  $. #      方向：'U' 上  'D' 下  'L' 左  'R' 右",
    "    #  $# #",
    "    #######",
    "",
    "关卡 A 有 7 行、7 列。第几行第几列都从 0 数：人在第 3 行第 3 列。把每个箱子都推到目标上，就过关。",
]

FILES_PY = [
    ("`play_web.py`、`web/`", "网页版前端，每关都有：在浏览器里玩，右边列出你的函数最近交回了什么；`web/` 是它的网页和图片"),
    ("`levels.txt`、`test_levels.txt`", "第 6 关起才有：`levels.txt` 是 6 个关卡，可以自己加；`test_levels.txt` 是测试用的小关卡文件"),
]

# 测试全过以后，终端版 play.py 能玩什么
PLAY_NOTES = {
    1: "第 1 关还不能走：看看你的 `new_game` 读出来的地图、人在哪、有几行几列。输入 n、p 换关。",
    2: "地图由你的 `cell` 画出来，下面打出你的 `board_lines`。还不能走，输入 n、p 换关。",
    3: "可以走了！输入 w、a、s、d 一步一步走，推箱子。过关由前端自己数。",
    4: "“还差几个箱子”“过关”改由你的 `boxes_left` 和 `is_won` 说了算，过关自动进下一关。",
    5: "u 撤销一步、r 重来这一关都能用了。到这里就是一个完整的游戏，6 关都能玩。",
    6: "关卡改从 `levels.txt` 读。打开它，照着格式加一关，再运行看看。",
    7: "标题显示每关的名字和这次打开以后的最好成绩（由你的 `Level` 记）。",
    8: "最好成绩存进 `best.txt`，关掉再打开，成绩还在。",
}

# 网页版 play_web.py 每关多了什么（开发文档里接在 PLAY_NOTES 后面）
WEB_NOTES = {
    1: "网页画出你的 `new_game` 读出来的地图（墙、箱子、目标、人都是 `web/assets` 里的图片），右边列着你的函数和它们最近交回了什么；后面几关的是灰的，写着“第 N 关解锁”。",
    2: "每一格改由你的 `cell` 说画什么，点“画出来”看你的 `board_lines`。",
    3: "方向键或 W、A、S、D 走，按钮也能点。人和箱子怎么动，都是你的 `move` 算的。",
    4: "“还差几个箱子”和过关由你的 `boxes_left`、`is_won` 说了算，过关自动进下一关。",
    5: "“撤销”“重来”按钮解锁了。",
    6: "关卡从 `levels.txt` 读，自己加的关卡网页上也能玩。",
    7: "关卡名字和最好成绩显示在上面，由你的 `Level` 记。",
    8: "最好成绩存进 `best.txt`，关掉再打开还在。",
}

# 做完了想一想（PY: 和 CPP: 用 | 分开时，两门语言各一句）
CHALLENGES = {
    1: "如果关卡里有两个 '@'，你的 new_game 会把人放在哪一个？为什么？",
    2: "cell 里先看人还是先看箱子，顺序能不能反过来？什么时候会画错（真实的游戏里会有这种时候吗）？",
    3: "如果箱子前面又是一个箱子，能不能两个一起推？要改 move 的哪几行？（改完测试会有不通过的，想完改回来。）",
    4: "如果一个关卡的箱子比目标多，is_won 什么时候算过关？要不要管这种关卡？",
    5: "撤销是从开局重新走一遍。走了 100 步再撤销，要调用几次 move？有没有更快的办法？",
    6: "自己画一关加进 levels.txt：先在纸上想好怎么推，再运行 play.py 试试能不能过。",
    7: "set_best 为什么不让 0 和负数进来？如果让了，网页上会显示什么？",
    8: "如果有人改了 levels.txt，在中间插了一关，best.txt 里的成绩会对不上哪几关？怎么办？",
}

# verify：每关配参考答案，按这些按键玩一遍，输出里要有这些字
PLAYS = {
    1: [("n\np\nq\n", ["第 1/6 关", "人在", "再见"])],
    2: [("n\nq\n", ["第 2/6 关", "board_lines 交回", "再见"])],
    3: [("dddd\nq\n", ["过关", "再见"])],
    4: [("dddd\nq\n", ["第 1 关过关", "第 2/6 关", "再见"])],
    5: [("dd\nuu\nds\nr\ndddd\nq\n", ["走了 0 步", "第 1 关过关", "再见"])],
    6: [("dddd\nq\n", ["第 1 关过关", "第 2/6 关", "再见"])],
    7: [("dddd\nq\n", ["小试身手：最好 4 步", "再见"])],
    8: [("dddd\nq\n", ["成绩记下了：小试身手：最好 4 步", "再见"])],
}
# 最后一关配起始程序（load_pack 还没写）玩：要有这句提示，不能崩溃
PLAY_UNFINISHED = ("q\n", "先让 test_stage8.py 全部通过")
