# 第 8 关测试：关卡包和最好成绩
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

from sokoban import count_cols, blank_game, read_cell, new_game, cell, board_lines, step_row, step_col, is_free, move, boxes_left, is_won, undo, restart, load_level, count_levels, Level, load_title, load_pack, save_best, load_best


class TestStage8(unittest.TestCase):

    def test_01(self):
        """第 1 关的名字是“第一关”"""
        try:
            got = load_title("test_levels.txt", 1)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("第 1 关的名字是“第一关”" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "第一关", "第 1 关的名字是“第一关”")

    def test_02(self):
        """第 2 关没有名字：交回空的"""
        try:
            got = load_title("test_levels.txt", 2)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("第 2 关没有名字：交回空的" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "", "第 2 关没有名字：交回空的")

    def test_03(self):
        """第 3 关的名字是“第三关”"""
        try:
            got = load_title("test_levels.txt", 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("第 3 关的名字是“第三关”" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "第三关", "第 3 关的名字是“第三关”")

    def test_04(self):
        """关卡包里有 3 关"""
        try:
            pack = load_pack("test_levels.txt")
            got = len(pack)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡包里有 3 关" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 3, "关卡包里有 3 关")

    def test_05(self):
        """关卡包第 1 个的名字"""
        try:
            pack = load_pack("test_levels.txt")
            got = pack[0].get_title()
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡包第 1 个的名字" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "第一关", "关卡包第 1 个的名字")

    def test_06(self):
        """关卡包第 3 个的地图"""
        try:
            pack = load_pack("test_levels.txt")
            got = pack[2].get_map()
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡包第 3 个的地图" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ["  ###", "###.#", "#@$ #", "#####"], "关卡包第 3 个的地图")

    def test_07(self):
        """关卡包刚读进来：成绩都是 0"""
        try:
            pack = load_pack("test_levels.txt")
            got = pack[1].get_best()
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("关卡包刚读进来：成绩都是 0" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "关卡包刚读进来：成绩都是 0")

    def test_08(self):
        """存了再读回来：第 1 关最好 12 步"""
        try:
            pack = load_pack("test_levels.txt")
            pack[0].set_best(12)
            pack[2].set_best(30)
            save_best("test_best.txt", pack)
            again = load_pack("test_levels.txt")
            load_best("test_best.txt", again)
            got = again[0].get_best()
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("存了再读回来：第 1 关最好 12 步" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 12, "存了再读回来：第 1 关最好 12 步")

    def test_09(self):
        """存了再读回来：第 2 关还是 0"""
        try:
            pack = load_pack("test_levels.txt")
            pack[0].set_best(12)
            pack[2].set_best(30)
            save_best("test_best.txt", pack)
            again = load_pack("test_levels.txt")
            load_best("test_best.txt", again)
            got = again[1].get_best()
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("存了再读回来：第 2 关还是 0" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "存了再读回来：第 2 关还是 0")

    def test_10(self):
        """存了再读回来：第 3 关最好 30 步"""
        try:
            pack = load_pack("test_levels.txt")
            pack[0].set_best(12)
            pack[2].set_best(30)
            save_best("test_best.txt", pack)
            again = load_pack("test_levels.txt")
            load_best("test_best.txt", again)
            got = again[2].get_best()
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("存了再读回来：第 3 关最好 30 步" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 30, "存了再读回来：第 3 关最好 30 步")

    def test_11(self):
        """读回来的成绩不如现在的：不改（setter 管着）"""
        try:
            pack = load_pack("test_levels.txt")
            pack[0].set_best(12)
            pack[2].set_best(30)
            save_best("test_best.txt", pack)
            again = load_pack("test_levels.txt")
            again[0].set_best(10)
            load_best("test_best.txt", again)
            got = again[0].get_best()
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("读回来的成绩不如现在的：不改（setter 管着）" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 10, "读回来的成绩不如现在的：不改（setter 管着）")

    def test_12(self):
        """没有存档：成绩不变"""
        try:
            pack = load_pack("test_levels.txt")
            load_best("no_such_best.txt", pack)
            got = pack[0].get_best()
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("没有存档：成绩不变" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "没有存档：成绩不变")


if __name__ == "__main__":
    unittest.main(verbosity=2)
