# 井字棋·类版 —— 第 1 到 1 关的参考答案（老师用，不要发给学生）


class Board:
    # ===== 参考答案 =====

    def __init__(self, cells):
        # 给它：棋盘 cells（9 个字符）
        # 要做的：把 cells 放进这一盘的属性 cells，以后的方法都从它拿棋盘
        # 造的时候不检查：老师给的局面都是对的；改棋盘要走第 2 关的 set_cell 或 put
        # 例子：b = Board("X...O....") 造一盘 X 在 0 号格、O 在 4 号格的棋
        self.cells = cells

    def get_cells(self):
        # 还给你：整盘棋，9 个字符
        # 例子：Board("X...O....").get_cells() 还 "X...O...."
        return self.cells

    def get_cell(self, i):
        # 给它：格子编号 i
        # 还给你：第 i 格是什么，'X'、'O' 或 '.'；i 不在 0 到 8 就还 '?'
        # 例子：Board("X...O....").get_cell(0) 还 'X'
        #       Board("X...O....").get_cell(1) 还 '.'
        #       Board("X...O....").get_cell(9) 还 '?'（没有第 9 格）
        if i < 0 or i > 8:
            return '?'
        return self.cells[i]

    def can_put(self, i):
        # 给它：格子编号 i
        # 还给你：第 i 格能不能下，能就是 True，不能就是 False
        # 能下要同时满足两条：i 在 0 到 8 之间；第 i 格是 '.'
        # 例子：Board("X...O....").can_put(1) 还 True
        #       Board("X...O....").can_put(0) 还 False（已经有子了）
        #       Board("X...O....").can_put(9) 还 False（没有第 9 格）
        if i < 0 or i > 8:
            return False
        return self.cells[i] == '.'
