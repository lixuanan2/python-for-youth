# 仓库小帮手：开发文档（Python）

## 我们要做什么

在仓库里推箱子，把每个箱子推到目标格上就过关。分 8 关：前 5 关用二维列表和字典做出能玩的游戏，第 6 关从文件读关卡，最后两关用类给每关记名字和最好成绩。

**开始之前**：先学完基础课件的第 20 课 二维列表（`20-2d-lists`），才能做第 1 关。每关还要先学完哪几课，见下面的表。

```
地图是一张字符画，一个字符一格。下面这张叫“关卡 A”，测试里也用它：

    #######      '#' 墙     ' ' 空地    '.' 目标
    #     #      '$' 箱子   '*' 箱子在目标上
    #  $  #      '@' 人     '+' 人站在目标上
    #  @  #
    #  $. #      方向：'U' 上  'D' 下  'L' 左  'R' 右
    #  $# #
    #######

关卡 A 有 7 行、7 列。第几行第几列都从 0 数：人在第 3 行第 3 列。把每个箱子都推到目标上，就过关。
```

## 一关一关来

| 关 | 做什么 | 要写的函数 | 要先学完 |
| --- | --- | --- | --- |
| 1 | 开局 | `count_cols`、`blank_game`、`read_cell`、`new_game` | 20-2d-lists、17-dict-basics、15-params-return、12-string-basics |
| 2 | 画出来 | `cell`、`board_lines` | 20-2d-lists、12-string-basics、10-list-basics |
| 3 | 走一步、推箱子 | `step_row`、`step_col`、`is_free`、`move` | 20-2d-lists、05-logic、15-params-return |
| 4 | 过关了吗 | `boxes_left`、`is_won` | 20-2d-lists、08-loop-tally |
| 5 | 撤销和重来 | `undo`、`restart` | 12-string-basics、06-for-loop、20-2d-lists |
| 6 | 从文件读关卡 | `load_level`、`count_levels` | 30-files、22-try-except、13-string-methods |
| 7 | 一关是一个对象 | `Level(title, lines)`、`Level.get_title`、`Level.get_map`、`Level.get_best`、`Level.set_best`、`Level.__str__`、`Level.start` | 32-classes、33-classes-2 |
| 8 | 关卡包和最好成绩 | `load_title`、`load_pack`、`save_best`、`load_best` | 33-classes-2、30-files、12-string-basics |

函数名和参数必须照这份文档写，一个字母也不能改：老师的测试按这些名字检查。

## 每关的文件夹

每关一个文件夹（`stage1` 到 `stage8`），老师用 U 盘发。打开哪一关，就用编辑器打开那一个文件夹。

| 文件 | 谁写 | 做什么 |
| --- | --- | --- |
| `sokoban.py` | **你** | 只改最下面“第 N 关：你来写”的部分；上面是前几关的参考答案，可以看、不用改 |
| `test_stageN.py` | 老师 | 检查你写对没有 |
| `play.py` | 老师 | 测试全过以后用来玩 |
| `play_web.py`、`web/` | 老师 | 网页版前端，每关都有：在浏览器里玩，右边列出你的函数最近交回了什么；`web/` 是它的网页和图片 |
| `levels.txt`、`test_levels.txt` | 老师 | 第 6 关起才有：`levels.txt` 是 6 个关卡，可以自己加；`test_levels.txt` 是测试用的小关卡文件 |
| `guide.md` | 老师 | 就是这份开发文档 |

## 怎么运行测试

任选一种（下面的 N 换成第几关）：

- **PyCharm**：File → Open，选 `stageN` 文件夹。左边右键 `test_stageN.py` → Run。
- **VS Code**：File → Open Folder，选这个文件夹。打开 `test_stageN.py`，点右上角的 ▶（Run Python File）。要先装好 Python 扩展。
- **IDLE**：打开 `test_stageN.py`，按 F5。
- **命令行**：在这个文件夹的地址栏里输入 `cmd` 回车，再输入 `python test_stageN.py`（不行就试 `py test_stageN.py`）。

怎么看结果：每条测试两行，第二行后面是 `ok` 或 `FAIL`。最后一行是 `OK` 就是全部通过；是 `FAILED (failures=3)` 就是有 3 条没通过，往上找 `FAIL`，看中文说明和 `AssertionError` 后面“你的 != 应该的”。

如果出现 `ImportError` 或 `NameError`：多半是函数名写错了，或者 `sokoban.py` 不在同一个文件夹里。

不要在文件夹窗口里双击 `.py` 文件：窗口会一闪就关，看不到结果。用编辑器打开再运行。

## 第 1 关：开局

把一张关卡（字符串列表）读进一盘游戏：地面、箱子、人在哪，都记进字典 game。

- **要先学完**：20-2d-lists（二维列表（两个下标、两层循环））、17-dict-basics（字典基础）、15-params-return（参数与返回值）、12-string-basics（字符串基础（下标））
- **大约要多久**：约 1 到 2 节课：其中 15 分钟认识项目、文件夹和怎么运行测试
- **文件夹**：`stage1`，测试是 `test_stage1.py`

**新的东西**：

- 关卡是字符串列表：`lines[r]` 是第 r 行，`lines[r][c]` 是第 r 行第 c 个字符，`len(lines[r])` 是这一行有几格。第 20 课的二维列表是“列表套列表”，这里是“列表套字符串”，两个下标的用法一样，只是每行可以不一样长。
- 字典和列表都能交进函数，也能交回来。第 14–20 课的函数只交过数和字符串；这个项目的函数交进来一个字典 `game`，改好了 `return game`，外面写 `game = read_cell(game, 1, 2, '$')` 接回来。
- 字典 `game` 里有：`"rows"`、`"cols"` 几行几列；`"ground"` 地面，二维列表，每格 `'#'`、`'.'` 或 `' '`；`"boxes"` 箱子，二维列表，每格 `True` 或 `False`；`"player"` 人在哪，`[行, 列]`；`"steps"` 走了几步；`"moves"` 走成的方向连起来；`"level"` 开局的关卡。

### `count_cols`

```python
def count_cols(lines):
```

- 给它：关卡 lines（字符串列表，一个字符串是一行）
- 还给你：关卡有几列，也就是最长的一行有几个字符

例子：

- `count_cols(["#####", "#@$.#", "#####"]) 还 5`
- `count_cols(["###", "#@ ##", "####"]) 还 5`：最长的一行在中间

### `blank_game`

```python
def blank_game(lines):
```

- 给它：关卡 lines
- 还给你：一盘空的游戏（字典）："rows" 是行数，"cols" 用 count_cols 算；"ground" 每格 ' '，"boxes" 每格 False，都是 rows 行 cols 列
- "player" 是 [0, 0]，"steps" 是 0，"moves" 是 ""，"level" 就是 lines
- 怎么造 rows 行 cols 列：每一行先造一个空列表，append 好 cols 格，再把这一行 append 进去
- 注意：不要写 [[' '] * cols] * rows。那样每一行都是同一个列表，改一格，整列都跟着变（第 20 课小测“同一排装两次”）

例子：

- `blank_game(["#####", "#@$.#", "#####"])["cols"] 还 5`

### `read_cell`

```python
def read_cell(game, r, c, ch):
```

- 给它：一盘游戏 game，关卡里第 r 行第 c 列的字符 ch
- 还给你：记好这一格的 game：'#' 记墙，'.' 记目标，'$' 记箱子，'@' 记人
- '*' 是箱子在目标上：地面记目标，箱子记 True；'+' 是人在目标上：地面记目标，人记到这里

例子：

- `read_cell(game, 2, 3, '$') 以后，game["boxes"][2][3] 是 True`
- `read_cell(game, 2, 1, '+') 以后，game["player"] 是 [2, 1]，game["ground"][2][1] 是 '.'`

### `new_game`

```python
def new_game(lines):
```

- 给它：关卡 lines
- 还给你：开局的一盘游戏：先用 blank_game 造一盘空的，再把每一格交给 read_cell
- 提示：两层循环，外层 r 走每一行，里层 c 走这一行的每个字符；每行长短可能不一样，里层用 len(lines[r])

例子：

- `new_game(["#####", "#@$.#", "#####"])["player"] 还 [1, 1]`

**测试全过以后**：运行 `play.py`。第 1 关还不能走：看看你的 `new_game` 读出来的地图、人在哪、有几行几列。输入 n、p 换关。

**网页版**：运行 `play_web.py`，浏览器会打开一个网页。网页画出你的 `new_game` 读出来的地图（墙、箱子、目标、人都是 `web/assets` 里的图片），右边列着你的函数和它们最近交回了什么；后面几关的是灰的，写着“第 N 关解锁”。

**做完了？想一想**：如果关卡里有两个 '@'，你的 new_game 会把人放在哪一个？为什么？

## 第 2 关：画出来

把一盘游戏画成字符：每一格是什么字符，整张地图是哪几行。

- **要先学完**：20-2d-lists（二维列表）、12-string-basics（字符串基础（+ 拼字符串））、10-list-basics（列表基础（append））
- **大约要多久**：约 1 节课
- **文件夹**：`stage2`，测试是 `test_stage2.py`

### `cell`

```python
def cell(game, r, c):
```

- 给它：一盘游戏 game，第 r 行第 c 列
- 还给你：这一格画出来的字符：人 '@'、箱子 '$'，没有人和箱子就是地面 '#'、'.'、' '
- 人站在目标上画 '+'，箱子在目标上画 '*'；地图外面（r、c 不在范围里）算空地 ' '

例子：

- `关卡 ["#####", "#@$.#", "#####"] 开局，cell(game, 1, 1) 还 '@'，cell(game, 1, 2) 还 '$'`
- `cell(game, -1, 0) 还 ' '`：地图外面

### `board_lines`

```python
def board_lines(game):
```

- 给它：一盘游戏 game
- 还给你：整张地图画出来的样子：字符串列表，一行一个字符串，每行都是 game["cols"] 个字符

例子：

- `开局画出来就是关卡本身；短的行后面补空格`

**测试全过以后**：运行 `play.py`。地图由你的 `cell` 画出来，下面打出你的 `board_lines`。还不能走，输入 n、p 换关。

**网页版**：运行 `play_web.py`，浏览器会打开一个网页。每一格改由你的 `cell` 说画什么，点“画出来”看你的 `board_lines`。

**做完了？想一想**：cell 里先看人还是先看箱子，顺序能不能反过来？什么时候会画错（真实的游戏里会有这种时候吗）？

## 第 3 关：走一步、推箱子

让人走一步：前面是空地就走过去，前面是箱子就推，推不动或撞墙就不动。

- **要先学完**：20-2d-lists（二维列表（改一个格子））、05-logic（逻辑运算）、15-params-return（参数与返回值（函数里调用函数））
- **大约要多久**：约 2 节课
- **文件夹**：`stage3`，测试是 `test_stage3.py`

### `step_row`

```python
def step_row(d):
```

- 给它：方向 d：'U' 上、'D' 下、'L' 左、'R' 右
- 还给你：往这个方向走一步，行号变多少：'U' 是 -1，'D' 是 1，别的都是 0

例子：

- `step_row('U') 还 -1，step_row('L') 还 0`

### `step_col`

```python
def step_col(d):
```

- 给它：方向 d
- 还给你：往这个方向走一步，列号变多少：'L' 是 -1，'R' 是 1，别的都是 0

例子：

- `step_col('R') 还 1，step_col('U') 还 0`

### `is_free`

```python
def is_free(game, r, c):
```

- 给它：一盘游戏 game，第 r 行第 c 列
- 还给你：这一格能不能站人、放箱子：在地图里、不是墙、没有箱子，就是 True
- 人自己站的格子也算能站；目标格也能站

例子：

- `关卡 A 开局，is_free(game, 1, 1) 还 True，is_free(game, 0, 0) 还 False`：墙

### `move`

```python
def move(game, d):
```

- 给它：一盘游戏 game，方向 d
- 还给你：走完这一步的 game。按顺序查：
- 1. 不认识的方向：走不成
- 2. 前面是墙或地图外面：走不成
- 3. 前面是箱子：箱子再往前一格能站，就把箱子推过去，人跟上；不能站，走不成
- 4. 走成了：人挪过去，game["steps"] 加 1，game["moves"] 后面加上 d
- 走不成就原样交回，什么都不变
- 提示：用 step_row、step_col 算出要去的格子；用 cell 看那里是不是箱子（'$' 或 '*'），用 is_free 看能不能站

例子：

- `关卡 A 开局人在 (3, 3)，game = move(game, 'U') 以后，人在 (2, 3)，箱子被推到 (1, 3)`

**测试全过以后**：运行 `play.py`。可以走了！输入 w、a、s、d 一步一步走，推箱子。过关由前端自己数。

**网页版**：运行 `play_web.py`，浏览器会打开一个网页。方向键或 W、A、S、D 走，按钮也能点。人和箱子怎么动，都是你的 `move` 算的。

**做完了？想一想**：如果箱子前面又是一个箱子，能不能两个一起推？要改 move 的哪几行？（改完测试会有不通过的，想完改回来。）

## 第 4 关：过关了吗

数一数还有几个目标没盖上箱子；一个都不差，就过关。

- **要先学完**：20-2d-lists（二维列表（走遍每一格））、08-loop-tally（累加和计数）
- **大约要多久**：约半节课
- **文件夹**：`stage4`，测试是 `test_stage4.py`

### `boxes_left`

```python
def boxes_left(game):
```

- 给它：一盘游戏 game
- 还给你：还有几个目标上没有箱子

例子：

- `关卡 ["#####", "#@$.#", "#####"] 开局还 1；往右推一步以后还 0`

### `is_won`

```python
def is_won(game):
```

- 给它：一盘游戏 game
- 还给你：过关了没有：每个目标上都有箱子就是 True

例子：

- `关卡 ["######", "#@*  #", "######"] 开局就是 True`：箱子一开始就在目标上

**测试全过以后**：运行 `play.py`。“还差几个箱子”“过关”改由你的 `boxes_left` 和 `is_won` 说了算，过关自动进下一关。

**网页版**：运行 `play_web.py`，浏览器会打开一个网页。“还差几个箱子”和过关由你的 `boxes_left`、`is_won` 说了算，过关自动进下一关。

**做完了？想一想**：如果一个关卡的箱子比目标多，is_won 什么时候算过关？要不要管这种关卡？

## 第 5 关：撤销和重来

撤销最后一步、重来这一关。做完这一关，就是一个能玩的完整游戏。

- **要先学完**：12-string-basics（字符串基础（下标））、06-for-loop（for 循环）、20-2d-lists（二维列表）
- **大约要多久**：约 1 节课
- **文件夹**：`stage5`，测试是 `test_stage5.py`

**撤销怎么做**：不用记“推没推箱子”，也不用倒着放回去。`game["level"]` 记着开局的关卡，`game["moves"]` 记着走过的方向：重新开局，把除了最后一个的方向再走一遍，就是撤销了一步。步数也跟着退回去。

### `undo`

```python
def undo(game):
```

- 给它：一盘游戏 game
- 还给你：撤销最后一步以后的一盘游戏；一步都没走过，就原样交回
- 提示：用 new_game(game["level"]) 重新开局，再用 move 把 game["moves"] 里除了最后一个的方向走一遍

例子：

- `走了 "LD" 再 undo，交回的一盘只走了 "L"，步数是 1`

### `restart`

```python
def restart(game):
```

- 给它：一盘游戏 game
- 还给你：这一关重新开局的一盘游戏

例子：

- `走了几步再 restart，画出来和开局一样，步数是 0`

**测试全过以后**：运行 `play.py`。u 撤销一步、r 重来这一关都能用了。到这里就是一个完整的游戏，6 关都能玩。

**网页版**：运行 `play_web.py`，浏览器会打开一个网页。“撤销”“重来”按钮解锁了。

**做完了？想一想**：撤销是从开局重新走一遍。走了 100 步再撤销，要调用几次 move？有没有更快的办法？

## 第 6 关：从文件读关卡

从关卡文件 levels.txt 里读出第几关，数出一共几关。做完以后，可以自己画关卡给同学玩。

- **要先学完**：30-files（读写文件）、22-try-except（接住报错）、13-string-methods（字符串常用方法（replace））
- **大约要多久**：约 1 节课
- **文件夹**：`stage6`，测试是 `test_stage6.py`

**关卡文件长这样**：关和关之间空一行；分号开头的一行是这一关的名字，不算地图。行开头的空格是地图的一部分，要留着。

```
;小试身手
########
#@  $ .#
########

;拐个弯
#######
…
```

**新的东西**：

- 关卡名字是中文，打开文件要多写一个 `encoding="utf-8"`：`open(name, encoding="utf-8")`。第 30 课的“后面再学”页提过这一句。
- 文件名可以是变量：第 30 课写的是 `open("words.txt")`，这里写 `open(name, …)`，`name` 是交进来的文件名。
- 读到的每一行最后带着换行。不能用 `strip()` 去掉：它会把行开头的空格也去掉，地图就歪了。用 `line.replace("\n", "")` 只去掉换行。
- 自己改 `levels.txt` 时，在 Windows 记事本里“另存为”，编码选“UTF-8”，不要选“带 BOM 的 UTF-8”：带 BOM 时第一行开头多出三个看不见的字符，名字那行就不再是分号开头了。

### `load_level`

```python
def load_level(name, k):
```

- 给它：关卡文件的名字 name，第几关 k（从 1 数）
- 还给你：第 k 关的地图，字符串列表；没有这个文件、没有第 k 关，都交回 []
- 关和关之间是空行，空几行都只算隔开；分号开头的一行是名字，不收
- 提示：用一个变量 n 数读到了第几关，一个变量 inside 记现在在不在一关里面

例子：

- `test_levels.txt 的第 1 关是 ["#####", "#@$.#", "#####"]`

### `count_levels`

```python
def count_levels(name):
```

- 给它：关卡文件的名字 name
- 还给你：文件里一共几关；没有这个文件就是 0
- 提示：自己读一遍文件数段数，不要一关一关调用 load_level

例子：

- `test_levels.txt 一共 3 关`

**测试全过以后**：运行 `play.py`。关卡改从 `levels.txt` 读。打开它，照着格式加一关，再运行看看。

**网页版**：运行 `play_web.py`，浏览器会打开一个网页。关卡从 `levels.txt` 读，自己加的关卡网页上也能玩。

**做完了？想一想**：自己画一关加进 levels.txt：先在纸上想好怎么推，再运行 play.py 试试能不能过。

## 第 7 关：一关是一个对象

写一个 Level 类：一关的名字、地图和最好成绩放在一个对象里，成绩只记更好的。

- **要先学完**：32-classes（类（上））、33-classes-2（类（下）（getter、setter、__str__））
- **大约要多久**：约 1 到 2 节课
- **文件夹**：`stage7`，测试是 `test_stage7.py`

**这一关开始用类**：前 6 关的函数都留着，`Level` 把一关的名字、地图和最好成绩装进一个对象。成绩要守规矩（只记更好的），所以外面只用方法，接第 33 课的 `get_food`、`set_food`、`__str__`。

**中文由老师给**：文件最上面“老师写好的”一段有三个名字，`__str__` 直接拼它们，不用自己打中文，也就不会打错全角、半角冒号：`NOT_YET` 是 `"：还没过"`，`BEST_WORD` 是 `"：最好 "`，`STEPS_WORD` 是 `" 步"`。`sokoban.py` 要存成 UTF-8（PyCharm、VS Code、IDLE 默认就是）。

### `Level(title, lines)`

```python
def __init__(self, title, lines):
```

- 给它：这一关的名字 title，地图 lines
- 还给你：一个新的 Level 对象：记下名字和地图，最好成绩 best 从 0 开始

例子：

- `Level("小试身手", ["#####", "#@$.#", "#####"])`

### `Level.get_title`

```python
def get_title(self):
```

- 给它：（只有 self）
- 还给你：这一关的名字

例子：

- `Level("小试身手", …).get_title() 还 "小试身手"`

### `Level.get_map`

```python
def get_map(self):
```

- 给它：（只有 self）
- 还给你：这一关的地图（字符串列表）

例子：

- `造的时候给的是什么地图，就交回什么`

### `Level.get_best`

```python
def get_best(self):
```

- 给它：（只有 self）
- 还给你：最好成绩，最少几步；还没过是 0

例子：

- `刚造好的 Level，get_best() 还 0`

### `Level.set_best`

```python
def set_best(self, steps):
```

- 给它：这次过关用了几步 steps
- 还给你：不交回东西；只记更好的成绩：steps 大于 0，而且还没过（best 是 0）或者比原来的少，才改 best

例子：

- `先 set_best(12)，再 set_best(15)，get_best() 还是 12；再 set_best(9)，变成 9`
- `set_best(0)、set_best(-3) 都不改`

### `Level.__str__`

```python
def __str__(self):
```

- 给它：（只有 self）
- 还给你：一句介绍：还没过是 名字 + NOT_YET；过了是 名字 + BEST_WORD + 步数 + STEPS_WORD
- NOT_YET、BEST_WORD、STEPS_WORD 是文件最上面老师给的，直接用
- 步数是整数，要先用 str(...) 变成字符串才能拼：str(12) 是 "12"

例子：

- `还没过时 str(level) 是 "小试身手：还没过"；最好 12 步时是 "小试身手：最好 12 步"`

### `Level.start`

```python
def start(self):
```

- 给它：（只有 self）
- 还给你：用这一关的地图开局的一盘游戏（前段的字典）：调用 new_game

例子：

- `level.start() 每次都是新的一盘，步数是 0`

**测试全过以后**：运行 `play.py`。标题显示每关的名字和这次打开以后的最好成绩（由你的 `Level` 记）。

**网页版**：运行 `play_web.py`，浏览器会打开一个网页。关卡名字和最好成绩显示在上面，由你的 `Level` 记。

**做完了？想一想**：set_best 为什么不让 0 和负数进来？如果让了，网页上会显示什么？

## 第 8 关：关卡包和最好成绩

把关卡文件整个读成一排 Level，最好成绩存进文件，下次打开还在。

- **要先学完**：33-classes-2（类（下）（一排对象））、30-files（读写文件（写文件））、12-string-basics（字符串基础（切片））
- **大约要多久**：约 1 到 2 节课
- **文件夹**：`stage8`，测试是 `test_stage8.py`

### `load_title`

```python
def load_title(name, k):
```

- 给它：关卡文件的名字 name，第几关 k
- 还给你：第 k 关的名字：那一段里分号开头的一行，去掉分号；没有名字就交回 ""
- 去掉分号用切片（第 12 课）：line[1:] 是从第 1 个字符一直到最后

例子：

- `test_levels.txt 第 1 关的名字是 "第一关"，第 2 关没有名字，交回 ""`

### `load_pack`

```python
def load_pack(name):
```

- 给它：关卡文件的名字 name
- 还给你：一排 Level（列表），第几个就是第几关
- 提示：用 count_levels 知道一共几关，用 load_title、load_level 拿到每关的名字和地图

例子：

- `load_pack("test_levels.txt") 有 3 个，第 1 个的 get_title() 是 "第一关"`

### `save_best`

```python
def save_best(name, pack):
```

- 给它：存档文件的名字 name，一排 Level
- 还给你：不交回东西；把每关的最好成绩写进文件，一关一行（还没过就写 0）

例子：

- `三关成绩是 12、0、30，文件就是三行：12、0、30`

### `load_best`

```python
def load_best(name, pack):
```

- 给它：存档文件的名字 name，一排 Level
- 还给你：不交回东西；把存着的成绩读回来，第 i 行交给第 i 个 Level 的 set_best；没有存档就什么都不变

例子：

- `存档是 12、0、30，读回来以后第 1 关 get_best() 是 12，第 2 关还是 0`

**测试全过以后**：运行 `play.py`。最好成绩存进 `best.txt`，关掉再打开，成绩还在。

**网页版**：运行 `play_web.py`，浏览器会打开一个网页。最好成绩存进 `best.txt`，关掉再打开还在。

**做完了？想一想**：如果有人改了 levels.txt，在中间插了一关，best.txt 里的成绩会对不上哪几关？怎么办？
