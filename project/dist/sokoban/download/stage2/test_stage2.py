# 第 2 关测试：画出来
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

from sokoban import count_cols, blank_game, read_cell, new_game, cell, board_lines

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


class TestStage2(unittest.TestCase):

    def test_01(self):
        """(0, 0) 画墙 '#'"""
        try:
            g = new_game(LEVEL_A)
            got = cell(g, 0, 0)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("(0, 0) 画墙 '#'" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '#', "(0, 0) 画墙 '#'")

    def test_02(self):
        """(1, 1) 画空地 ' '"""
        try:
            g = new_game(LEVEL_A)
            got = cell(g, 1, 1)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("(1, 1) 画空地 ' '" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ' ', "(1, 1) 画空地 ' '")

    def test_03(self):
        """(2, 3) 画箱子 '$'"""
        try:
            g = new_game(LEVEL_A)
            got = cell(g, 2, 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("(2, 3) 画箱子 '$'" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '$', "(2, 3) 画箱子 '$'")

    def test_04(self):
        """(3, 3) 画人 '@'"""
        try:
            g = new_game(LEVEL_A)
            got = cell(g, 3, 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("(3, 3) 画人 '@'" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '@', "(3, 3) 画人 '@'")

    def test_05(self):
        """(4, 4) 画目标 '.'"""
        try:
            g = new_game(LEVEL_A)
            got = cell(g, 4, 4)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("(4, 4) 画目标 '.'" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '.', "(4, 4) 画目标 '.'")

    def test_06(self):
        """人站在目标上画 '+'"""
        try:
            g = new_game(LEVEL_B)
            got = cell(g, 1, 1)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("人站在目标上画 '+'" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '+', "人站在目标上画 '+'")

    def test_07(self):
        """箱子在目标上画 '*'"""
        try:
            g = new_game(LEVEL_B)
            got = cell(g, 1, 2)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("箱子在目标上画 '*'" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '*', "箱子在目标上画 '*'")

    def test_08(self):
        """地图上面外头 (-1, 0) 算空地 ' '"""
        try:
            g = new_game(LEVEL_A)
            got = cell(g, -1, 0)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("地图上面外头 (-1, 0) 算空地 ' '" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ' ', "地图上面外头 (-1, 0) 算空地 ' '")

    def test_09(self):
        """地图下面外头 (7, 0) 算空地 ' '"""
        try:
            g = new_game(LEVEL_A)
            got = cell(g, 7, 0)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("地图下面外头 (7, 0) 算空地 ' '" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ' ', "地图下面外头 (7, 0) 算空地 ' '")

    def test_10(self):
        """地图右边外头 (0, 7) 算空地 ' '"""
        try:
            g = new_game(LEVEL_A)
            got = cell(g, 0, 7)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("地图右边外头 (0, 7) 算空地 ' '" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ' ', "地图右边外头 (0, 7) 算空地 ' '")

    def test_11(self):
        """人挪到 (1, 1) 以后，(1, 1) 画 '@'"""
        try:
            g = new_game(LEVEL_A)
            g["player"] = [1, 1]
            got = cell(g, 1, 1)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("人挪到 (1, 1) 以后，(1, 1) 画 '@'" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '@', "人挪到 (1, 1) 以后，(1, 1) 画 '@'")

    def test_12(self):
        """人挪走以后，(3, 3) 画空地 ' '"""
        try:
            g = new_game(LEVEL_A)
            g["player"] = [1, 1]
            got = cell(g, 3, 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("人挪走以后，(3, 3) 画空地 ' '" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ' ', "人挪走以后，(3, 3) 画空地 ' '")

    def test_13(self):
        """关卡 A 画出来和关卡一样"""
        try:
            g = new_game(LEVEL_A)
            got = board_lines(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡 A 画出来和关卡一样" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ["#######", "#     #", "#  $  #", "#  @  #", "#  $. #", "#  $# #", "#######"], "关卡 A 画出来和关卡一样")

    def test_14(self):
        """关卡 B 画出来和关卡一样（有 '+' 和 '*'）"""
        try:
            g = new_game(LEVEL_B)
            got = board_lines(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡 B 画出来和关卡一样（有 '+' 和 '*'）" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ["######", "#+*. #", "# $  #", "######"], "关卡 B 画出来和关卡一样（有 '+' 和 '*'）")

    def test_15(self):
        """关卡 C 短的那行补上空格，每行都是 6 格"""
        try:
            g = new_game(LEVEL_C)
            got = board_lines(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡 C 短的那行补上空格，每行都是 6 格" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ["####  ", "#@ ###", "#  $.#", "######"], "关卡 C 短的那行补上空格，每行都是 6 格")

    def test_16(self):
        """关卡 D 第一行和最后一行补上空格"""
        try:
            g = new_game(LEVEL_D)
            got = board_lines(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡 D 第一行和最后一行补上空格" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ["###  ", "#@ ##", "# $.#", "#### "], "关卡 D 第一行和最后一行补上空格")


if __name__ == "__main__":
    unittest.main(verbosity=2)
