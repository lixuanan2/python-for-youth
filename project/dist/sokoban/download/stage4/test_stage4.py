# 第 4 关测试：过关了吗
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

from sokoban import count_cols, blank_game, read_cell, new_game, cell, board_lines, step_row, step_col, is_free, move, boxes_left, is_won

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

LEVEL_S = [
    "######",
    "#@*  #",
    "######",
]

LEVEL_W = [
    "#####",
    "#@$.#",
    "#####",
]


class TestStage4(unittest.TestCase):

    def test_01(self):
        """关卡 W 开局：还差 1 个目标"""
        try:
            g = new_game(LEVEL_W)
            got = boxes_left(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡 W 开局：还差 1 个目标" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 1, "关卡 W 开局：还差 1 个目标")

    def test_02(self):
        """关卡 W 开局：还没过关"""
        try:
            g = new_game(LEVEL_W)
            got = is_won(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡 W 开局：还没过关" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, False, "关卡 W 开局：还没过关")

    def test_03(self):
        """关卡 W 往右推一步：一个都不差了"""
        try:
            g = new_game(LEVEL_W)
            g = move(g, 'R')
            got = boxes_left(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡 W 往右推一步：一个都不差了" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "关卡 W 往右推一步：一个都不差了")

    def test_04(self):
        """关卡 W 往右推一步：过关"""
        try:
            g = new_game(LEVEL_W)
            g = move(g, 'R')
            got = is_won(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡 W 往右推一步：过关" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, True, "关卡 W 往右推一步：过关")

    def test_05(self):
        """关卡 B 三个目标，一个上面有箱子：还差 2 个"""
        try:
            g = new_game(LEVEL_B)
            got = boxes_left(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡 B 三个目标，一个上面有箱子：还差 2 个" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 2, "关卡 B 三个目标，一个上面有箱子：还差 2 个")

    def test_06(self):
        """关卡 B 还没过关"""
        try:
            g = new_game(LEVEL_B)
            got = is_won(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡 B 还没过关" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, False, "关卡 B 还没过关")

    def test_07(self):
        """关卡 S 箱子一开始就在目标上：算过关"""
        try:
            g = new_game(LEVEL_S)
            got = is_won(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡 S 箱子一开始就在目标上：算过关" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, True, "关卡 S 箱子一开始就在目标上：算过关")

    def test_08(self):
        """关卡 S 把箱子推下目标：还差 1 个"""
        try:
            g = new_game(LEVEL_S)
            g = move(g, 'R')
            got = boxes_left(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡 S 把箱子推下目标：还差 1 个" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 1, "关卡 S 把箱子推下目标：还差 1 个")

    def test_09(self):
        """关卡 S 把箱子推下目标：不算过关了"""
        try:
            g = new_game(LEVEL_S)
            g = move(g, 'R')
            got = is_won(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡 S 把箱子推下目标：不算过关了" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, False, "关卡 S 把箱子推下目标：不算过关了")

    def test_10(self):
        """关卡 A 走三步把箱子推上目标：过关"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'L')
            g = move(g, 'D')
            g = move(g, 'R')
            got = is_won(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡 A 走三步把箱子推上目标：过关" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, True, "关卡 A 走三步把箱子推上目标：过关")


if __name__ == "__main__":
    unittest.main(verbosity=2)
