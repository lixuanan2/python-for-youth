# 井字棋·类版：第一轮井字棋（tictactoe/）用类重做一遍，学完基础课第 32、33 课（类）以后做。
# 格式和 tictactoe/stages.py 一样（说明见那个文件的开头），多了这些：
#   PROJECT["class"]    学生写的类：名字、类的开头几行（py_open / cpp_open）、C++ 的结尾（cpp_close）
#   每个方法的 py_sig   缩进在类里：“    def can_put(self, i):”，参考答案和占位再缩进一层
#   cpp_name            C++ 的方法名（驼峰，比如 canPut）；Python 用 name
#   每条测试            (开局的棋盘, [(方法, 参数列表), …], 最后一个调用应该交回的, 中文说明)
#                       先 Board(开局的棋盘)，再按顺序调用；"str" 是 str(b)（C++ 是 b.toString()）。
#                       一条只比最后一个调用的结果：要查两样（比如 put 交回什么、下完棋盘是什么），就写两条。
# C++ 的字段（cpp_sig、cpp_body、cpp_stub、needs_cpp……）由 C++ 课填。

def ch(c):
    return ("c", c)


WEB_PY = ["play_web.py", "web/index.html", "web/assets/board.png", "web/assets/o.png", "web/assets/x.png"]


STAGES = [
    # ------------------------------------------------------------ 第 1 关
    {
        "id": 1,
        "title": "摆好一盘棋",
        "extra_py": WEB_PY,
        "minutes": "约 1 节课（45 分钟）：其中 15 分钟认识这个项目和类版的文件",
        "needs_py": ["32-classes 类（上）", "04-conditions 条件判断", "05-logic 逻辑运算", "12-string-basics 字符串基础（下标）"],
        "needs_cpp": [],
        "goal": "画好棋盘的图纸 Board：造的时候摆好一盘棋，能问整盘、问一格，还能问一格能不能下。",
        "functions": [
            {
                "name": "__init__",
                "cpp_name": "Board",
                "say": "造的时候把给的棋盘放进这一盘自己的盒子 cells。",
                "py_sig": "    def __init__(self, cells):",
                "doc": [
                    "给它：棋盘 cells（9 个字符）",
                    "要做的：把 cells 放进这一盘的属性 cells，以后的方法都从它拿棋盘",
                    "造的时候不检查：老师给的局面都是对的；改棋盘要走第 2 关的 set_cell 或 put",
                    "例子：b = Board(\"X...O....\") 造一盘 X 在 0 号格、O 在 4 号格的棋",
                ],
                "py_stub": ["        self.cells = \".........\""],
                "py_body": ["        self.cells = cells"],
            },
            {
                "name": "get_cells",
                "cpp_name": "getCells",
                "say": "getter：把整盘棋交出来，外面不直接碰 cells。",
                "py_sig": "    def get_cells(self):",
                "doc": [
                    "还给你：整盘棋，9 个字符",
                    "例子：Board(\"X...O....\").get_cells() 还 \"X...O....\"",
                ],
                "py_stub": ["        return \"\""],
                "py_body": ["        return self.cells"],
            },
            {
                "name": "get_cell",
                "cpp_name": "getCell",
                "say": "先查 i 在不在 0 到 8，不在就交回 '?'；在就交回那一格。",
                "py_sig": "    def get_cell(self, i):",
                "doc": [
                    "给它：格子编号 i",
                    "还给你：第 i 格是什么，'X'、'O' 或 '.'；i 不在 0 到 8 就还 '?'",
                    "例子：Board(\"X...O....\").get_cell(0) 还 'X'",
                    "      Board(\"X...O....\").get_cell(1) 还 '.'",
                    "      Board(\"X...O....\").get_cell(9) 还 '?'（没有第 9 格）",
                ],
                "py_stub": ["        return '?'"],
                "py_body": [
                    "        if i < 0 or i > 8:",
                    "            return '?'",
                    "        return self.cells[i]",
                ],
            },
            {
                "name": "can_put",
                "cpp_name": "canPut",
                "say": "和第一轮一样：先查 i 在不在 0 到 8，再看那一格是不是 '.'。棋盘从 self.cells 拿。",
                "py_sig": "    def can_put(self, i):",
                "doc": [
                    "给它：格子编号 i",
                    "还给你：第 i 格能不能下，能就是 True，不能就是 False",
                    "能下要同时满足两条：i 在 0 到 8 之间；第 i 格是 '.'",
                    "例子：Board(\"X...O....\").can_put(1) 还 True",
                    "      Board(\"X...O....\").can_put(0) 还 False（已经有子了）",
                    "      Board(\"X...O....\").can_put(9) 还 False（没有第 9 格）",
                ],
                "py_stub": ["        return False"],
                "py_body": [
                    "        if i < 0 or i > 8:",
                    "            return False",
                    "        return self.cells[i] == '.'",
                ],
            },
        ],
        "tests": [
            ("X...O....", [("get_cells", [])], "X...O....", "造的时候给的棋盘，get_cells 原样交回"),
            (".........", [("get_cells", [])], ".........", "空棋盘，get_cells 交回 9 个点"),
            ("X...O....", [("get_cell", [0])], ch("X"), "0 号格是 X"),
            ("X...O....", [("get_cell", [4])], ch("O"), "4 号格是 O"),
            ("X...O....", [("get_cell", [1])], ch("."), "1 号格是空的"),
            ("X...O....", [("get_cell", [9])], ch("?"), "没有 9 号格，交回 '?'"),
            ("X...O....", [("get_cell", [-1])], ch("?"), "没有 -1 号格，交回 '?'"),
            (".........", [("can_put", [4])], True, "空棋盘的 4 号格可以下"),
            ("X...O....", [("can_put", [1])], True, "1 号格空着，可以下"),
            ("X...O....", [("can_put", [0])], False, "0 号格已经有 X，不能下"),
            ("X...O....", [("can_put", [4])], False, "4 号格已经有 O，不能下"),
            ("XOXOXOXO.", [("can_put", [8])], True, "只剩 8 号格是空的，可以下"),
            (".........", [("can_put", [9])], False, "没有 9 号格，不能下"),
            (".........", [("can_put", [-1])], False, "没有 -1 号格，不能下"),
        ],
    },
    # ------------------------------------------------------------ 第 2 关
    {
        "id": 2,
        "title": "下一步棋",
        "extra_py": WEB_PY,
        "minutes": "约 1 节课",
        "needs_py": ["33-classes-2 类（下）", "05-logic 逻辑运算", "12-string-basics 字符串基础（切片）"],
        "needs_cpp": [],
        "goal": "写 setter：改一格，不合理就不改；再用它下一步棋，下没下成交回 True 或 False。",
        "before_py": ["**和第一轮不一样**：第一轮的 `put` 不查、交回一盘新棋盘；这回的 `put` 先查能不能下，改的是这一盘自己，交回的是下没下成。改棋盘都走 `set_cell`，检查只写在它里面。"],
        "functions": [
            {
                "name": "set_cell",
                "cpp_name": "setCell",
                "say": "setter：格子在 0 到 8、而且是棋子或 '.'，才用切片改那一格；不合理整个不改。",
                "py_sig": "    def set_cell(self, i, who):",
                "doc": [
                    "给它：格子编号 i，放什么 who",
                    "要做的：i 在 0 到 8、who 是 'X'、'O' 或 '.'，才把第 i 格改成 who；不然什么都不改",
                    "不交回东西",
                    "PY: 提示：字符串不能只改一个字，用第一轮的切片：前面 self.cells[:i]、who、后面 self.cells[i + 1:]",
                    "例子：空棋盘 set_cell(4, 'X') 以后，get_cells() 还 \"....X....\"",
                    "      set_cell(9, 'X')、set_cell(4, 'A') 都不改（没有第 9 格；'A' 不是棋子）",
                    "      set_cell(0, '.') 是把 0 号格擦掉",
                ],
                "py_stub": ["        return None"],
                "py_body": [
                    "        if i >= 0 and i <= 8 and (who == 'X' or who == 'O' or who == '.'):",
                    "            self.cells = self.cells[:i] + who + self.cells[i + 1:]",
                ],
            },
            {
                "name": "put",
                "cpp_name": "put",
                "say": "能下才下：先问 self.can_put(i)，下得了就 self.set_cell(i, who)，交回 True；下不了交回 False。",
                "py_sig": "    def put(self, i, who):",
                "doc": [
                    "给它：格子编号 i，棋子 who（只会是 'X' 或 'O'）",
                    "要做的：第 i 格能下，就把 who 放上去，还 True；不能下，什么都不改，还 False",
                    "PY: 提示：方法里叫这一只的另一个方法，也写 self 加点，比如 self.can_put(i)；放棋子用你的 set_cell",
                    "例子：b = Board(\"XO.......\")",
                    "      b.put(2, 'X') 还 True，之后 b.get_cells() 还 \"XOX......\"",
                    "      b.put(0, 'O') 还 False（0 号格已经有子），棋盘不变",
                ],
                "py_stub": ["        return False"],
                "py_body": [
                    "        if not self.can_put(i):",
                    "            return False",
                    "        self.set_cell(i, who)",
                    "        return True",
                ],
            },
        ],
        "tests": [
            (".........", [("set_cell", [4, ch("X")]), ("get_cells", [])], "....X....", "4 号格放 X"),
            ("X........", [("set_cell", [8, ch("O")]), ("get_cells", [])], "X.......O", "8 号格放 O，0 号格的 X 不动"),
            ("X........", [("set_cell", [0, ch(".")]), ("get_cells", [])], ".........", "放 '.' 就是把 0 号格擦掉"),
            (".........", [("set_cell", [9, ch("X")]), ("get_cells", [])], ".........", "没有 9 号格，不改"),
            (".........", [("set_cell", [-1, ch("O")]), ("get_cells", [])], ".........", "没有 -1 号格，不改"),
            (".........", [("set_cell", [4, ch("A")]), ("get_cells", [])], ".........", "'A' 不是棋子，不改"),
            ("XO.......", [("put", [2, ch("X")])], True, "2 号格空着，下得了，put 交回 True"),
            ("XO.......", [("put", [2, ch("X")]), ("get_cells", [])], "XOX......", "下完 2 号格是 X，别的格不变"),
            ("XO.......", [("put", [0, ch("O")])], False, "0 号格已经有 X，下不了，put 交回 False"),
            ("XO.......", [("put", [0, ch("O")]), ("get_cells", [])], "XO.......", "下不了就什么都不改"),
            (".........", [("put", [9, ch("X")])], False, "没有 9 号格，put 交回 False"),
            (".........", [("put", [0, ch("X")]), ("put", [4, ch("O")]), ("get_cells", [])], "X...O....", "同一盘连下两步"),
        ],
    },
    # ------------------------------------------------------------ 第 3 关
    {
        "id": 3,
        "title": "谁赢了",
        "extra_py": WEB_PY,
        "minutes": "约 1 节课",
        "needs_py": ["05-logic 逻辑运算（and）", "10-list-basics 列表基础", "11-list-loop 列表遍历", "33-classes-2 类（下）（方法里叫别的方法）"],
        "needs_cpp": [],
        "goal": "和第一轮一样，先写查“一条线”的方法，再用它查全部 8 条线，找出赢家。",
        "functions": [
            {
                "name": "line_owner",
                "cpp_name": "lineOwner",
                "say": "三格一样、而且不是 '.'，就还那一格的棋子；不然还 '.'。棋盘从 self.cells 拿。",
                "py_sig": "    def line_owner(self, a, b, c):",
                "doc": [
                    "给它：一条线上的三个格子编号 a、b、c",
                    "还给你：三格都是 'X' 就还 'X'，三格都是 'O' 就还 'O'，不然还 '.'",
                    "例子：Board(\"XXX......\").line_owner(0, 1, 2) 还 'X'",
                    "      Board(\"XXO......\").line_owner(0, 1, 2) 还 '.'",
                    "      Board(\"O..O..O..\").line_owner(0, 3, 6) 还 'O'",
                ],
                "py_stub": ["        return '.'"],
                "py_body": [
                    "        board = self.cells",
                    "        if board[a] != '.' and board[a] == board[b] and board[b] == board[c]:",
                    "            return board[a]",
                    "        return '.'",
                ],
            },
            {
                "name": "winner",
                "cpp_name": "winner",
                "say": "8 条线的 self.line_owner 结果放进一个列表，找出不是 '.' 的那个；都是 '.' 就是没人赢。",
                "py_sig": "    def winner(self):",
                "doc": [
                    "还给你：赢的一方 'X' 或 'O'；没人赢就还 '.'",
                    "一共 8 条线：横 0 1 2、3 4 5、6 7 8；竖 0 3 6、1 4 7、2 5 8；斜 0 4 8、2 4 6",
                    "PY: 提示：把 8 条线的 self.line_owner(…) 结果放进一个列表，再找出不是 '.' 的那个",
                    "例子：Board(\"OOO.X.X..\").winner() 还 'O'",
                    "      Board(\"X...X...X\").winner() 还 'X'",
                    "      Board(\"XOXXOOOXX\").winner() 还 '.'（下满了，平局）",
                ],
                "py_stub": ["        return '.'"],
                "py_body": [
                    "        owners = [self.line_owner(0, 1, 2), self.line_owner(3, 4, 5),",
                    "                  self.line_owner(6, 7, 8), self.line_owner(0, 3, 6),",
                    "                  self.line_owner(1, 4, 7), self.line_owner(2, 5, 8),",
                    "                  self.line_owner(0, 4, 8), self.line_owner(2, 4, 6)]",
                    "        result = '.'",
                    "        for w in owners:",
                    "            if w != '.':",
                    "                result = w",
                    "        return result",
                ],
            },
        ],
        "tests": [
            ("XXX......", [("line_owner", [0, 1, 2])], ch("X"), "0 1 2 三格都是 X"),
            ("XXO......", [("line_owner", [0, 1, 2])], ch("."), "0 1 2 不一样，没人占"),
            (".........", [("line_owner", [0, 1, 2])], ch("."), "三格都是空的，不算谁占"),
            ("O..O..O..", [("line_owner", [0, 3, 6])], ch("O"), "0 3 6 三格都是 O"),
            ("X...X...X", [("line_owner", [0, 4, 8])], ch("X"), "斜线 0 4 8 都是 X"),
            ("OOO.X.X..", [("winner", [])], ch("O"), "第一横排 O 赢"),
            ("...XXX.O.", [("winner", [])], ch("X"), "第二横排 X 赢"),
            ("O.XO.XX..", [("winner", [])], ch("."), "差一点但没人赢"),
            (".O..O..O.", [("winner", [])], ch("O"), "中间一竖 O 赢"),
            ("XO.XO.X..", [("winner", [])], ch("X"), "左边一竖 0 3 6 X 赢"),
            ("XXO.XO..O", [("winner", [])], ch("O"), "右边一竖 2 5 8 O 赢"),
            ("X...X...X", [("winner", [])], ch("X"), "斜线 0 4 8 X 赢"),
            ("..O.O.O..", [("winner", [])], ch("O"), "斜线 2 4 6 O 赢"),
            ("......XXX", [("winner", [])], ch("X"), "最下面一横排 X 赢"),
            ("XOXXOOOXX", [("winner", [])], ch("."), "下满了也没人赢，是平局"),
            (".........", [("winner", [])], ch("."), "空棋盘没人赢"),
        ],
    },
    # ------------------------------------------------------------ 第 4 关
    {
        "id": 4,
        "title": "下满没有、轮到谁、画出来",
        "extra_py": WEB_PY,
        "minutes": "约 1 节课；做完就能两个人对战，还能看到你的 __str__ 画的棋盘",
        "needs_py": ["08-loop-tally 累加和计数", "13-string-methods 字符串常用方法（count）", "30-files 读写文件（\"\\n\" 换行）", "33-classes-2 类（下）（__str__）"],
        "needs_cpp": [],
        "goal": "写两个和第一轮一样的小方法：下满了没有、轮到谁；再写 __str__，让 print 一盘棋时画出三行。",
        "functions": [
            {
                "name": "is_full",
                "cpp_name": "isFull",
                "say": "数一数还有几个 '.'，一个都没有就下满了。",
                "py_sig": "    def is_full(self):",
                "doc": [
                    "还给你：9 格都下满了吗（一个 '.' 都没有了）",
                    "例子：Board(\"XOXXOOOXX\").is_full() 还 True",
                    "      Board(\"XOXXOOOX.\").is_full() 还 False",
                ],
                "py_stub": ["        return False"],
                "py_body": ["        return self.cells.count('.') == 0"],
            },
            {
                "name": "turn",
                "cpp_name": "turn",
                "say": "X 先下：X 和 O 一样多就轮到 X，不然就轮到 O。",
                "py_sig": "    def turn(self):",
                "doc": [
                    "还给你：现在轮到谁下，'X' 或 'O'（可以放心：X 先下，两人轮流）",
                    "X 和 O 一样多，轮到 X；X 比 O 多一个，轮到 O",
                    "例子：Board(\".........\").turn() 还 'X'",
                    "      Board(\"X........\").turn() 还 'O'",
                ],
                "py_stub": ["        return 'X'"],
                "py_body": [
                    "        if self.cells.count('X') == self.cells.count('O'):",
                    "            return 'X'",
                    "        return 'O'",
                ],
            },
            {
                "name": "__str__",
                "cpp_name": "toString",
                "say": "三段切片，中间用 \"\\n\" 接起来：print(b) 出来就是三行。",
                "py_sig": "    def __str__(self):",
                "doc": [
                    "还给你：这盘棋画成三行，每行三个字符，行和行之间是 \"\\n\"",
                    "PY: print(b) 和 str(b) 用的都是它（第 33 课）",
                    "PY: 例子：str(Board(\"X.O.X...O\")) 还 \"X.O\\n.X.\\n..O\"",
                    "PY:       str(Board(\".........\")) 还 \"...\\n...\\n...\"",
                ],
                "py_stub": ["        return \"\""],
                "py_body": ["        return self.cells[0:3] + \"\\n\" + self.cells[3:6] + \"\\n\" + self.cells[6:9]"],
            },
        ],
        "tests": [
            (".........", [("is_full", [])], False, "空棋盘没下满"),
            ("XOXXOOOXX", [("is_full", [])], True, "9 格都有子，下满了"),
            ("XOXXOOOX.", [("is_full", [])], False, "还剩 8 号格，没下满"),
            (".OXXOOOXX", [("is_full", [])], False, "还剩 0 号格，没下满"),
            (".........", [("turn", [])], ch("X"), "开局 X 先下"),
            ("X........", [("turn", [])], ch("O"), "X 下了一步，轮到 O"),
            ("XO.......", [("turn", [])], ch("X"), "一人一步，轮到 X"),
            ("X.O.X....", [("turn", [])], ch("O"), "X 两步、O 一步，轮到 O"),
            ("XOXOXO...", [("turn", [])], ch("X"), "各三步，轮到 X"),
            ("X.O.X...O", [("str", [])], "X.O\n.X.\n..O", "画成三行，中间是 \\n"),
            (".........", [("str", [])], "...\n...\n...", "空棋盘画出来是三行点"),
            ("X........", [("put", [4, ch("O")]), ("str", [])], "X..\n.O.\n...", "下了一步以后再画，画的是现在的样子"),
        ],
    },
    # ------------------------------------------------------------ 第 5 关
    {
        "id": 5,
        "title": "电脑来下",
        "extra_py": WEB_PY,
        "minutes": "约 1 节课；两个方法，做完就能和电脑下",
        "needs_py": ["06-for-loop for 循环", "32-classes 类（上）（再造一个）", "33-classes-2 类（下）（方法里叫别的方法）"],
        "needs_cpp": [],
        "goal": "先写“试一格”：下这一格会不会赢，试的时候再造一盘，原来这盘不动；再用它让电脑下棋：能赢就赢，该堵就堵，不然下第一个空格。",
        "before_py": ["**小心**：试着下的时候要再造一盘：`Board(self.cells)`。直接拿 `self` 来试的话，试的和真的是同一盘（第 32 课 `c = a` 是同一只），一试就把真的棋盘改掉了。测试会查 `computer_move` 以后棋盘没变。"],
        "functions": [
            {
                "name": "wins_with",
                "cpp_name": "winsWith",
                "say": "在再造的一盘上试：放上去，看它的 winner 是不是 who。原来这盘不动。",
                "py_sig": "    def wins_with(self, i, who):",
                "doc": [
                    "给它：格子编号 i，棋子 who",
                    "还给你：who 下在第 i 格，会不会马上赢，True 或 False；这一盘棋不变",
                    "PY: 提示：用 Board(self.cells) 再造一盘，在新的那盘上 put，再看它的 winner() 是不是 who",
                    "例子：b = Board(\"XX.OO....\")，b.wins_with(2, 'X') 还 True，b.wins_with(5, 'X') 还 False",
                    "      试完以后 b.get_cells() 还是 \"XX.OO....\"",
                ],
                "py_stub": ["        return False"],
                "py_body": [
                    "        test = Board(self.cells)",
                    "        test.put(i, who)",
                    "        return test.winner() == who",
                ],
            },
            {
                "name": "computer_move",
                "cpp_name": "computerMove",
                "say": "和第一轮一样三段：能赢就赢、该堵就堵、下第一个空格。试一格就用 self.wins_with。",
                "reveal": [("先看自己是谁", 5), ("能赢就赢", 4), ("该堵就堵", 4), ("下第一个空格", 4)],
                "py_sig": "    def computer_move(self):",
                "doc": [
                    "还给你：电脑要下的格子编号（0 到 8）；不改这一盘棋",
                    "规则和第一轮一样，按顺序：1. 自己下哪一格就赢，下那格；2. 对方下哪一格就赢，堵那格；3. 不然下编号最小的空格",
                    "PY: 提示：用 self.turn() 知道自己是谁；“下这一格会不会赢”就问你的 wins_with",
                    "例子：b = Board(\"XX.OO....\")，b.computer_move() 还 2（轮到 X，下 2 就赢）",
                    "      b = Board(\"XX..O....\")，b.computer_move() 还 2（轮到 O，堵住 2）",
                    "      b = Board(\"X........\")，b.computer_move() 还 1（下第一个空格）",
                ],
                "py_stub": ["        return -1"],
                "py_body": [
                    "        me = self.turn()",
                    "        other = 'X'",
                    "        if me == 'X':",
                    "            other = 'O'",
                    "        move = -1",
                    "        for i in range(9):",
                    "            if move == -1 and self.can_put(i):",
                    "                if self.wins_with(i, me):",
                    "                    move = i",
                    "        for i in range(9):",
                    "            if move == -1 and self.can_put(i):",
                    "                if self.wins_with(i, other):",
                    "                    move = i",
                    "        for i in range(9):",
                    "            if move == -1 and self.can_put(i):",
                    "                move = i",
                    "        return move",
                ],
            },
        ],
        "tests": [
            ("XX.OO....", [("wins_with", [2, ch("X")])], True, "X 下 2 号格，横排 0 1 2 连成，会赢"),
            ("XX.OO....", [("wins_with", [5, ch("X")])], False, "X 下 5 号格不会赢"),
            ("XX.OO....", [("wins_with", [5, ch("O")])], True, "O 下 5 号格，横排 3 4 5 连成，会赢"),
            ("XX.OO....", [("wins_with", [2, ch("X")]), ("get_cells", [])], "XX.OO....", "wins_with 只是试一试，这一盘不能变"),
            ("XX.OO....", [("computer_move", [])], 2, "轮到 X：下 2 号格就赢"),
            ("OO.XX.X..", [("computer_move", [])], 2, "轮到 O：下 2 号格就赢"),
            ("XX..O....", [("computer_move", [])], 2, "轮到 O：X 下 2 号格就赢了，要堵住 2"),
            ("X...X..O.", [("computer_move", [])], 8, "轮到 O：要堵住斜线的 8 号格"),
            ("XX.OO.X..", [("computer_move", [])], 5, "轮到 O：自己能赢（5 号格）比堵对方（2 号格）更要紧"),
            ("X........", [("computer_move", [])], 1, "没有要赢、要堵的：下第一个空格"),
            (".........", [("computer_move", [])], 0, "空棋盘：下 0 号格"),
            ("XOXOX....", [("computer_move", [])], 6, "轮到 O：X 下 6 或 8 都会赢，先堵编号小的 6"),
            ("XX.OO....", [("computer_move", []), ("get_cells", [])], "XX.OO....", "computer_move 只是选一格，这一盘不能变"),
            ("XX..O....", [("computer_move", []), ("get_cells", [])], "XX..O....", "堵的时候也是试着下，这一盘不能变"),
        ],
    },
]


# ---------------------------------------------------------------- 整个项目

PROJECT = {
    "title": "井字棋·类版",
    "module": "tictactoe",  # 学生改的文件：tictactoe.py；里面是 class Board
    "lead": "同一个井字棋，这回用类来写：一盘棋是一张图纸 Board 造出来的，能下、能判输赢、能画出来，最后和电脑下。分 5 关，规则和第一轮一样。",
    "start": {"python": "33-classes-2", "cpp": "33-classes-2"},
    "class": {
        "name": "Board",
        "py_open": ["class Board:"],
        "cpp_open": ["class Board {", "private:", "    string cells;", "public:"],
        "cpp_close": ["};"],
    },
    "class_note_py": [
        "## 一盘棋是一个 Board",
        "",
        "规则和第一轮井字棋一样，建议先做完第一轮。这回不再到处传棋盘字符串：",
        "",
        "- `class Board:` 是一张图纸，`Board(\"X...O....\")` 照它造一盘棋，造的时候把棋盘放进这一盘的属性 `cells`。",
        "- 你要写的都是 `Board` 的方法，第一个参数是 `self`，就是“这一盘”。",
        "- 外面只用方法：读棋盘用 `get_cells`、`get_cell`，改棋盘用 `set_cell`、`put`。老师的测试和前端也只用方法，不直接碰 `cells`。",
        "- 造的时候老师给的局面都是对的；改棋盘要走 `set_cell` 或 `put`，检查只写在 `set_cell` 里。",
        "",
    ],
}

BOARD_PICTURE = [
    "棋盘还是 9 个字符，格子编号 0 到 8：",
    "",
    "     0 | 1 | 2",
    "    ---+---+---",
    "     3 | 4 | 5",
    "    ---+---+---",
    "     6 | 7 | 8",
    "",
    "'X' 和 'O' 是棋子，'.' 是空格。Board(\"X...O....\") 是 X 在 0 号格、O 在 4 号格的一盘棋。",
]

FILES_PY = [("`play_web.py`、`web/`", "网页版前端，每关都有：在浏览器里看你的方法做了什么，每做完一关多一样东西；`web/` 是它的网页和图片")]

PLAY_NOTES = {
    1: "第 1 关能做的不多：输入格子编号，看你的 `get_cell` 和 `can_put` 怎么说。棋盘是老师的 play.py 用你的 `get_cell` 一格一格画的。",
    2: "两个人可以轮流下了，棋子是你的 `put` 放上去的，但程序还不会判断输赢。",
    3: "两个人可以对战了，有人连成一条线就结束。",
    4: "轮到谁、下满没有，都用你自己写的方法来管了。棋盘下面多了几行“你写的 __str__ 交回”，就是 `print(b)` 打出来的。",
    5: "选 2 或 3 就可以和电脑下！试试能不能赢它。",
}

WEB_NOTES = {
    1: "每一格都标出你的 `can_put` 说能不能下（✓ 能下，✗ 不能下），还能试试棋盘外面的 -1 号、9 号格。"
       "右边列着你的方法，每调用一次就写出它还了什么；后面几关的是灰的，写着“第 N 关解锁”。"
       "网页和 `play.py` 用的是同一个 Board，换个画面，你的代码一行都不用改。",
    2: "点格子就能下棋，棋子是你的 `put` 放上去的（`put` 里又用了你的 `set_cell`）。两个人轮流下，还不会判断输赢。",
    3: "连成一条线就赢：`winner` 说谁赢了，`line_owner` 找出那条线，网页让它亮起来，还会记比分。",
    4: "“轮到 X”“平局”改由你的 `turn` 和 `is_full` 说了算。",
    5: "“你先下”“电脑先下”两个按钮解锁了：电脑的每一步都是你的 `computer_move` 选的。",
}

CHALLENGES = {
    1: "get_cell 碰上没有的格子交回 '?'，can_put 交回 False。为什么一个交回 '?'、一个交回 False？换过来行不行？",
    2: "如果 put 不先问 can_put，直接 set_cell，会怎样？下在已经有子的格子上试试（set_cell 只查格子号和棋子，不查那一格空不空）。",
    3: "如果棋盘上 X 和 O 都连成了一条线（真实对局不会这样），你的 winner 会还谁？为什么？",
    4: "把 __str__ 改成画第一轮终端版那样带 | 和 --- 的棋盘，测试会怎样？为什么老师的测试只要最朴素的三行？（想完改回来。）",
    5: "把 wins_with 里再造一盘的那一行，改成直接拿 self 来试，再跑测试，哪几条不过了？为什么？（想完改回来。）",
}

# verify：每关配参考答案，按这些按键玩一遍，输出里要有这些字
PLAYS = {
    1: [("1\n0\n4\n9\n-1\nabc\nq\n", ["还 True", "还 False", "还 '?'"])],
    2: [("0\n1\n2\n3\n4\n5\n6\n7\n8\nn\n", ["下满了", "再见"])],
    3: [("0\n3\n1\n4\n2\nn\n", ["X 赢了", "再见"])],
    4: [("0\n1\n2\n4\n3\n5\n7\n6\n8\nn\n", ["平局", "你写的 __str__ 交回", "再见"]),
        ("0\n3\n1\n4\n2\ny\n4\n0\n8\n1\n2\n6\n3\nn\n", ["X 赢了", "比分", "再见"])],
    5: [("1\n0\n3\n1\n4\n2\nn\n", ["X 赢了", "再见"]),
        ("2\n" + "0\n1\n2\n3\n4\n5\n6\n7\n8\n" * 3 + "n\n", ["电脑下在", "再见"]),
        ("3\n" + "0\n1\n2\n3\n4\n5\n6\n7\n8\n" * 3 + "n\n", ["电脑下在", "再见"])],
}
# 最后一关配起始程序（电脑还不会下）玩：按这些键，要有这句提示，不能崩溃
PLAY_UNFINISHED = ("3\nn\n", "这一格不能下")
