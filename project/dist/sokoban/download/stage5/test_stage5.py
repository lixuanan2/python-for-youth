# 第 5 关测试：撤销和重来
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

from sokoban import count_cols, blank_game, read_cell, new_game, cell, board_lines, step_row, step_col, is_free, move, boxes_left, is_won, undo, restart

LEVEL_A = [
    "#######",
    "#     #",
    "#  $  #",
    "#  @  #",
    "#  $. #",
    "#  $# #",
    "#######",
]


class TestStage5(unittest.TestCase):

    def test_01(self):
        """一步没走就撤销：地图不变"""
        try:
            g = new_game(LEVEL_A)
            g = undo(g)
            got = board_lines(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("一步没走就撤销：地图不变" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ["#######", "#     #", "#  $  #", "#  @  #", "#  $. #", "#  $# #", "#######"], "一步没走就撤销：地图不变")

    def test_02(self):
        """往左走再撤销：人回到 (3, 3)"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'L')
            g = undo(g)
            got = g["player"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往左走再撤销：人回到 (3, 3)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [3, 3], "往左走再撤销：人回到 (3, 3)")

    def test_03(self):
        """往左走再撤销：步数回到 0"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'L')
            g = undo(g)
            got = g["steps"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往左走再撤销：步数回到 0" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "往左走再撤销：步数回到 0")

    def test_04(self):
        """往左走再撤销：moves 又是空的"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'L')
            g = undo(g)
            got = g["moves"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往左走再撤销：moves 又是空的" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "", "往左走再撤销：moves 又是空的")

    def test_05(self):
        """往右走再撤销：人回到 (3, 3)"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'R')
            g = undo(g)
            got = g["player"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往右走再撤销：人回到 (3, 3)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [3, 3], "往右走再撤销：人回到 (3, 3)")

    def test_06(self):
        """往左再往下，撤销一步：人在 (3, 2)"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'L')
            g = move(g, 'D')
            g = undo(g)
            got = g["player"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往左再往下，撤销一步：人在 (3, 2)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [3, 2], "往左再往下，撤销一步：人在 (3, 2)")

    def test_07(self):
        """往左再往下，撤销一步：moves 是 \"L\""""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'L')
            g = move(g, 'D')
            g = undo(g)
            got = g["moves"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往左再往下，撤销一步：moves 是 \"L\"" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "L", "往左再往下，撤销一步：moves 是 \"L\"")

    def test_08(self):
        """往上推了箱子再撤销：箱子回到 (2, 3)"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'U')
            g = undo(g)
            got = cell(g, 2, 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往上推了箱子再撤销：箱子回到 (2, 3)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '$', "往上推了箱子再撤销：箱子回到 (2, 3)")

    def test_09(self):
        """往上推了箱子再撤销：(1, 3) 空出来"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'U')
            g = undo(g)
            got = cell(g, 1, 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往上推了箱子再撤销：(1, 3) 空出来" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ' ', "往上推了箱子再撤销：(1, 3) 空出来")

    def test_10(self):
        """没走成的那次不算：推一下、撞墙、撤销，人回到 (3, 3)"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'U')
            g = move(g, 'U')
            g = undo(g)
            got = g["player"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("没走成的那次不算：推一下、撞墙、撤销，人回到 (3, 3)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [3, 3], "没走成的那次不算：推一下、撞墙、撤销，人回到 (3, 3)")

    def test_11(self):
        """走四步撤两步：人在 (3, 1)"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'L')
            g = move(g, 'L')
            g = move(g, 'U')
            g = move(g, 'U')
            g = undo(g)
            g = undo(g)
            got = g["player"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("走四步撤两步：人在 (3, 1)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [3, 1], "走四步撤两步：人在 (3, 1)")

    def test_12(self):
        """走四步撤两步：步数是 2"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'L')
            g = move(g, 'L')
            g = move(g, 'U')
            g = move(g, 'U')
            g = undo(g)
            g = undo(g)
            got = g["steps"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("走四步撤两步：步数是 2" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 2, "走四步撤两步：步数是 2")

    def test_13(self):
        """推上目标再撤销：目标又空出来 '.'"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'L')
            g = move(g, 'D')
            g = move(g, 'R')
            g = undo(g)
            got = cell(g, 4, 4)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("推上目标再撤销：目标又空出来 '.'" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '.', "推上目标再撤销：目标又空出来 '.'")

    def test_14(self):
        """推上目标再撤销：又没过关"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'L')
            g = move(g, 'D')
            g = move(g, 'R')
            g = undo(g)
            got = is_won(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("推上目标再撤销：又没过关" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, False, "推上目标再撤销：又没过关")

    def test_15(self):
        """走了五步再重来：地图和开局一样"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'U')
            g = move(g, 'L')
            g = move(g, 'L')
            g = move(g, 'D')
            g = move(g, 'R')
            g = restart(g)
            got = board_lines(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("走了五步再重来：地图和开局一样" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ["#######", "#     #", "#  $  #", "#  @  #", "#  $. #", "#  $# #", "#######"], "走了五步再重来：地图和开局一样")

    def test_16(self):
        """重来以后：步数是 0"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'U')
            g = move(g, 'L')
            g = move(g, 'L')
            g = move(g, 'D')
            g = move(g, 'R')
            g = restart(g)
            got = g["steps"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("重来以后：步数是 0" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "重来以后：步数是 0")

    def test_17(self):
        """重来以后：moves 是空的"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'U')
            g = move(g, 'L')
            g = move(g, 'L')
            g = move(g, 'D')
            g = move(g, 'R')
            g = restart(g)
            got = g["moves"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("重来以后：moves 是空的" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "", "重来以后：moves 是空的")


if __name__ == "__main__":
    unittest.main(verbosity=2)
