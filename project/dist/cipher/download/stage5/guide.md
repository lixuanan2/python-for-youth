# 密码小队：开发文档（Python）

## 我们要做什么

当一回密码小队的队员：先把字母移几位给一句话加密、解密，再让程序把 26 把钥匙都试一遍，挑出最像真话的一句，破解老师的密信；最后学口令密码，打开最后一封信。分 5 关，不用类。

**开始之前**：先学完基础课件的第 17 课 字典基础（`17-dict-basics`），才能做第 1 关。每关还要先学完哪几课，见下面的表。

```
字母从 0 数，一共 26 个：

     a  b  c  d  e  f  g  h  i  j  k  l  m
     0  1  2  3  4  5  6  7  8  9 10 11 12
     n  o  p  q  r  s  t  u  v  w  x  y  z
    13 14 15 16 17 18 19 20 21 22 23 24 25

钥匙 k = 3：每个字母往后移 3 个，过了 z 从 a 接着数。

    原来：a b c d e … w x y z
    变成：d e f g h … z a b c

只移小写字母 a 到 z；空格、标点、数字、大写字母原样不动。例如 "ni hao" 用钥匙 1 加密，是 "oj ibp"。
```

## 一关一关来

| 关 | 做什么 | 要写的函数 | 要先学完 |
| --- | --- | --- | --- |
| 1 | 字母和数字 | `letter_pos`、`letter_at`、`shift_letter` | 03-arithmetic、06-for-loop、12-string-basics、15-params-return |
| 2 | 整句加密、解密 | `encrypt`、`decrypt` | 12-string-basics、06-for-loop、15-params-return |
| 3 | 给一句话打分 | `count_letters`、`score`、`best_key` | 08-loop-tally、09-max-min、10-list-basics、15-params-return |
| 4 | 破解报告 | `make_report`、`better`、`crack` | 17-dict-basics、09-max-min、15-params-return |
| 5 | 口令密码 | `word_shift`、`encrypt_word`、`decrypt_word` | 03-arithmetic、12-string-basics、15-params-return、17-dict-basics |

函数名和参数必须照这份文档写，一个字母也不能改：老师的测试按这些名字检查。

## 每关的文件夹

每关一个文件夹（`stage1` 到 `stage5`），老师用 U 盘发。打开哪一关，就用编辑器打开那一个文件夹。

| 文件 | 谁写 | 做什么 |
| --- | --- | --- |
| `cipher.py` | **你** | 只改最下面“第 N 关：你来写”的部分；上面是前几关的参考答案，可以看、不用改 |
| `test_stageN.py` | 老师 | 检查你写对没有 |
| `play.py` | 老师 | 测试全过以后用来玩 |
| `play_web.py`、`web/` | 老师 | 网页版前端“密码转盘”，每关都有：在浏览器里转转盘、加密解密、破解密信，右边列出你的函数最近交回了什么 |
| `guide.md` | 老师 | 就是这份开发文档 |

## 怎么运行测试

任选一种（下面的 N 换成第几关）：

- **PyCharm**：File → Open，选 `stageN` 文件夹。左边右键 `test_stageN.py` → Run。
- **VS Code**：File → Open Folder，选这个文件夹。打开 `test_stageN.py`，点右上角的 ▶（Run Python File）。要先装好 Python 扩展。
- **IDLE**：打开 `test_stageN.py`，按 F5。
- **命令行**：在这个文件夹的地址栏里输入 `cmd` 回车，再输入 `python test_stageN.py`（不行就试 `py test_stageN.py`）。

怎么看结果：每条测试两行，第二行后面是 `ok` 或 `FAIL`。最后一行是 `OK` 就是全部通过；是 `FAILED (failures=3)` 就是有 3 条没通过，往上找 `FAIL`，看中文说明和 `AssertionError` 后面“你的 != 应该的”。

如果出现 `ImportError` 或 `NameError`：多半是函数名写错了，或者 `cipher.py` 不在同一个文件夹里。

不要在文件夹窗口里双击 `.py` 文件：窗口会一闪就关，看不到结果。用编辑器打开再运行。

## 第 1 关：字母和数字

字母和数字互换：字母是第几个、第几个是哪个字母，再把一个字母往后移几个。

- **要先学完**：03-arithmetic（算术运算（%））、06-for-loop（for 循环）、12-string-basics（字符串基础（下标））、15-params-return（参数与返回值）
- **大约要多久**：约 1 节课（45 分钟）：其中 15 分钟认识项目、文件夹和怎么运行测试
- **文件夹**：`stage1`，测试是 `test_stage1.py`

**新的东西**：

- 文件最上面“老师写好的”一段有 `ALPHA` 和 `WEIGHTS`，照着用，不用改。`ALPHA` 是 26 个小写字母，`ALPHA[p]` 就是第 p 个字母（从 0 数）。`WEIGHTS` 第 3 关才用。
- 字母是第几个：课里没学过直接查的办法，就用 for 循环在 `ALPHA` 里一个一个比。没学 `break`，可以先让答案等于 -1，找到了再改。
- 负数的 `%`：第 3 课只用过正数。Python 里 `-1 % 26` 是 25，`-27 % 26` 也是 25，`27 % 26` 是 1：结果总在 0 到 25 之间，往回移也能直接转圈。

### `letter_pos`

```python
def letter_pos(ch):
```

- 给它：一个字符 ch
- 还给你：ch 是第几个小写字母（a 是 0，b 是 1，……，z 是 25）；不是小写字母，就还 -1
- 提示：用 for 循环把 ALPHA 的 26 个字母一个一个和 ch 比，一样就记下是第几个

例子：

- `letter_pos('c') 还 2`
- `letter_pos('z') 还 25`
- `letter_pos(' ') 还 -1`：空格不是字母
- `letter_pos('A') 还 -1`：只认小写字母

### `letter_at`

```python
def letter_at(p):
```

- 给它：一个整数 p，可以比 25 大，也可以是负数
- 还给你：第 p 个小写字母，转圈算：26 又是 a，27 是 b；-1 往回退一个，是 z
- 提示：p % 26 一定在 0 到 25 之间（负数也是）

例子：

- `letter_at(2) 还 'c'`
- `letter_at(27) 还 'b'`：转了一圈
- `letter_at(-1) 还 'z'`：往回退一个

### `shift_letter`

```python
def shift_letter(ch, k):
```

- 给它：一个字符 ch，钥匙 k（整数，可以是负数）
- 还给你：ch 往后移 k 个以后的字母（k 是负数就往前移），过了 z 从 a 接着数
- ch 不是小写字母（空格、标点、数字、大写字母），原样交回
- 提示：用上面写好的 letter_pos 和 letter_at

例子：

- `shift_letter('a', 3) 还 'd'`
- `shift_letter('x', 3) 还 'a'`：过了 z 从 a 接着数
- `shift_letter('d', -3) 还 'a'`：往前移
- `shift_letter('!', 5) 还 '!'`：不是字母，不移

**测试全过以后**：运行 `play.py`。选 1 看密码转盘：输入一把钥匙，上下两行对照每个字母变成了什么。

**网页版**：运行 `play_web.py`，浏览器会打开一个网页。网页上是一个密码转盘：外圈是原来的字母，里圈是你的 `shift_letter` 移过以后的字母，点 ◀ ▶ 换钥匙，转盘就转。点外圈的字母，看你的 `letter_pos` 说它是第几个。右边列着你的函数，每调用一次就写出它交回了什么；后面几关的是灰的，写着“第 N 关解锁”。网页和 `play.py` 用的是同一组函数，你的代码一行都不用改。

**做完了？想一想**：letter_pos 里如果找到了也不停，一直比到 z，会不会找错？如果字母表里有两个一样的字母呢？

## 第 2 关：整句加密、解密

把一整句话加密：每个字母都移同样多个，空格和标点留着；再把它解回来。

- **要先学完**：12-string-basics（字符串基础（+ 拼字符串））、06-for-loop（for 循环）、15-params-return（参数与返回值（函数里调用函数））
- **大约要多久**：约半节课
- **文件夹**：`stage2`，测试是 `test_stage2.py`

### `encrypt`

```python
def encrypt(text, k):
```

- 给它：一句话 text，钥匙 k
- 还给你：text 里每个小写字母都往后移 k 个以后的新句子；空格、标点、数字、大写字母都留着
- 提示：从空字符串 "" 开始，用 for 把 text 的字符一个一个取出来，shift_letter 移好以后用 + 接在后面

例子：

- `encrypt("abc", 1) 还 "bcd"`
- `encrypt("ni hao", 1) 还 "oj ibp"`：空格留着
- `encrypt("xyz", 3) 还 "abc"`

### `decrypt`

```python
def decrypt(text, k):
```

- 给它：加密过的一句话 text，钥匙 k
- 还给你：每个小写字母往回移 k 个，变回原来的话
- 提示：往回移 k 个，就是往后移 -k 个。想一想，能不能直接用你的 encrypt

例子：

- `decrypt("bcd", 1) 还 "abc"`
- `decrypt("oj ibp", 1) 还 "ni hao"`
- `decrypt("abc", 3) 还 "xyz"`

**测试全过以后**：运行 `play.py`。选 2、3 加密、解密一句话。写一句拼音加密，让同桌用同一把钥匙解开。

**网页版**：运行 `play_web.py`，浏览器会打开一个网页。“加密”“解密”两个按钮解锁了：输入一句话，用转盘上的钥匙加密、解密（`encrypt`、`decrypt`）。

**做完了？想一想**：用钥匙 3 加密两次，等于用哪把钥匙加密一次？用钥匙 26 加密呢？在 play 里试试。

## 第 3 关：给一句话打分

给一句话打分：真话里常见的字母多，分高；乱码分低。再把 26 把钥匙都试一遍，挑出解出来分最高的那把。

- **要先学完**：08-loop-tally（累加和计数）、09-max-min（最大值和最小值）、10-list-basics（列表基础（按下标取））、15-params-return（参数与返回值）
- **大约要多久**：约 1 节课：做完就能破解老师的前 4 封密信
- **文件夹**：`stage3`，测试是 `test_stage3.py`

**新的东西**：`WEIGHTS[p]` 是第 p 个字母的分数（老师用很多句拼音算好的）：拼音里越常见的字母，分越高。a、i 是 9 分，n、o 是 8 分，v 在拼音里几乎不出现，是 0 分。用法和第 10 课的列表一样。真话解出来全是常见的字母，加起来分高；用错的钥匙解出来是乱码，分低。

### `count_letters`

```python
def count_letters(text):
```

- 给它：一句话 text
- 还给你：里面有几个小写字母（空格、标点、数字、大写字母都不算）

例子：

- `count_letters("ni hao") 还 5`
- `count_letters("123 go") 还 2`
- `count_letters("") 还 0`

### `score`

```python
def score(text):
```

- 给它：一句话 text
- 还给你：每个小写字母的分数加起来。第 p 个字母的分数是 WEIGHTS[p]；不是小写字母，不得分

例子：

- `score("a") 还 9`
- `score("ai") 还 18`：9 + 9
- `score("ni hao") 还 41`：8 + 9 + 7 + 9 + 8

### `best_key`

```python
def best_key(text):
```

- 给它：加密过的一句话 text（不知道钥匙）
- 还给你：最可能的钥匙（0 到 25）：用哪把钥匙 decrypt 出来，score 最高，就是哪把
- 一样高分的，留最小的那把
- 提示：像第 9 课找最大值：先让 best 是 0，钥匙 1 到 25 都试，解出来的分比 best 解出来的高，就换成这把

例子：

- `best_key("zr phq plqj wldq tx jrqj bxdq zdq") 还 3`
- `best_key("ni hao") 还 0`：没加密，钥匙 0 解出来分最高
- `best_key("123 !") 还 0`：没有字母，每把钥匙一样高分，留最小的

**测试全过以后**：运行 `play.py`。选 4 破解老师的密信：26 把钥匙解出来的话和分数都列出来，标出分最高的。前 4 封都能破开，第 5 封还不行。

**网页版**：运行 `play_web.py`，浏览器会打开一个网页。“破解”解锁了：点一封老师的密信，网页列出 26 把钥匙解出来的话和分数（`score`），最长的那根分数条就是你的 `best_key` 挑的。

**做完了？想一想**：破解老师的密信时，看看分第二高的是哪把钥匙、解出来像不像话。句子越短越容易猜错：试着加密一句只有两三个字的拼音，看 best_key 猜不猜得对。

## 第 4 关：破解报告

破解时不只说钥匙：交回一份破解报告，写着钥匙、解出来的话和分数，再从 26 份报告里挑最好的一份。

- **要先学完**：17-dict-basics（字典基础）、09-max-min（最大值和最小值）、15-params-return（参数与返回值）
- **大约要多久**：约 1 节课
- **文件夹**：`stage4`，测试是 `test_stage4.py`

**新的东西**：破解报告是一个字典，有三样：`"key"` 钥匙、`"plain"` 用这把钥匙解出来的话、`"score"` 这句话的分数，例如 `{"key": 3, "plain": "huan ying", "score": 60}`。第 17 课的字典是写在外面的；这一关的函数可以交回一个字典，也可以把字典交进函数：`r = make_report("dbc", 1)`，再用 `r["key"]` 拿钥匙。

### `make_report`

```python
def make_report(text, k):
```

- 给它：加密过的一句话 text，钥匙 k
- 还给你：用钥匙 k 解开的破解报告，一个字典："key" 是 k，"plain" 是解出来的话，"score" 是这句话的分数

例子：

- `make_report("dbc", 1) 还 {"key": 1, "plain": "cab", "score": 18}`
- `make_report("ni hao", 0) 还 {"key": 0, "plain": "ni hao", "score": 41}`

### `better`

```python
def better(a, b):
```

- 给它：两份破解报告 a、b
- 还给你：分数高的那一份（整个字典）；一样高，交回前一份 a

例子：

- `better(make_report("bj", 0), make_report("bj", 1)) 还后一份`：它解出 "ai"，18 分；前一份 "bj" 只有 9 分

### `crack`

```python
def crack(text):
```

- 给它：加密过的一句话 text
- 还给你：最好的那份破解报告：26 把钥匙里，解出来分最高的那一份；一样高分，留钥匙小的
- 提示：先拿钥匙 0 的报告当最好的，再把钥匙 1 到 25 的报告一份一份和它比，用你的 better 挑

例子：

- `crack("zr phq plqj wldq tx jrqj bxdq zdq") 还 {"key": 3, "plain": "wo men ming tian qu gong yuan wan", "score": 184}`

**测试全过以后**：运行 `play.py`。破解老师的密信时，改成给出你的 `crack` 写的破解报告：钥匙、分数、解出来的话。

**网页版**：运行 `play_web.py`，浏览器会打开一个网页。破解时多了一张破解报告：钥匙、分数、解出来的话，都是你的 `crack` 交回的，转盘也转到那把钥匙。

**做完了？想一想**：如果 better 里写成 >=，一样高分时会交回哪一份？crack 交回的钥匙会变吗？（改完以后测试会有不通过的，想完改回来。）

## 第 5 关：口令密码

口令密码：每个字母按口令里的一个字母移，口令用完了从头再来。一句话里各个字母移的不一样多，一把钥匙就破不开了。

- **要先学完**：03-arithmetic（算术运算（%））、12-string-basics（字符串基础（len、下标））、15-params-return（参数与返回值）、17-dict-basics（字典基础（文件里第 4 关的破解报告））
- **大约要多久**：约 1 节课：做完就能打开老师的最后一封信
- **文件夹**：`stage5`，测试是 `test_stage5.py`

**口令怎么用**：口令的字母 a 移 0 个、b 移 1 个、c 移 2 个……一句话的第 1 个字母按口令的第 0 个字母移，第 2 个按第 1 个移，口令用完了从头再来。空格、标点、大写字母不移，也不用掉口令的字母。例如 `"a a a"` 用口令 `"abc"` 加密：三个 a 分别移 0、1、2 个，是 `"a b c"`。

### `word_shift`

```python
def word_shift(word, n):
```

- 给它：口令 word（小写字母，至少一个），一句话里的第几个字母 n（从 0 数）
- 还给你：第 n 个字母要移几个：用口令的哪个字母，就移它的 letter_pos 个（a 移 0，b 移 1……）
- 口令用完了从头再来：口令 "abc"，第 3 个字母又用 a，第 4 个用 b

例子：

- `word_shift("abc", 1) 还 1`
- `word_shift("abc", 3) 还 0`：口令用完了，又是 a
- `word_shift("key", 4) 还 4`：第 4 个用 e

### `encrypt_word`

```python
def encrypt_word(text, word):
```

- 给它：一句话 text，口令 word
- 还给你：用口令加密以后的话：第 1 个字母按 word_shift(word, 0) 移，第 2 个字母按 word_shift(word, 1) 移……
- 空格、标点、数字、大写字母不移，也不用掉口令的字母
- 口令是空的（""），原样交回：不然 % 后面是 0，会出错
- 提示：另用一个变量 j 记“用到口令的第几个了”，每移一个字母，j 加 1

例子：

- `encrypt_word("aaa", "abc") 还 "abc"`
- `encrypt_word("xyz", "bcd") 还 "yac"`
- `encrypt_word("Hi there", "ab") 还 "Hi uhfrf"`：H 和空格不移，也不用掉口令的字母

### `decrypt_word`

```python
def decrypt_word(text, word):
```

- 给它：用口令加密过的话 text，口令 word
- 还给你：解开以后的话：每个字母按口令往回移
- 空格这些照样不移、不用掉口令的字母；口令是空的，原样交回

例子：

- `decrypt_word("abc", "abc") 还 "aaa"`
- `decrypt_word("yac", "bcd") 还 "xyz"`

**测试全过以后**：运行 `play.py`。选 5 用口令加密、解密。第 4 封信里藏着口令，用它打开最后一封。

**网页版**：运行 `play_web.py`，浏览器会打开一个网页。“口令”解锁了：输入口令加密、解密（`encrypt_word`、`decrypt_word`），打开老师的最后一封信。

**做完了？想一想**：口令是 "a" 时，encrypt_word 和移几个的 encrypt 一样？口令越长，为什么越难破？
