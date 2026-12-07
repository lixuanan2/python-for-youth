# 第 1 关测试：开局
# 老师提供，学生不用改。怎么运行见 guide.md。
# 最后一行是 OK：全部通过。最后一行是 FAILED：往上找 FAIL 的那几条，看中文说明和 AssertionError 后面的“你的 != 应该的”。

import unittest
import sys

for stream in (sys.stdout, sys.stderr):  # 有的电脑的控制台显示不了中文，换成 UTF-8；学生不用管
    try:
        "中文".encode(stream.encoding or "ascii")
    except (LookupError, UnicodeEncodeError):
        stream.reconfigure(encoding="utf-8")
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))  # 在这个文件所在的文件夹里找文件；学生不用管

from sokoban import count_cols, blank_game, read_cell, new_game

LEVEL_A = [
    "#######",
    "#     #",
    "#  $  #",
    "#  @  #",
    "#  $. #",
    "#  $# #",
    "#######",
]

LEVEL_B = [
    "######",
    "#+*. #",
    "# $  #",
    "######",
]

LEVEL_C = [
    "####",
    "#@ ###",
    "#  $.#",
    "######",
]

LEVEL_D = [
    "###",
    "#@ ##",
    "# $.#",
    "####",
]

LEVEL_E = [
    "#####",
    "#   #",
    "#@$.#",
    "#####",
]


class TestStage1(unittest.TestCase):

    def test_01(self):
        """关卡 A 每行 7 格，有 7 列"""
        try:
            got = count_cols(LEVEL_A)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡 A 每行 7 格，有 7 列" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 7, "关卡 A 每行 7 格，有 7 列")

    def test_02(self):
        """关卡 C 最长的一行有 6 格，所以 6 列"""
        try:
            got = count_cols(LEVEL_C)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡 C 最长的一行有 6 格，所以 6 列" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 6, "关卡 C 最长的一行有 6 格，所以 6 列")

    def test_03(self):
        """关卡 D 中间两行最长，有 5 格，所以 5 列"""
        try:
            got = count_cols(LEVEL_D)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡 D 中间两行最长，有 5 格，所以 5 列" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 5, "关卡 D 中间两行最长，有 5 格，所以 5 列")

    def test_04(self):
        """空的一盘：关卡 A 有 7 行"""
        try:
            g = blank_game(LEVEL_A)
            got = g["rows"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("空的一盘：关卡 A 有 7 行" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 7, "空的一盘：关卡 A 有 7 行")

    def test_05(self):
        """空的一盘：关卡 A 有 7 列"""
        try:
            g = blank_game(LEVEL_A)
            got = g["cols"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("空的一盘：关卡 A 有 7 列" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 7, "空的一盘：关卡 A 有 7 列")

    def test_06(self):
        """空的一盘：关卡 C 有 4 行"""
        try:
            g = blank_game(LEVEL_C)
            got = g["rows"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("空的一盘：关卡 C 有 4 行" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 4, "空的一盘：关卡 C 有 4 行")

    def test_07(self):
        """空的一盘：关卡 C 有 6 列（列数看最长的一行）"""
        try:
            g = blank_game(LEVEL_C)
            got = g["cols"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("空的一盘：关卡 C 有 6 列（列数看最长的一行）" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 6, "空的一盘：关卡 C 有 6 列（列数看最长的一行）")

    def test_08(self):
        """空的一盘：步数是 0"""
        try:
            g = blank_game(LEVEL_A)
            got = g["steps"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("空的一盘：步数是 0" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "空的一盘：步数是 0")

    def test_09(self):
        """空的一盘：还没走过，moves 是空的"""
        try:
            g = blank_game(LEVEL_A)
            got = g["moves"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("空的一盘：还没走过，moves 是空的" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "", "空的一盘：还没走过，moves 是空的")

    def test_10(self):
        """空的一盘：(0, 0) 先是空地"""
        try:
            g = blank_game(LEVEL_A)
            got = g["ground"][0][0]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("空的一盘：(0, 0) 先是空地" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ' ', "空的一盘：(0, 0) 先是空地")

    def test_11(self):
        """空的一盘：(2, 3) 先没有箱子"""
        try:
            g = blank_game(LEVEL_A)
            got = g["boxes"][2][3]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("空的一盘：(2, 3) 先没有箱子" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, False, "空的一盘：(2, 3) 先没有箱子")

    def test_12(self):
        """read_cell 记一面墙 '#'"""
        try:
            g = blank_game(LEVEL_A)
            g = read_cell(g, 0, 0, '#')
            got = g["ground"][0][0]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("read_cell 记一面墙 '#'" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '#', "read_cell 记一面墙 '#'")

    def test_13(self):
        """read_cell 记一个目标 '.'"""
        try:
            g = blank_game(LEVEL_A)
            g = read_cell(g, 4, 4, '.')
            got = g["ground"][4][4]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("read_cell 记一个目标 '.'" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '.', "read_cell 记一个目标 '.'")

    def test_14(self):
        """read_cell 记一个箱子 '$'"""
        try:
            g = blank_game(LEVEL_A)
            g = read_cell(g, 2, 3, '$')
            got = g["boxes"][2][3]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("read_cell 记一个箱子 '$'" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, True, "read_cell 记一个箱子 '$'")

    def test_15(self):
        """read_cell 记箱子 '$'：地面还是空地"""
        try:
            g = blank_game(LEVEL_A)
            g = read_cell(g, 2, 3, '$')
            got = g["ground"][2][3]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("read_cell 记箱子 '$'：地面还是空地" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ' ', "read_cell 记箱子 '$'：地面还是空地")

    def test_16(self):
        """read_cell 记 '*'：地面是目标"""
        try:
            g = blank_game(LEVEL_A)
            g = read_cell(g, 1, 2, '*')
            got = g["ground"][1][2]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("read_cell 记 '*'：地面是目标" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '.', "read_cell 记 '*'：地面是目标")

    def test_17(self):
        """read_cell 记 '*'：上面有箱子"""
        try:
            g = blank_game(LEVEL_A)
            g = read_cell(g, 1, 2, '*')
            got = g["boxes"][1][2]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("read_cell 记 '*'：上面有箱子" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, True, "read_cell 记 '*'：上面有箱子")

    def test_18(self):
        """read_cell 记人 '@'：人到了 (3, 4)"""
        try:
            g = blank_game(LEVEL_A)
            g = read_cell(g, 3, 4, '@')
            got = g["player"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("read_cell 记人 '@'：人到了 (3, 4)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [3, 4], "read_cell 记人 '@'：人到了 (3, 4)")

    def test_19(self):
        """read_cell 记 '+'：人到了 (2, 1)"""
        try:
            g = blank_game(LEVEL_A)
            g = read_cell(g, 2, 1, '+')
            got = g["player"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("read_cell 记 '+'：人到了 (2, 1)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [2, 1], "read_cell 记 '+'：人到了 (2, 1)")

    def test_20(self):
        """read_cell 记 '+'：地面是目标"""
        try:
            g = blank_game(LEVEL_A)
            g = read_cell(g, 2, 1, '+')
            got = g["ground"][2][1]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("read_cell 记 '+'：地面是目标" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '.', "read_cell 记 '+'：地面是目标")

    def test_21(self):
        """read_cell 记空地 ' '：什么都不变"""
        try:
            g = blank_game(LEVEL_A)
            g = read_cell(g, 1, 1, ' ')
            got = g["ground"][1][1]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("read_cell 记空地 ' '：什么都不变" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ' ', "read_cell 记空地 ' '：什么都不变")

    def test_22(self):
        """开局：关卡 A 人在 (3, 3)"""
        try:
            g = new_game(LEVEL_A)
            got = g["player"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("开局：关卡 A 人在 (3, 3)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [3, 3], "开局：关卡 A 人在 (3, 3)")

    def test_23(self):
        """开局：关卡 E 人在第 2 行第 1 列（行和列别弄反）"""
        try:
            g = new_game(LEVEL_E)
            got = g["player"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("开局：关卡 E 人在第 2 行第 1 列（行和列别弄反）" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [2, 1], "开局：关卡 E 人在第 2 行第 1 列（行和列别弄反）")

    def test_24(self):
        """开局：关卡 B 人站在目标上，在 (1, 1)"""
        try:
            g = new_game(LEVEL_B)
            got = g["player"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("开局：关卡 B 人站在目标上，在 (1, 1)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [1, 1], "开局：关卡 B 人站在目标上，在 (1, 1)")

    def test_25(self):
        """开局：(0, 0) 是墙"""
        try:
            g = new_game(LEVEL_A)
            got = g["ground"][0][0]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("开局：(0, 0) 是墙" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '#', "开局：(0, 0) 是墙")

    def test_26(self):
        """开局：(2, 3) 有箱子"""
        try:
            g = new_game(LEVEL_A)
            got = g["boxes"][2][3]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("开局：(2, 3) 有箱子" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, True, "开局：(2, 3) 有箱子")

    def test_27(self):
        """开局：(4, 4) 是目标"""
        try:
            g = new_game(LEVEL_A)
            got = g["ground"][4][4]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("开局：(4, 4) 是目标" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '.', "开局：(4, 4) 是目标")

    def test_28(self):
        """开局：人站的 (3, 3) 地面是空地"""
        try:
            g = new_game(LEVEL_A)
            got = g["ground"][3][3]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("开局：人站的 (3, 3) 地面是空地" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ' ', "开局：人站的 (3, 3) 地面是空地")

    def test_29(self):
        """开局：关卡 C 第 0 行只有 4 格，(0, 5) 是空地"""
        try:
            g = new_game(LEVEL_C)
            got = g["ground"][0][5]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("开局：关卡 C 第 0 行只有 4 格，(0, 5) 是空地" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ' ', "开局：关卡 C 第 0 行只有 4 格，(0, 5) 是空地")

    def test_30(self):
        """开局：步数是 0"""
        try:
            g = new_game(LEVEL_A)
            got = g["steps"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("开局：步数是 0" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "开局：步数是 0")


if __name__ == "__main__":
    unittest.main(verbosity=2)
