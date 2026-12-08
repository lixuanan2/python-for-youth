# 密码小队（凯撒密码）：每一关的函数、说明、占位、参考答案、测试、开发文档内容。
# project/tools/build.py 读这个文件，生成发给学生的关卡文件夹、老师的参考答案和课件里的规格页。
# 改内容只改这里（和 slides.html、templates/），再运行 build.py。测试用“几步再查一样”的写法
# （见 tools/stagefiles.py 的 “tests in steps”），同一张表生成 Python 和 C++ 的测试；C++ 的字段留给 C++ 课填。
#
# 老师 2026-12-08 定（“密码小队可以尝试”）：名字“密码小队”，5 关、14 个函数，不用类；放在井字棋和推箱子中间，
# Python 学完第 17 课、C++ 学完第 19 课就做；密信用拼音；文字版前端之外加一个网页版密码转盘，不用素材包。
# 设计稿在仓库外的 project-research/cipher/design.md，C++ 课复查过。
#
# 只认小写字母 a 到 z，别的字符（空格、标点、数字、大写字母）原样不动。
# 第 4 关的破解报告：Python 是字典 {"key", "plain", "score"}，C++ 是老师给的结构体 Report。


# ---------------------------------------------------------------- 测试用的几句话和写测试的小帮手

MSG1 = "wo men ming tian qu gong yuan wan"
MSG2 = "bao zang mai zai da shu xia mian"
MSG3 = "fang xue hou zai cao chang jian"

# 老师的最后一封信（口令 xingxing）和它解出来的话：play.py、play_web.py 里也是这一封
LAST_LETTER = "dwam uq ao jma cxv pnbvt rb yhgk jh xbv ja"
LAST_PLAIN = "gong xi ni men wan cheng le quan bu ren wu"


def fn(name, *args):
    return ("fn", name) + args


def s(text):
    """一个字母的字符串也当字符串（C++ 里是 string，不是 char）"""
    return ("text", text)


def t(what, check, kind, want, report=None, note_cpp=None):
    """一条测试：查 check 交回的东西。report 不是 None 时，先 r = report，再查 r 的一项（第 4 关）"""
    case = {"steps": [], "check": check, "kind": kind, "want": want, "what": what}
    if report is not None:
        case["steps"] = [("let", "r", report)]
        case["check"] = ("field", "r", check)
    if note_cpp:
        case["note_cpp"] = note_cpp
    return case


# 网页版前端：每关都发，从 templates/ 来；网页只用到这一关和前面几关的函数，后面的显示“第 N 关解锁”
WEB_PY = ["play_web.py", "web/index.html"]


STAGES = [
    # ------------------------------------------------------------ 第 1 关
    {
        "id": 1,
        "title": "字母和数字",
        "extra_py": WEB_PY,
        "minutes": "约 1 节课（45 分钟）：其中 15 分钟认识项目、文件夹和怎么运行测试",
        "needs_py": ["03-arithmetic 算术运算（%）", "06-for-loop for 循环", "12-string-basics 字符串基础（下标）", "15-params-return 参数与返回值"],
        "needs_cpp": ["15-char 字符与 ASCII 入门（ch - 'a'、char('a' + p)）", "03-if-else 比较与 if/else", "17-function 函数定义与调用"],
        "goal": "字母和数字互换：字母是第几个、第几个是哪个字母，再把一个字母往后移几个。",
        "before_py": [
            "**新的东西**：",
            "- 文件最上面“老师写好的”一段有 `ALPHA` 和 `WEIGHTS`，照着用，不用改。`ALPHA` 是 26 个小写字母，`ALPHA[p]` 就是第 p 个字母（从 0 数）。`WEIGHTS` 第 3 关才用。" + "\n"
            + "- 字母是第几个：课里没学过直接查的办法，就用 for 循环在 `ALPHA` 里一个一个比。没学 `break`，可以先让答案等于 -1，找到了再改。" + "\n"
            + "- 负数的 `%`：第 3 课只用过正数。Python 里 `-1 % 26` 是 25，`-27 % 26` 也是 25，`27 % 26` 是 1：结果总在 0 到 25 之间，往回移也能直接转圈。",
        ],
        "functions": [
            {
                "name": "letter_pos",
                "say": "先让答案是 -1，在 ALPHA 里一个一个比，比到了就记下下标；一个都没比到，就还是 -1。",
                "py_sig": "def letter_pos(ch):",
                "doc": [
                    "给它：一个字符 ch",
                    "还给你：ch 是第几个小写字母（a 是 0，b 是 1，……，z 是 25）；不是小写字母，就还 -1",
                    "提示：用 for 循环把 ALPHA 的 26 个字母一个一个和 ch 比，一样就记下是第几个",
                    "例子：letter_pos('c') 还 2",
                    "      letter_pos('z') 还 25",
                    "      letter_pos(' ') 还 -1（空格不是字母）",
                    "      letter_pos('A') 还 -1（只认小写字母）",
                ],
                "py_stub": ["    return -1"],
                "py_body": [
                    "    pos = -1",
                    "    for i in range(26):",
                    "        if ALPHA[i] == ch:",
                    "            pos = i",
                    "    return pos",
                ],
            },
            {
                "name": "letter_at",
                "say": "% 26 让数字转圈：超过 25 从 a 接着数，负数往回数。Python 的 % 遇到负数，结果也在 0 到 25 之间。",
                "py_sig": "def letter_at(p):",
                "doc": [
                    "给它：一个整数 p，可以比 25 大，也可以是负数",
                    "还给你：第 p 个小写字母，转圈算：26 又是 a，27 是 b；-1 往回退一个，是 z",
                    "提示：p % 26 一定在 0 到 25 之间（负数也是）",
                    "例子：letter_at(2) 还 'c'",
                    "      letter_at(27) 还 'b'（转了一圈）",
                    "      letter_at(-1) 还 'z'（往回退一个）",
                ],
                "py_stub": ["    return 'a'"],
                "py_body": [
                    "    return ALPHA[p % 26]",
                ],
            },
            {
                "name": "shift_letter",
                "say": "不是字母就原样交回；是字母，就用 letter_pos 变成数，加上 k，再用 letter_at 变回字母。",
                "py_sig": "def shift_letter(ch, k):",
                "doc": [
                    "给它：一个字符 ch，钥匙 k（整数，可以是负数）",
                    "还给你：ch 往后移 k 个以后的字母（k 是负数就往前移），过了 z 从 a 接着数",
                    "ch 不是小写字母（空格、标点、数字、大写字母），原样交回",
                    "提示：用上面写好的 letter_pos 和 letter_at",
                    "例子：shift_letter('a', 3) 还 'd'",
                    "      shift_letter('x', 3) 还 'a'（过了 z 从 a 接着数）",
                    "      shift_letter('d', -3) 还 'a'（往前移）",
                    "      shift_letter('!', 5) 还 '!'（不是字母，不移）",
                ],
                "py_stub": ["    return ch"],
                "py_body": [
                    "    p = letter_pos(ch)",
                    "    if p == -1:",
                    "        return ch",
                    "    return letter_at(p + k)",
                ],
            },
        ],
        "tests": [t("letter_pos：" + why, fn("letter_pos", ch), "int", want) for ch, want, why in [
            ("a", 0, "a 是第 0 个字母"), ("c", 2, "c 是第 2 个字母"), ("z", 25, "z 是第 25 个字母"),
            (" ", -1, "空格不是字母，交回 -1"), ("A", -1, "只认小写字母：大写的 A 交回 -1"),
            ("3", -1, "数字 3 不是字母，交回 -1"), ("!", -1, "感叹号不是字母，交回 -1")]]
        + [t("letter_at：" + why, fn("letter_at", p), "char", want) for p, want, why in [
            (0, "a", "第 0 个是 a"), (25, "z", "第 25 个是 z"), (26, "a", "26 转了一圈，回到 a"),
            (27, "b", "27 转了一圈，是 b"), (52, "a", "52 转了两圈，回到 a"), (100, "w", "100 转了三圈还多 22，是 w"),
            (-1, "z", "-1 往回退一个，是 z"), (-26, "a", "-26 往回退一圈，回到 a"), (-27, "z", "-27 往回退一圈多一个，是 z")]]
        + [t("shift_letter：" + why, fn("shift_letter", ch, k), "char", want) for ch, k, want, why in [
            ("a", 3, "d", "a 往后移 3 个是 d"), ("x", 3, "a", "x 往后移 3 个，过了 z 从 a 接着数，是 a"),
            ("z", 1, "a", "z 往后移 1 个是 a"), ("d", -3, "a", "d 往前移 3 个是 a"),
            ("a", -1, "z", "a 往前移 1 个是 z"), ("c", 26, "c", "移 26 个正好一圈，还是 c"),
            ("c", 29, "f", "移 29 个等于移 3 个，c 变 f"), ("b", -28, "z", "往前移 28 个等于往前移 2 个，b 变 z"),
            (" ", 3, " ", "空格不移，还是空格"), ("A", 3, "A", "大写字母不移，还是 A"), ("!", 5, "!", "标点不移，还是 !")]],
    },
    # ------------------------------------------------------------ 第 2 关
    {
        "id": 2,
        "title": "整句加密、解密",
        "extra_py": WEB_PY,
        "minutes": "约半节课",
        "needs_py": ["12-string-basics 字符串基础（+ 拼字符串）", "06-for-loop for 循环", "15-params-return 参数与返回值（函数里调用函数）"],
        "needs_cpp": ["16-string string 字符串入门", "17-function 函数定义与调用", "18-scope 函数参数与作用域（参数是副本）"],
        "goal": "把一整句话加密：每个字母都移同样多个，空格和标点留着；再把它解回来。",
        "functions": [
            {
                "name": "encrypt",
                "say": "字符串不能只改一个字：从空字符串开始，把每个字符移好以后接在后面，拼出一句新的。",
                "py_sig": "def encrypt(text, k):",
                "doc": [
                    "给它：一句话 text，钥匙 k",
                    "还给你：text 里每个小写字母都往后移 k 个以后的新句子；空格、标点、数字、大写字母都留着",
                    "提示：从空字符串 \"\" 开始，用 for 把 text 的字符一个一个取出来，shift_letter 移好以后用 + 接在后面",
                    "例子：encrypt(\"abc\", 1) 还 \"bcd\"",
                    "      encrypt(\"ni hao\", 1) 还 \"oj ibp\"（空格留着）",
                    "      encrypt(\"xyz\", 3) 还 \"abc\"",
                ],
                "py_stub": ["    return text"],
                "py_body": [
                    "    result = \"\"",
                    "    for ch in text:",
                    "        result = result + shift_letter(ch, k)",
                    "    return result",
                ],
            },
            {
                "name": "decrypt",
                "say": "往回移 k 个，就是往后移 -k 个：直接用写好的 encrypt，一行就够。",
                "py_sig": "def decrypt(text, k):",
                "doc": [
                    "给它：加密过的一句话 text，钥匙 k",
                    "还给你：每个小写字母往回移 k 个，变回原来的话",
                    "提示：往回移 k 个，就是往后移 -k 个。想一想，能不能直接用你的 encrypt",
                    "例子：decrypt(\"bcd\", 1) 还 \"abc\"",
                    "      decrypt(\"oj ibp\", 1) 还 \"ni hao\"",
                    "      decrypt(\"abc\", 3) 还 \"xyz\"",
                ],
                "py_stub": ["    return text"],
                "py_body": [
                    "    return encrypt(text, -k)",
                ],
            },
        ],
        "tests": [
            t("encrypt：abc 每个字母移 1 个，是 bcd", fn("encrypt", "abc", 1), "text", "bcd"),
            t("encrypt：xyz 移 3 个，过了 z 从头数，是 abc", fn("encrypt", "xyz", 3), "text", "abc"),
            t("encrypt：空格留着，ni hao 移 1 个是 oj ibp", fn("encrypt", "ni hao", 1), "text", "oj ibp"),
            t("encrypt：标点和数字留着", fn("encrypt", "go, 3 ren!", 2), "text", "iq, 3 tgp!"),
            t("encrypt：大写字母留着，Hi 移 1 个是 Hj", fn("encrypt", "Hi", 1), "text", "Hj"),
            t("encrypt：钥匙是 0，一个字都不变", fn("encrypt", "abc", 0), "text", "abc"),
            t("encrypt：钥匙是 26，转一圈，一个字都不变", fn("encrypt", "abc", 26), "text", "abc"),
            t("encrypt：空的一句话，交回空的", fn("encrypt", "", 5), "text", ""),
            t("encrypt：整句移 3 个", fn("encrypt", MSG1, 3), "text", "zr phq plqj wldq tx jrqj bxdq zdq"),
            t("decrypt：bcd 往回移 1 个，是 abc", fn("decrypt", "bcd", 1), "text", "abc"),
            t("decrypt：abc 往回移 3 个，是 xyz", fn("decrypt", "abc", 3), "text", "xyz"),
            t("decrypt：oj ibp 往回移 1 个，是 ni hao", fn("decrypt", "oj ibp", 1), "text", "ni hao"),
            t("decrypt：先加密再解密，变回原来那句", fn("decrypt", fn("encrypt", MSG2, 7), 7), "text", MSG2),
            t("decrypt：钥匙是 -1，等于往后移 1 个", fn("decrypt", "abc", -1), "text", "bcd"),
        ],
    },
    # ------------------------------------------------------------ 第 3 关
    {
        "id": 3,
        "title": "给一句话打分",
        "extra_py": WEB_PY,
        "minutes": "约 1 节课：做完就能破解老师的前 4 封密信",
        "needs_py": ["08-loop-tally 累加和计数", "09-max-min 最大值和最小值", "10-list-basics 列表基础（按下标取）", "15-params-return 参数与返回值"],
        "needs_cpp": ["09-tally 累加和计数", "10-max-min 最大值与最小值", "12-array 一维数组入门", "18-scope 函数参数与作用域"],
        "goal": "给一句话打分：真话里常见的字母多，分高；乱码分低。再把 26 把钥匙都试一遍，挑出解出来分最高的那把。",
        "before_py": [
            "**新的东西**：`WEIGHTS[p]` 是第 p 个字母的分数（老师用很多句拼音算好的）：拼音里越常见的字母，分越高。"
            "a、i 是 9 分，n、o 是 8 分，v 在拼音里几乎不出现，是 0 分。用法和第 10 课的列表一样。"
            "真话解出来全是常见的字母，加起来分高；用错的钥匙解出来是乱码，分低。",
        ],
        "functions": [
            {
                "name": "count_letters",
                "say": "像第 8 课的计数：letter_pos 不是 -1，就是字母，数一个。",
                "py_sig": "def count_letters(text):",
                "doc": [
                    "给它：一句话 text",
                    "还给你：里面有几个小写字母（空格、标点、数字、大写字母都不算）",
                    "例子：count_letters(\"ni hao\") 还 5",
                    "      count_letters(\"123 go\") 还 2",
                    "      count_letters(\"\") 还 0",
                ],
                "py_stub": ["    return 0"],
                "py_body": [
                    "    n = 0",
                    "    for ch in text:",
                    "        if letter_pos(ch) != -1:",
                    "            n = n + 1",
                    "    return n",
                ],
            },
            {
                "name": "score",
                "say": "是字母就加上它的分数 WEIGHTS[p]。p 是 letter_pos 找到的位置，加的是 WEIGHTS[p]，不是 p。",
                "py_sig": "def score(text):",
                "doc": [
                    "给它：一句话 text",
                    "还给你：每个小写字母的分数加起来。第 p 个字母的分数是 WEIGHTS[p]；不是小写字母，不得分",
                    "例子：score(\"a\") 还 9",
                    "      score(\"ai\") 还 18（9 + 9）",
                    "      score(\"ni hao\") 还 41（8 + 9 + 7 + 9 + 8）",
                ],
                "py_stub": ["    return 0"],
                "py_body": [
                    "    total = 0",
                    "    for ch in text:",
                    "        p = letter_pos(ch)",
                    "        if p != -1:",
                    "            total = total + WEIGHTS[p]",
                    "    return total",
                ],
            },
            {
                "name": "best_key",
                "say": "先让钥匙 0 当“最好的”，钥匙 1 到 25 一把一把试，解出来分更高才换。一样高分不换，留小的。",
                "py_sig": "def best_key(text):",
                "doc": [
                    "给它：加密过的一句话 text（不知道钥匙）",
                    "还给你：最可能的钥匙（0 到 25）：用哪把钥匙 decrypt 出来，score 最高，就是哪把",
                    "一样高分的，留最小的那把",
                    "提示：像第 9 课找最大值：先让 best 是 0，钥匙 1 到 25 都试，解出来的分比 best 解出来的高，就换成这把",
                    "例子：best_key(\"zr phq plqj wldq tx jrqj bxdq zdq\") 还 3",
                    "      best_key(\"ni hao\") 还 0（没加密，钥匙 0 解出来分最高）",
                    "      best_key(\"123 !\") 还 0（没有字母，每把钥匙一样高分，留最小的）",
                ],
                "py_stub": ["    return 0"],
                "py_body": [
                    "    best = 0",
                    "    for k in range(1, 26):",
                    "        if score(decrypt(text, k)) > score(decrypt(text, best)):",
                    "            best = k",
                    "    return best",
                ],
            },
        ],
        "tests": [
            t("count_letters：ni hao 有 5 个字母（空格不算）", fn("count_letters", "ni hao"), "int", 5),
            t("count_letters：空的一句话，0 个字母", fn("count_letters", ""), "int", 0),
            t("count_letters：a b c! 有 3 个字母", fn("count_letters", "a b c!"), "int", 3),
            t("count_letters：大写字母不算，ABC 是 0 个", fn("count_letters", "ABC"), "int", 0),
            t("count_letters：123 go 有 2 个字母", fn("count_letters", "123 go"), "int", 2),
            t("score：a 得 9 分", fn("score", s("a")), "int", 9),
            t("score：v 得 0 分", fn("score", s("v")), "int", 0),
            t("score：ai 是 9 + 9 = 18 分", fn("score", "ai"), "int", 18),
            t("score：空格不得分，a a 还是 18 分", fn("score", "a a"), "int", 18),
            t("score：ni hao 是 8 + 9 + 7 + 9 + 8 = 41 分", fn("score", "ni hao"), "int", 41),
            t("score：没有字母，0 分", fn("score", "!? 12"), "int", 0),
            t("score：大写字母不得分，Ab 只算 b，5 分", fn("score", "Ab"), "int", 5),
            t("best_key：用 3 加密的整句，猜出钥匙 3", fn("best_key", fn("encrypt", MSG1, 3)), "int", 3),
            t("best_key：用 7 加密的整句，猜出钥匙 7", fn("best_key", fn("encrypt", MSG2, 7)), "int", 7),
            t("best_key：用 25 加密的整句，猜出钥匙 25（最后一把钥匙也要试）", fn("best_key", fn("encrypt", MSG3, 25)), "int", 25),
            t("best_key：没加密的话，钥匙是 0", fn("best_key", MSG1), "int", 0),
            t("best_key：没有字母，每把钥匙一样高分，留最小的 0", fn("best_key", "123 !"), "int", 0),
        ],
    },
    # ------------------------------------------------------------ 第 4 关
    {
        "id": 4,
        "title": "破解报告",
        "extra_py": WEB_PY,
        "minutes": "约 1 节课",
        "minutes_cpp": "约 1 到 1.5 节课：先讲补页“函数造一张卡片、挑一张卡片”（约 15 分钟），再写函数",
        "needs_py": ["17-dict-basics 字典基础", "09-max-min 最大值和最小值", "15-params-return 参数与返回值"],
        "needs_cpp": ["19-struct 结构体入门", "10-max-min 最大值与最小值", "18-scope 函数参数与作用域"],
        "goal": "破解时不只说钥匙：交回一份破解报告，写着钥匙、解出来的话和分数，再从 26 份报告里挑最好的一份。",
        "before_py": [
            "**新的东西**：破解报告是一个字典，有三样：`\"key\"` 钥匙、`\"plain\"` 用这把钥匙解出来的话、`\"score\"` 这句话的分数，"
            "例如 `{\"key\": 3, \"plain\": \"huan ying\", \"score\": 60}`。"
            "第 17 课的字典是写在外面的；这一关的函数可以交回一个字典，也可以把字典交进函数：`r = make_report(\"dbc\", 1)`，再用 `r[\"key\"]` 拿钥匙。",
        ],
        "functions": [
            {
                "name": "make_report",
                "say": "先用 decrypt 解开，再给解出来的话打分，三样放进一个字典交回去。",
                "py_sig": "def make_report(text, k):",
                "doc": [
                    "给它：加密过的一句话 text，钥匙 k",
                    "还给你：用钥匙 k 解开的破解报告，一个字典：\"key\" 是 k，\"plain\" 是解出来的话，\"score\" 是这句话的分数",
                    "例子：make_report(\"dbc\", 1) 还 {\"key\": 1, \"plain\": \"cab\", \"score\": 18}",
                    "      make_report(\"ni hao\", 0) 还 {\"key\": 0, \"plain\": \"ni hao\", \"score\": 41}",
                ],
                "py_stub": ["    return {\"key\": 0, \"plain\": \"\", \"score\": 0}"],
                "py_body": [
                    "    plain = decrypt(text, k)",
                    "    return {\"key\": k, \"plain\": plain, \"score\": score(plain)}",
                ],
            },
            {
                "name": "better",
                "say": "比的是两份报告的 \"score\"，交回的是整份报告。后一份分更高才交回后一份，一样高交回前一份。",
                "py_sig": "def better(a, b):",
                "doc": [
                    "给它：两份破解报告 a、b",
                    "还给你：分数高的那一份（整个字典）；一样高，交回前一份 a",
                    "例子：better(make_report(\"bj\", 0), make_report(\"bj\", 1)) 还后一份（它解出 \"ai\"，18 分；前一份 \"bj\" 只有 9 分）",
                ],
                "py_stub": ["    return a"],
                "py_body": [
                    "    if b[\"score\"] > a[\"score\"]:",
                    "        return b",
                    "    return a",
                ],
            },
            {
                "name": "crack",
                "say": "和 best_key 一样试 26 把钥匙，只是手里拿的是“到现在最好的一份报告”，每次用 better 换。",
                "py_sig": "def crack(text):",
                "doc": [
                    "给它：加密过的一句话 text",
                    "还给你：最好的那份破解报告：26 把钥匙里，解出来分最高的那一份；一样高分，留钥匙小的",
                    "提示：先拿钥匙 0 的报告当最好的，再把钥匙 1 到 25 的报告一份一份和它比，用你的 better 挑",
                    "例子：crack(\"zr phq plqj wldq tx jrqj bxdq zdq\") 还 {\"key\": 3, \"plain\": \"wo men ming tian qu gong yuan wan\", \"score\": 184}",
                ],
                "py_stub": ["    return {\"key\": 0, \"plain\": \"\", \"score\": 0}"],
                "py_body": [
                    "    best = make_report(text, 0)",
                    "    for k in range(1, 26):",
                    "        best = better(best, make_report(text, k))",
                    "    return best",
                ],
            },
        ],
        "tests": [
            t("make_report：钥匙记的是 1", "key", "int", 1, report=fn("make_report", "dbc", 1)),
            t("make_report：dbc 用钥匙 1 解出来是 cab", "plain", "text", "cab", report=fn("make_report", "dbc", 1)),
            t("make_report：cab 得 4 + 9 + 5 = 18 分", "score", "int", 18, report=fn("make_report", "dbc", 1)),
            t("make_report：钥匙 0，解出来就是原来那句", "plain", "text", "ni hao", report=fn("make_report", "ni hao", 0)),
            t("better：后一份分高，交回后一份", "key", "int", 1, report=fn("better", fn("make_report", "bj", 0), fn("make_report", "bj", 1))),
            t("better：前一份分高，交回前一份", "key", "int", 1, report=fn("better", fn("make_report", "bj", 1), fn("make_report", "bj", 0))),
            t("better：一样高分，留前一份", "plain", "text", "ab", report=fn("better", fn("make_report", "ab", 0), fn("make_report", "ba", 0))),
            t("crack：用 5 加密的整句，报告的钥匙是 5", "key", "int", 5, report=fn("crack", fn("encrypt", MSG1, 5))),
            t("crack：报告里解出来的就是原话", "plain", "text", MSG1, report=fn("crack", fn("encrypt", MSG1, 5))),
            t("crack：报告的分数是原话的分数", "score", "int", 184, report=fn("crack", fn("encrypt", MSG1, 5))),
            t("crack：用 25 加密的整句，钥匙是 25（最后一把也要试）", "key", "int", 25, report=fn("crack", fn("encrypt", MSG3, 25))),
            t("crack：没加密的话，钥匙是 0", "key", "int", 0, report=fn("crack", MSG2)),
            t("crack：空的一句话，钥匙 0，解出来也是空的", "plain", "text", "", report=fn("crack", "")),
        ],
    },
    # ------------------------------------------------------------ 第 5 关
    {
        "id": 5,
        "title": "口令密码",
        "extra_py": WEB_PY,
        "minutes": "约 1 节课：做完就能打开老师的最后一封信",
        "needs_py": ["03-arithmetic 算术运算（%）", "12-string-basics 字符串基础（len、下标）", "15-params-return 参数与返回值", "17-dict-basics 字典基础（文件里第 4 关的破解报告）"],
        "needs_cpp": ["16-string string 字符串入门（size()）", "18-scope 函数参数与作用域（参数是副本）", "19-struct 结构体入门（文件里第 4 关的破解报告）"],
        "goal": "口令密码：每个字母按口令里的一个字母移，口令用完了从头再来。一句话里各个字母移的不一样多，一把钥匙就破不开了。",
        "before_py": [
            "**口令怎么用**：口令的字母 a 移 0 个、b 移 1 个、c 移 2 个……一句话的第 1 个字母按口令的第 0 个字母移，第 2 个按第 1 个移，口令用完了从头再来。"
            "空格、标点、大写字母不移，也不用掉口令的字母。例如 `\"a a a\"` 用口令 `\"abc\"` 加密：三个 a 分别移 0、1、2 个，是 `\"a b c\"`。",
        ],
        "functions": [
            {
                "name": "word_shift",
                "say": "口令用完了从头再来，就是取口令的第 n % len(word) 个字母；letter_pos 一下，就是要移几个。",
                "py_sig": "def word_shift(word, n):",
                "doc": [
                    "给它：口令 word（小写字母，至少一个），一句话里的第几个字母 n（从 0 数）",
                    "还给你：第 n 个字母要移几个：用口令的哪个字母，就移它的 letter_pos 个（a 移 0，b 移 1……）",
                    "口令用完了从头再来：口令 \"abc\"，第 3 个字母又用 a，第 4 个用 b",
                    "例子：word_shift(\"abc\", 1) 还 1",
                    "      word_shift(\"abc\", 3) 还 0（口令用完了，又是 a）",
                    "      word_shift(\"key\", 4) 还 4（第 4 个用 e）",
                ],
                "py_stub": ["    return 0"],
                "py_body": [
                    "    return letter_pos(word[n % len(word)])",
                ],
            },
            {
                "name": "encrypt_word",
                "say": "j 记着用到口令的第几个字母：只有真的移了一个字母，j 才加 1。口令是空的，先原样交回去。",
                "py_sig": "def encrypt_word(text, word):",
                "doc": [
                    "给它：一句话 text，口令 word",
                    "还给你：用口令加密以后的话：第 1 个字母按 word_shift(word, 0) 移，第 2 个字母按 word_shift(word, 1) 移……",
                    "空格、标点、数字、大写字母不移，也不用掉口令的字母",
                    "口令是空的（\"\"），原样交回：不然 % 后面是 0，会出错",
                    "提示：另用一个变量 j 记“用到口令的第几个了”，每移一个字母，j 加 1",
                    "例子：encrypt_word(\"aaa\", \"abc\") 还 \"abc\"",
                    "      encrypt_word(\"xyz\", \"bcd\") 还 \"yac\"",
                    "      encrypt_word(\"Hi there\", \"ab\") 还 \"Hi uhfrf\"（H 和空格不移，也不用掉口令的字母）",
                ],
                "py_stub": ["    return text"],
                "py_body": [
                    "    if word == \"\":",
                    "        return text",
                    "    result = \"\"",
                    "    j = 0",
                    "    for ch in text:",
                    "        if letter_pos(ch) == -1:",
                    "            result = result + ch",
                    "        else:",
                    "            result = result + shift_letter(ch, word_shift(word, j))",
                    "            j = j + 1",
                    "    return result",
                ],
            },
            {
                "name": "decrypt_word",
                "say": "和 encrypt_word 一样走一遍，只是往回移：给 shift_letter 的钥匙前面加一个负号。",
                "py_sig": "def decrypt_word(text, word):",
                "doc": [
                    "给它：用口令加密过的话 text，口令 word",
                    "还给你：解开以后的话：每个字母按口令往回移",
                    "空格这些照样不移、不用掉口令的字母；口令是空的，原样交回",
                    "例子：decrypt_word(\"abc\", \"abc\") 还 \"aaa\"",
                    "      decrypt_word(\"yac\", \"bcd\") 还 \"xyz\"",
                ],
                "py_stub": ["    return text"],
                "py_body": [
                    "    if word == \"\":",
                    "        return text",
                    "    result = \"\"",
                    "    j = 0",
                    "    for ch in text:",
                    "        if letter_pos(ch) == -1:",
                    "            result = result + ch",
                    "        else:",
                    "            result = result + shift_letter(ch, -word_shift(word, j))",
                    "            j = j + 1",
                    "    return result",
                ],
            },
        ],
        "tests": [
            t("word_shift：口令 abc 的第 0 个字母 a，移 0 个", fn("word_shift", "abc", 0), "int", 0),
            t("word_shift：口令 abc 的第 1 个字母 b，移 1 个", fn("word_shift", "abc", 1), "int", 1),
            t("word_shift：口令用完了从头再来，第 3 个又是 a", fn("word_shift", "abc", 3), "int", 0),
            t("word_shift：口令 key，第 4 个是 e，移 4 个", fn("word_shift", "key", 4), "int", 4),
            t("word_shift：口令只有一个字母 b，第几个都移 1 个", fn("word_shift", s("b"), 10), "int", 1),
            t("encrypt_word：aaa 用口令 abc，分别移 0、1、2 个，是 abc", fn("encrypt_word", "aaa", "abc"), "text", "abc"),
            t("encrypt_word：xyz 用口令 bcd，分别移 1、2、3 个，是 yac", fn("encrypt_word", "xyz", "bcd"), "text", "yac"),
            t("encrypt_word：口令只有一个字母 b，和移 1 个一样", fn("encrypt_word", "ni hao", s("b")), "text", "oj ibp"),
            t("encrypt_word：空格不用掉口令的字母，a a a 是 a b c", fn("encrypt_word", "a a a", "abc"), "text", "a b c"),
            t("encrypt_word：大写字母、空格不移，也不用掉口令的字母", fn("encrypt_word", "Hi there", "ab"), "text", "Hi uhfrf"),
            t("encrypt_word：整句用口令 mima", fn("encrypt_word", MSG2, "mima"), "text", "nia zmvs mmq lau lm stc jim uuaz"),
            t("decrypt_word：abc 用口令 abc 解回来，是 aaa", fn("decrypt_word", "abc", "abc"), "text", "aaa"),
            t("decrypt_word：yac 用口令 bcd 解回来，是 xyz", fn("decrypt_word", "yac", "bcd"), "text", "xyz"),
            t("decrypt_word：空格不用掉口令的字母，a b c 解回 a a a", fn("decrypt_word", "a b c", "abc"), "text", "a a a"),
            t("decrypt_word：先用口令加密再解密，变回原来那句", fn("decrypt_word", fn("encrypt_word", MSG3, "mima"), "mima"), "text", MSG3),
            # 空口令放在最后：C++ 没管空口令时会算 n % 0，程序当场停下，后面的检查都打不出来；C++ 先打一行提醒
            t("encrypt_word：口令是空的，原样交回", fn("encrypt_word", "abc", ""), "text", "abc",
              note_cpp="[注意] 下面查口令是空的。程序在这里停了、没打出“通过 几 / 几”，就是 encrypt_word 或 decrypt_word 没先查口令是不是空的（空口令时 % 后面是 0）。"),
            t("decrypt_word：口令是空的，原样交回", fn("decrypt_word", "abc", ""), "text", "abc"),
        ],
    },
]


# ---------------------------------------------------------------- 整个项目

PROJECT = {
    "title": "密码小队",
    "module": "cipher",  # 学生改的文件：cipher.py / cipher.h
    "lead": "当一回密码小队的队员：先把字母移几位给一句话加密、解密，再让程序把 26 把钥匙都试一遍，挑出最像真话的一句，破解老师的密信；最后学口令密码，打开最后一封信。分 5 关，不用类。",
    "start": {"python": "17-dict-basics", "cpp": "19-struct"},
    # 每一关的文件最上面都有这一段
    "given_py": [
        "# 26 个小写字母：ALPHA[p] 是第 p 个（从 0 数）",
        "ALPHA = \"abcdefghijklmnopqrstuvwxyz\"",
        "",
        "# 每个字母的分数（第 3 关用）：拼音里越常见，分越高。WEIGHTS[p] 是第 p 个字母的分数",
        "WEIGHTS = [9, 5, 4, 6, 8, 3, 6, 7, 9, 4, 3, 5, 6, 8, 8, 3, 3, 5, 6, 6, 7, 0, 4, 5, 6, 5]",
    ],
    "test_vars": ["r"],  # 测试里的变量名（别的字符串都是字面量）
    "cpp_types": {"make_report": "Report", "better": "Report", "crack": "Report"},
}

BOARD_PICTURE = [
    "字母从 0 数，一共 26 个：",
    "",
    "     a  b  c  d  e  f  g  h  i  j  k  l  m",
    "     0  1  2  3  4  5  6  7  8  9 10 11 12",
    "     n  o  p  q  r  s  t  u  v  w  x  y  z",
    "    13 14 15 16 17 18 19 20 21 22 23 24 25",
    "",
    "钥匙 k = 3：每个字母往后移 3 个，过了 z 从 a 接着数。",
    "",
    "    原来：a b c d e … w x y z",
    "    变成：d e f g h … z a b c",
    "",
    "只移小写字母 a 到 z；空格、标点、数字、大写字母原样不动。例如 \"ni hao\" 用钥匙 1 加密，是 \"oj ibp\"。",
]

FILES_PY = [("`play_web.py`、`web/`", "网页版前端“密码转盘”，每关都有：在浏览器里转转盘、加密解密、破解密信，右边列出你的函数最近交回了什么")]

# 测试全过以后，终端版 play.py 能玩什么
PLAY_NOTES = {
    1: "选 1 看密码转盘：输入一把钥匙，上下两行对照每个字母变成了什么。",
    2: "选 2、3 加密、解密一句话。写一句拼音加密，让同桌用同一把钥匙解开。",
    3: "选 4 破解老师的密信：26 把钥匙解出来的话和分数都列出来，标出分最高的。前 4 封都能破开，第 5 封还不行。",
    4: "破解老师的密信时，改成给出你的 `crack` 写的破解报告：钥匙、分数、解出来的话。",
    5: "选 5 用口令加密、解密。第 4 封信里藏着口令，用它打开最后一封。",
}

# 网页版 play_web.py 每关多了什么（开发文档里接在 PLAY_NOTES 后面）
WEB_NOTES = {
    1: "网页上是一个密码转盘：外圈是原来的字母，里圈是你的 `shift_letter` 移过以后的字母，点 ◀ ▶ 换钥匙，转盘就转。点外圈的字母，看你的 `letter_pos` 说它是第几个。"
       "右边列着你的函数，每调用一次就写出它交回了什么；后面几关的是灰的，写着“第 N 关解锁”。网页和 `play.py` 用的是同一组函数，你的代码一行都不用改。",
    2: "“加密”“解密”两个按钮解锁了：输入一句话，用转盘上的钥匙加密、解密（`encrypt`、`decrypt`）。",
    3: "“破解”解锁了：点一封老师的密信，网页列出 26 把钥匙解出来的话和分数（`score`），最长的那根分数条就是你的 `best_key` 挑的。",
    4: "破解时多了一张破解报告：钥匙、分数、解出来的话，都是你的 `crack` 交回的，转盘也转到那把钥匙。",
    5: "“口令”解锁了：输入口令加密、解密（`encrypt_word`、`decrypt_word`），打开老师的最后一封信。",
}

# 做完了想一想
CHALLENGES = {
    1: "letter_pos 里如果找到了也不停，一直比到 z，会不会找错？如果字母表里有两个一样的字母呢？",
    2: "用钥匙 3 加密两次，等于用哪把钥匙加密一次？用钥匙 26 加密呢？在 play 里试试。",
    3: "破解老师的密信时，看看分第二高的是哪把钥匙、解出来像不像话。句子越短越容易猜错：试着加密一句只有两三个字的拼音，看 best_key 猜不猜得对。",
    4: "如果 better 里写成 >=，一样高分时会交回哪一份？crack 交回的钥匙会变吗？（改完以后测试会有不通过的，想完改回来。）",
    5: "口令是 \"a\" 时，encrypt_word 和移几个的 encrypt 一样？口令越长，为什么越难破？",
}

# verify：每关配参考答案，按这些按键玩一遍，输出里要有这些字
PLAYS = {
    1: [("1\n3\nq\n", ["变成：d e f g", "再见"])],
    2: [("2\n1\nni hao\n3\n1\noj ibp\nq\n", ["加密以后：oj ibp", "解密以后：ni hao", "再见"])],
    3: [("4\n1\nq\n", ["最像真话的：钥匙 3", "huan ying jia ru mi ma xiao dui", "再见"])],
    4: [("4\n4\nq\n", ["破解报告：钥匙 7", "zui hou yi feng xin de kou ling shi xing xing", "再见"])],
    5: [("4\n5\n5\n2\nxing xing\n" + LAST_LETTER + "\nq\n", ["用菜单 5 解", "口令只算字母，用的是：xingxing", LAST_PLAIN, "再见"])],
}
# 最后一关配起始程序（口令的函数还没写）玩：要有这句提示，不能崩溃
PLAY_UNFINISHED = ("5\n2\nxingxing\n" + LAST_LETTER + "\nq\n", "先让 test_stage5.py 全部通过")
