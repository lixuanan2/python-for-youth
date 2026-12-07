# 第 7 关测试：一关是一个对象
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

from sokoban import count_cols, blank_game, read_cell, new_game, cell, board_lines, step_row, step_col, is_free, move, boxes_left, is_won, undo, restart, load_level, count_levels, Level

LEVEL_W = [
    "#####",
    "#@$.#",
    "#####",
]


class TestStage7(unittest.TestCase):

    def test_01(self):
        """Level 记住名字"""
        try:
            lv = Level("小试身手", LEVEL_W)
            got = lv.get_title()
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("Level 记住名字" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "小试身手", "Level 记住名字")

    def test_02(self):
        """Level 记住地图"""
        try:
            lv = Level("小试身手", LEVEL_W)
            got = lv.get_map()
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("Level 记住地图" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ["#####", "#@$.#", "#####"], "Level 记住地图")

    def test_03(self):
        """刚造好：最好成绩是 0（还没过）"""
        try:
            lv = Level("小试身手", LEVEL_W)
            got = lv.get_best()
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("刚造好：最好成绩是 0（还没过）" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "刚造好：最好成绩是 0（还没过）")

    def test_04(self):
        """刚造好：介绍自己是“还没过”"""
        try:
            lv = Level("小试身手", LEVEL_W)
            got = str(lv)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("刚造好：介绍自己是“还没过”" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "小试身手：还没过", "刚造好：介绍自己是“还没过”")

    def test_05(self):
        """set_best(12)：记下 12"""
        try:
            lv = Level("小试身手", LEVEL_W)
            lv.set_best(12)
            got = lv.get_best()
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("set_best(12)：记下 12" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 12, "set_best(12)：记下 12")

    def test_06(self):
        """set_best(12) 以后介绍自己"""
        try:
            lv = Level("小试身手", LEVEL_W)
            lv.set_best(12)
            got = str(lv)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("set_best(12) 以后介绍自己" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "小试身手：最好 12 步", "set_best(12) 以后介绍自己")

    def test_07(self):
        """先 12 再 15：15 不如 12，不改"""
        try:
            lv = Level("小试身手", LEVEL_W)
            lv.set_best(12)
            lv.set_best(15)
            got = lv.get_best()
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("先 12 再 15：15 不如 12，不改" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 12, "先 12 再 15：15 不如 12，不改")

    def test_08(self):
        """先 12 再 9：9 更好，改成 9"""
        try:
            lv = Level("小试身手", LEVEL_W)
            lv.set_best(12)
            lv.set_best(9)
            got = lv.get_best()
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("先 12 再 9：9 更好，改成 9" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 9, "先 12 再 9：9 更好，改成 9")

    def test_09(self):
        """set_best(0)：0 步不算成绩，不改"""
        try:
            lv = Level("小试身手", LEVEL_W)
            lv.set_best(0)
            got = lv.get_best()
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("set_best(0)：0 步不算成绩，不改" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "set_best(0)：0 步不算成绩，不改")

    def test_10(self):
        """set_best(-3)：负数不合理，不改"""
        try:
            lv = Level("小试身手", LEVEL_W)
            lv.set_best(-3)
            got = lv.get_best()
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("set_best(-3)：负数不合理，不改" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "set_best(-3)：负数不合理，不改")

    def test_11(self):
        """start() 开一盘，往右推一步就过关"""
        try:
            lv = Level("小试身手", LEVEL_W)
            g = lv.start()
            g = move(g, 'R')
            got = is_won(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("start() 开一盘，往右推一步就过关" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, True, "start() 开一盘，往右推一步就过关")

    def test_12(self):
        """start() 每次开的都是新的一盘"""
        try:
            lv = Level("小试身手", LEVEL_W)
            g = lv.start()
            g = move(g, 'R')
            g = lv.start()
            got = g["steps"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("start() 每次开的都是新的一盘" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "start() 每次开的都是新的一盘")


if __name__ == "__main__":
    unittest.main(verbosity=2)
