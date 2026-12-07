# 仓库小帮手 —— 第 2 关：画出来
# 你只改最下面“第 2 关：你来写”里的函数。
# 函数名和参数不能改：老师的测试按这些名字检查。
# 写完运行 test_stage2.py 检查；全部通过再运行 play.py 玩。
#
# 地图是一张字符画，一个字符一格。下面这张叫“关卡 A”，测试里也用它：
#
#     #######      '#' 墙     ' ' 空地    '.' 目标
#     #     #      '$' 箱子   '*' 箱子在目标上
#     #  $  #      '@' 人     '+' 人站在目标上
#     #  @  #
#     #  $. #      方向：'U' 上  'D' 下  'L' 左  'R' 右
#     #  $# #
#     #######
#
# 关卡 A 有 7 行、7 列。第几行第几列都从 0 数：人在第 3 行第 3 列。把每个箱子都推到目标上，就过关。


# ===== 老师写好的，不用改 =====
# 第 7 关 __str__ 要拼的几段中文：直接用这几个名字，不用自己打中文
NOT_YET = "：还没过"
BEST_WORD = "：最好 "
STEPS_WORD = " 步"


# ===== 老师写好的：前几关的参考答案，不用改 =====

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


# ===== 第 2 关：你来写 =====
# 把下面函数里的 return 换成你的代码。现在的 return 只是占位，测试会不通过。

def cell(game, r, c):
    # 给它：一盘游戏 game，第 r 行第 c 列
    # 还给你：这一格画出来的字符：人 '@'、箱子 '$'，没有人和箱子就是地面 '#'、'.'、' '
    # 人站在目标上画 '+'，箱子在目标上画 '*'；地图外面（r、c 不在范围里）算空地 ' '
    # 例子：关卡 ["#####", "#@$.#", "#####"] 开局，cell(game, 1, 1) 还 '@'，cell(game, 1, 2) 还 '$'
    #       cell(game, -1, 0) 还 ' '（地图外面）
    return ' '


def board_lines(game):
    # 给它：一盘游戏 game
    # 还给你：整张地图画出来的样子：字符串列表，一行一个字符串，每行都是 game["cols"] 个字符
    # 例子：开局画出来就是关卡本身；短的行后面补空格
    return []
