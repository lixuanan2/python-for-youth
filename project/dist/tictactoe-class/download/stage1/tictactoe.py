# 井字棋·类版 —— 第 1 关：摆好一盘棋
# 你只改最下面“第 1 关：你来写”里的方法。
# 类名、方法名和参数不能改：老师的测试按这些名字检查。
# 写完运行 test_stage1.py 检查；全部通过再运行 play.py 玩。
#
# 棋盘还是 9 个字符，格子编号 0 到 8：
#
#      0 | 1 | 2
#     ---+---+---
#      3 | 4 | 5
#     ---+---+---
#      6 | 7 | 8
#
# 'X' 和 'O' 是棋子，'.' 是空格。Board("X...O....") 是 X 在 0 号格、O 在 4 号格的一盘棋。


class Board:

    # ===== 第 1 关：你来写 =====
    # 把下面方法里的 return 换成你的代码。现在的 return 只是占位，测试会不通过。

    def __init__(self, cells):
        # 给它：棋盘 cells（9 个字符）
        # 要做的：把 cells 放进这一盘的属性 cells，以后的方法都从它拿棋盘
        # 造的时候不检查：老师给的局面都是对的；改棋盘要走第 2 关的 set_cell 或 put
        # 例子：b = Board("X...O....") 造一盘 X 在 0 号格、O 在 4 号格的棋
        self.cells = "........."

    def get_cells(self):
        # 还给你：整盘棋，9 个字符
        # 例子：Board("X...O....").get_cells() 还 "X...O...."
        return ""

    def get_cell(self, i):
        # 给它：格子编号 i
        # 还给你：第 i 格是什么，'X'、'O' 或 '.'；i 不在 0 到 8 就还 '?'
        # 例子：Board("X...O....").get_cell(0) 还 'X'
        #       Board("X...O....").get_cell(1) 还 '.'
        #       Board("X...O....").get_cell(9) 还 '?'（没有第 9 格）
        return '?'

    def can_put(self, i):
        # 给它：格子编号 i
        # 还给你：第 i 格能不能下，能就是 True，不能就是 False
        # 能下要同时满足两条：i 在 0 到 8 之间；第 i 格是 '.'
        # 例子：Board("X...O....").can_put(1) 还 True
        #       Board("X...O....").can_put(0) 还 False（已经有子了）
        #       Board("X...O....").can_put(9) 还 False（没有第 9 格）
        return False
