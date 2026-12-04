# 井字棋·类版 —— 第 1 到 5 关的参考答案（老师用，不要发给学生）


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

    def set_cell(self, i, who):
        # 给它：格子编号 i，放什么 who
        # 要做的：i 在 0 到 8、who 是 'X'、'O' 或 '.'，才把第 i 格改成 who；不然什么都不改
        # 不交回东西
        # 提示：字符串不能只改一个字，用第一轮的切片：前面 self.cells[:i]、who、后面 self.cells[i + 1:]
        # 例子：空棋盘 set_cell(4, 'X') 以后，get_cells() 还 "....X...."
        #       set_cell(9, 'X')、set_cell(4, 'A') 都不改（没有第 9 格；'A' 不是棋子）
        #       set_cell(0, '.') 是把 0 号格擦掉
        if i >= 0 and i <= 8 and (who == 'X' or who == 'O' or who == '.'):
            self.cells = self.cells[:i] + who + self.cells[i + 1:]

    def put(self, i, who):
        # 给它：格子编号 i，棋子 who（只会是 'X' 或 'O'）
        # 要做的：第 i 格能下，就把 who 放上去，还 True；不能下，什么都不改，还 False
        # 提示：方法里叫这一只的另一个方法，也写 self 加点，比如 self.can_put(i)；放棋子用你的 set_cell
        # 例子：b = Board("XO.......")
        #       b.put(2, 'X') 还 True，之后 b.get_cells() 还 "XOX......"
        #       b.put(0, 'O') 还 False（0 号格已经有子），棋盘不变
        if not self.can_put(i):
            return False
        self.set_cell(i, who)
        return True

    def line_owner(self, a, b, c):
        # 给它：一条线上的三个格子编号 a、b、c
        # 还给你：三格都是 'X' 就还 'X'，三格都是 'O' 就还 'O'，不然还 '.'
        # 例子：Board("XXX......").line_owner(0, 1, 2) 还 'X'
        #       Board("XXO......").line_owner(0, 1, 2) 还 '.'
        #       Board("O..O..O..").line_owner(0, 3, 6) 还 'O'
        board = self.cells
        if board[a] != '.' and board[a] == board[b] and board[b] == board[c]:
            return board[a]
        return '.'

    def winner(self):
        # 还给你：赢的一方 'X' 或 'O'；没人赢就还 '.'
        # 一共 8 条线：横 0 1 2、3 4 5、6 7 8；竖 0 3 6、1 4 7、2 5 8；斜 0 4 8、2 4 6
        # 提示：把 8 条线的 self.line_owner(…) 结果放进一个列表，再找出不是 '.' 的那个
        # 例子：Board("OOO.X.X..").winner() 还 'O'
        #       Board("X...X...X").winner() 还 'X'
        #       Board("XOXXOOOXX").winner() 还 '.'（下满了，平局）
        owners = [self.line_owner(0, 1, 2), self.line_owner(3, 4, 5),
                  self.line_owner(6, 7, 8), self.line_owner(0, 3, 6),
                  self.line_owner(1, 4, 7), self.line_owner(2, 5, 8),
                  self.line_owner(0, 4, 8), self.line_owner(2, 4, 6)]
        result = '.'
        for w in owners:
            if w != '.':
                result = w
        return result

    def is_full(self):
        # 还给你：9 格都下满了吗（一个 '.' 都没有了）
        # 例子：Board("XOXXOOOXX").is_full() 还 True
        #       Board("XOXXOOOX.").is_full() 还 False
        return self.cells.count('.') == 0

    def turn(self):
        # 还给你：现在轮到谁下，'X' 或 'O'（可以放心：X 先下，两人轮流）
        # X 和 O 一样多，轮到 X；X 比 O 多一个，轮到 O
        # 例子：Board(".........").turn() 还 'X'
        #       Board("X........").turn() 还 'O'
        if self.cells.count('X') == self.cells.count('O'):
            return 'X'
        return 'O'

    def __str__(self):
        # 还给你：这盘棋画成三行，每行三个字符，行和行之间是 "\n"
        # print(b) 和 str(b) 用的都是它（第 33 课）
        # 例子：str(Board("X.O.X...O")) 还 "X.O\n.X.\n..O"
        #       str(Board(".........")) 还 "...\n...\n..."
        return self.cells[0:3] + "\n" + self.cells[3:6] + "\n" + self.cells[6:9]

    def wins_with(self, i, who):
        # 给它：格子编号 i，棋子 who
        # 还给你：who 下在第 i 格，会不会马上赢，True 或 False；这一盘棋不变
        # 提示：用 Board(self.cells) 再造一盘，在新的那盘上 put，再看它的 winner() 是不是 who
        # 例子：b = Board("XX.OO....")，b.wins_with(2, 'X') 还 True，b.wins_with(5, 'X') 还 False
        #       试完以后 b.get_cells() 还是 "XX.OO...."
        test = Board(self.cells)
        test.put(i, who)
        return test.winner() == who

    def computer_move(self):
        # 还给你：电脑要下的格子编号（0 到 8）；不改这一盘棋
        # 规则和第一轮一样，按顺序：1. 自己下哪一格就赢，下那格；2. 对方下哪一格就赢，堵那格；3. 不然下编号最小的空格
        # 提示：用 self.turn() 知道自己是谁；“下这一格会不会赢”就问你的 wins_with
        # 例子：b = Board("XX.OO....")，b.computer_move() 还 2（轮到 X，下 2 就赢）
        #       b = Board("XX..O....")，b.computer_move() 还 2（轮到 O，堵住 2）
        #       b = Board("X........")，b.computer_move() 还 1（下第一个空格）
        me = self.turn()
        other = 'X'
        if me == 'X':
            other = 'O'
        move = -1
        for i in range(9):
            if move == -1 and self.can_put(i):
                if self.wins_with(i, me):
                    move = i
        for i in range(9):
            if move == -1 and self.can_put(i):
                if self.wins_with(i, other):
                    move = i
        for i in range(9):
            if move == -1 and self.can_put(i):
                move = i
        return move
