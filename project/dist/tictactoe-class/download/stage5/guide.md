# 井字棋·类版：开发文档（Python）

## 我们要做什么

同一个井字棋，这回用类来写：一盘棋是一张图纸 Board 造出来的，能下、能判输赢、能画出来，最后和电脑下。分 5 关，规则和第一轮一样。

**开始之前**：先学完基础课件的第 33 课 类（下）（`33-classes-2`），才能做第 1 关。每关还要先学完哪几课，见下面的表。

```
棋盘还是 9 个字符，格子编号 0 到 8：

     0 | 1 | 2
    ---+---+---
     3 | 4 | 5
    ---+---+---
     6 | 7 | 8

'X' 和 'O' 是棋子，'.' 是空格。Board("X...O....") 是 X 在 0 号格、O 在 4 号格的一盘棋。
```

## 一盘棋是一个 Board

规则和第一轮井字棋一样，建议先做完第一轮。这回不再到处传棋盘字符串：

- `class Board:` 是一张图纸，`Board("X...O....")` 照它造一盘棋，造的时候把棋盘放进这一盘的属性 `cells`。
- 你要写的都是 `Board` 的方法，第一个参数是 `self`，就是“这一盘”。
- 外面只用方法：读棋盘用 `get_cells`、`get_cell`，改棋盘用 `set_cell`、`put`。老师的测试和前端也只用方法，不直接碰 `cells`。
- 造的时候老师给的局面都是对的；改棋盘要走 `set_cell` 或 `put`，检查只写在 `set_cell` 里。

## 一关一关来

| 关 | 做什么 | 要写的方法 | 要先学完 |
| --- | --- | --- | --- |
| 1 | 摆好一盘棋 | `__init__`、`get_cells`、`get_cell`、`can_put` | 32-classes、04-conditions、05-logic、12-string-basics |
| 2 | 下一步棋 | `set_cell`、`put` | 33-classes-2、05-logic、12-string-basics |
| 3 | 谁赢了 | `line_owner`、`winner` | 05-logic、10-list-basics、11-list-loop、33-classes-2 |
| 4 | 下满没有、轮到谁、画出来 | `is_full`、`turn`、`__str__` | 08-loop-tally、13-string-methods、30-files、33-classes-2 |
| 5 | 电脑来下 | `wins_with`、`computer_move` | 06-for-loop、32-classes、33-classes-2 |

类名、方法名和参数必须照这份文档写，一个字母也不能改：老师的测试按这些名字检查。

## 每关的文件夹

每关一个文件夹（`stage1` 到 `stage5`），老师用 U 盘发。打开哪一关，就用编辑器打开那一个文件夹。

| 文件 | 谁写 | 做什么 |
| --- | --- | --- |
| `tictactoe.py` | **你** | 只改最下面“第 N 关：你来写”的部分；上面是前几关的参考答案，可以看、不用改 |
| `test_stageN.py` | 老师 | 检查你写对没有 |
| `play.py` | 老师 | 测试全过以后用来玩 |
| `play_web.py`、`web/` | 老师 | 网页版前端，每关都有：在浏览器里看你的方法做了什么，每做完一关多一样东西；`web/` 是它的网页和图片 |
| `guide.md` | 老师 | 就是这份开发文档 |

## 怎么运行测试

任选一种（下面的 N 换成第几关）：

- **PyCharm**：File → Open，选 `stageN` 文件夹。左边右键 `test_stageN.py` → Run。
- **VS Code**：File → Open Folder，选这个文件夹。打开 `test_stageN.py`，点右上角的 ▶（Run Python File）。要先装好 Python 扩展。
- **IDLE**：打开 `test_stageN.py`，按 F5。
- **命令行**：在这个文件夹的地址栏里输入 `cmd` 回车，再输入 `python test_stageN.py`（不行就试 `py test_stageN.py`）。

怎么看结果：每条测试两行，第二行后面是 `ok` 或 `FAIL`。最后一行是 `OK` 就是全部通过；是 `FAILED (failures=3)` 就是有 3 条没通过，往上找 `FAIL`，看中文说明和 `AssertionError` 后面“你的 != 应该的”。

如果出现 `ImportError` 或 `NameError`：多半是函数名写错了，或者 `tictactoe.py` 不在同一个文件夹里。

不要在文件夹窗口里双击 `.py` 文件：窗口会一闪就关，看不到结果。用编辑器打开再运行。

## 第 1 关：摆好一盘棋

画好棋盘的图纸 Board：造的时候摆好一盘棋，能问整盘、问一格，还能问一格能不能下。

- **要先学完**：32-classes（类（上））、04-conditions（条件判断）、05-logic（逻辑运算）、12-string-basics（字符串基础（下标））
- **大约要多久**：约 1 节课（45 分钟）：其中 15 分钟认识这个项目和类版的文件
- **文件夹**：`stage1`，测试是 `test_stage1.py`

### `__init__`

```python
def __init__(self, cells):
```

- 给它：棋盘 cells（9 个字符）
- 要做的：把 cells 放进这一盘的属性 cells，以后的方法都从它拿棋盘
- 造的时候不检查：老师给的局面都是对的；改棋盘要走第 2 关的 set_cell 或 put

例子：

- `b = Board("X...O....") 造一盘 X 在 0 号格、O 在 4 号格的棋`

### `get_cells`

```python
def get_cells(self):
```

- 还给你：整盘棋，9 个字符

例子：

- `Board("X...O....").get_cells() 还 "X...O...."`

### `get_cell`

```python
def get_cell(self, i):
```

- 给它：格子编号 i
- 还给你：第 i 格是什么，'X'、'O' 或 '.'；i 不在 0 到 8 就还 '?'

例子：

- `Board("X...O....").get_cell(0) 还 'X'`
- `Board("X...O....").get_cell(1) 还 '.'`
- `Board("X...O....").get_cell(9) 还 '?'`：没有第 9 格

### `can_put`

```python
def can_put(self, i):
```

- 给它：格子编号 i
- 还给你：第 i 格能不能下，能就是 True，不能就是 False
- 能下要同时满足两条：i 在 0 到 8 之间；第 i 格是 '.'

例子：

- `Board("X...O....").can_put(1) 还 True`
- `Board("X...O....").can_put(0) 还 False`：已经有子了
- `Board("X...O....").can_put(9) 还 False`：没有第 9 格

**测试全过以后**：运行 `play.py`。第 1 关能做的不多：输入格子编号，看你的 `get_cell` 和 `can_put` 怎么说。棋盘是老师的 play.py 用你的 `get_cell` 一格一格画的。

**网页版**：运行 `play_web.py`，浏览器会打开一个网页。每一格都标出你的 `can_put` 说能不能下（✓ 能下，✗ 不能下），还能试试棋盘外面的 -1 号、9 号格。右边列着你的方法，每调用一次就写出它还了什么；后面几关的是灰的，写着“第 N 关解锁”。网页和 `play.py` 用的是同一个 Board，换个画面，你的代码一行都不用改。

**做完了？想一想**：get_cell 碰上没有的格子交回 '?'，can_put 交回 False。为什么一个交回 '?'、一个交回 False？换过来行不行？

## 第 2 关：下一步棋

写 setter：改一格，不合理就不改；再用它下一步棋，下没下成交回 True 或 False。

- **要先学完**：33-classes-2（类（下））、05-logic（逻辑运算）、12-string-basics（字符串基础（切片））
- **大约要多久**：约 1 节课
- **文件夹**：`stage2`，测试是 `test_stage2.py`

**和第一轮不一样**：第一轮的 `put` 不查、交回一盘新棋盘；这回的 `put` 先查能不能下，改的是这一盘自己，交回的是下没下成。改棋盘都走 `set_cell`，检查只写在它里面。

### `set_cell`

```python
def set_cell(self, i, who):
```

- 给它：格子编号 i，放什么 who
- 要做的：i 在 0 到 8、who 是 'X'、'O' 或 '.'，才把第 i 格改成 who；不然什么都不改
- 不交回东西
- 提示：字符串不能只改一个字，用第一轮的切片：前面 self.cells[:i]、who、后面 self.cells[i + 1:]

例子：

- `空棋盘 set_cell(4, 'X') 以后，get_cells() 还 "....X...."`
- `set_cell(9, 'X')、set_cell(4, 'A') 都不改`：没有第 9 格；'A' 不是棋子
- `set_cell(0, '.') 是把 0 号格擦掉`

### `put`

```python
def put(self, i, who):
```

- 给它：格子编号 i，棋子 who（只会是 'X' 或 'O'）
- 要做的：第 i 格能下，就把 who 放上去，还 True；不能下，什么都不改，还 False
- 提示：方法里叫这一只的另一个方法，也写 self 加点，比如 self.can_put(i)；放棋子用你的 set_cell

例子：

- `b = Board("XO.......")`
- `b.put(2, 'X') 还 True，之后 b.get_cells() 还 "XOX......"`
- `b.put(0, 'O') 还 False（0 号格已经有子），棋盘不变`

**测试全过以后**：运行 `play.py`。两个人可以轮流下了，棋子是你的 `put` 放上去的，但程序还不会判断输赢。

**网页版**：运行 `play_web.py`，浏览器会打开一个网页。点格子就能下棋，棋子是你的 `put` 放上去的（`put` 里又用了你的 `set_cell`）。两个人轮流下，还不会判断输赢。

**做完了？想一想**：如果 put 不先问 can_put，直接 set_cell，会怎样？下在已经有子的格子上试试（set_cell 只查格子号和棋子，不查那一格空不空）。

## 第 3 关：谁赢了

和第一轮一样，先写查“一条线”的方法，再用它查全部 8 条线，找出赢家。

- **要先学完**：05-logic（逻辑运算（and））、10-list-basics（列表基础）、11-list-loop（列表遍历）、33-classes-2（类（下）（方法里叫别的方法））
- **大约要多久**：约 1 节课
- **文件夹**：`stage3`，测试是 `test_stage3.py`

### `line_owner`

```python
def line_owner(self, a, b, c):
```

- 给它：一条线上的三个格子编号 a、b、c
- 还给你：三格都是 'X' 就还 'X'，三格都是 'O' 就还 'O'，不然还 '.'

例子：

- `Board("XXX......").line_owner(0, 1, 2) 还 'X'`
- `Board("XXO......").line_owner(0, 1, 2) 还 '.'`
- `Board("O..O..O..").line_owner(0, 3, 6) 还 'O'`

### `winner`

```python
def winner(self):
```

- 还给你：赢的一方 'X' 或 'O'；没人赢就还 '.'
- 一共 8 条线：横 0 1 2、3 4 5、6 7 8；竖 0 3 6、1 4 7、2 5 8；斜 0 4 8、2 4 6
- 提示：把 8 条线的 self.line_owner(…) 结果放进一个列表，再找出不是 '.' 的那个

例子：

- `Board("OOO.X.X..").winner() 还 'O'`
- `Board("X...X...X").winner() 还 'X'`
- `Board("XOXXOOOXX").winner() 还 '.'`：下满了，平局

**测试全过以后**：运行 `play.py`。两个人可以对战了，有人连成一条线就结束。

**网页版**：运行 `play_web.py`，浏览器会打开一个网页。连成一条线就赢：`winner` 说谁赢了，`line_owner` 找出那条线，网页让它亮起来，还会记比分。

**做完了？想一想**：如果棋盘上 X 和 O 都连成了一条线（真实对局不会这样），你的 winner 会还谁？为什么？

## 第 4 关：下满没有、轮到谁、画出来

写两个和第一轮一样的小方法：下满了没有、轮到谁；再写 __str__，让 print 一盘棋时画出三行。

- **要先学完**：08-loop-tally（累加和计数）、13-string-methods（字符串常用方法（count））、30-files（读写文件（"\n" 换行））、33-classes-2（类（下）（__str__））
- **大约要多久**：约 1 节课；做完就能两个人对战，还能看到你的 __str__ 画的棋盘
- **文件夹**：`stage4`，测试是 `test_stage4.py`

### `is_full`

```python
def is_full(self):
```

- 还给你：9 格都下满了吗（一个 '.' 都没有了）

例子：

- `Board("XOXXOOOXX").is_full() 还 True`
- `Board("XOXXOOOX.").is_full() 还 False`

### `turn`

```python
def turn(self):
```

- 还给你：现在轮到谁下，'X' 或 'O'（可以放心：X 先下，两人轮流）
- X 和 O 一样多，轮到 X；X 比 O 多一个，轮到 O

例子：

- `Board(".........").turn() 还 'X'`
- `Board("X........").turn() 还 'O'`

### `__str__`

```python
def __str__(self):
```

- 还给你：这盘棋画成三行，每行三个字符，行和行之间是 "\n"
- print(b) 和 str(b) 用的都是它（第 33 课）

例子：

- `str(Board("X.O.X...O")) 还 "X.O\n.X.\n..O"`
- `str(Board(".........")) 还 "...\n...\n..."`

**测试全过以后**：运行 `play.py`。轮到谁、下满没有，都用你自己写的方法来管了。棋盘下面多了几行“你写的 __str__ 交回”，就是 `print(b)` 打出来的。

**网页版**：运行 `play_web.py`，浏览器会打开一个网页。“轮到 X”“平局”改由你的 `turn` 和 `is_full` 说了算。

**做完了？想一想**：把 __str__ 改成画第一轮终端版那样带 | 和 --- 的棋盘，测试会怎样？为什么老师的测试只要最朴素的三行？（想完改回来。）

## 第 5 关：电脑来下

先写“试一格”：下这一格会不会赢，试的时候再造一盘，原来这盘不动；再用它让电脑下棋：能赢就赢，该堵就堵，不然下第一个空格。

- **要先学完**：06-for-loop（for 循环）、32-classes（类（上）（再造一个））、33-classes-2（类（下）（方法里叫别的方法））
- **大约要多久**：约 1 节课；两个方法，做完就能和电脑下
- **文件夹**：`stage5`，测试是 `test_stage5.py`

**小心**：试着下的时候要再造一盘：`Board(self.cells)`。直接拿 `self` 来试的话，试的和真的是同一盘（第 32 课 `c = a` 是同一只），一试就把真的棋盘改掉了。测试会查 `computer_move` 以后棋盘没变。

### `wins_with`

```python
def wins_with(self, i, who):
```

- 给它：格子编号 i，棋子 who
- 还给你：who 下在第 i 格，会不会马上赢，True 或 False；这一盘棋不变
- 提示：用 Board(self.cells) 再造一盘，在新的那盘上 put，再看它的 winner() 是不是 who

例子：

- `b = Board("XX.OO....")，b.wins_with(2, 'X') 还 True，b.wins_with(5, 'X') 还 False`
- `试完以后 b.get_cells() 还是 "XX.OO...."`

### `computer_move`

```python
def computer_move(self):
```

- 还给你：电脑要下的格子编号（0 到 8）；不改这一盘棋
- 规则和第一轮一样，按顺序：1. 自己下哪一格就赢，下那格；2. 对方下哪一格就赢，堵那格；3. 不然下编号最小的空格
- 提示：用 self.turn() 知道自己是谁；“下这一格会不会赢”就问你的 wins_with

例子：

- `b = Board("XX.OO....")，b.computer_move() 还 2`：轮到 X，下 2 就赢
- `b = Board("XX..O....")，b.computer_move() 还 2`：轮到 O，堵住 2
- `b = Board("X........")，b.computer_move() 还 1`：下第一个空格

**测试全过以后**：运行 `play.py`。选 2 或 3 就可以和电脑下！试试能不能赢它。

**网页版**：运行 `play_web.py`，浏览器会打开一个网页。“你先下”“电脑先下”两个按钮解锁了：电脑的每一步都是你的 `computer_move` 选的。

**做完了？想一想**：把 wins_with 里再造一盘的那一行，改成直接拿 self 来试，再跑测试，哪几条不过了？为什么？（想完改回来。）
