# 第 6 关测试：从文件读关卡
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

from sokoban import count_cols, blank_game, read_cell, new_game, cell, board_lines, step_row, step_col, is_free, move, boxes_left, is_won, undo, restart, load_level, count_levels


class TestStage6(unittest.TestCase):

    def test_01(self):
        """读第 1 关：分号开头那行是名字，不算地图"""
        try:
            got = load_level("test_levels.txt", 1)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("读第 1 关：分号开头那行是名字，不算地图" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ["#####", "#@$.#", "#####"], "读第 1 关：分号开头那行是名字，不算地图")

    def test_02(self):
        """读第 2 关（这一关没有名字）"""
        try:
            got = load_level("test_levels.txt", 2)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("读第 2 关（这一关没有名字）" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ["######", "#@ $.#", "#    #", "######"], "读第 2 关（这一关没有名字）")

    def test_03(self):
        """读第 3 关：前面空了两行也只算隔开；行开头的空格要留着"""
        try:
            got = load_level("test_levels.txt", 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("读第 3 关：前面空了两行也只算隔开；行开头的空格要留着" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ["  ###", "###.#", "#@$ #", "#####"], "读第 3 关：前面空了两行也只算隔开；行开头的空格要留着")

    def test_04(self):
        """没有第 4 关：交回空的"""
        try:
            got = load_level("test_levels.txt", 4)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("没有第 4 关：交回空的" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [], "没有第 4 关：交回空的")

    def test_05(self):
        """第 0 关不存在：交回空的"""
        try:
            got = load_level("test_levels.txt", 0)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("第 0 关不存在：交回空的" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [], "第 0 关不存在：交回空的")

    def test_06(self):
        """没有这个文件：交回空的"""
        try:
            got = load_level("no_such_file.txt", 1)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("没有这个文件：交回空的" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [], "没有这个文件：交回空的")

    def test_07(self):
        """读进来的第 1 关能玩：往右推一步就过关"""
        try:
            g = new_game(load_level("test_levels.txt", 1))
            g = move(g, 'R')
            got = is_won(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("读进来的第 1 关能玩：往右推一步就过关" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, True, "读进来的第 1 关能玩：往右推一步就过关")

    def test_08(self):
        """test_levels.txt 里有 3 关"""
        try:
            got = count_levels("test_levels.txt")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("test_levels.txt 里有 3 关" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 3, "test_levels.txt 里有 3 关")

    def test_09(self):
        """没有这个文件：一共 0 关"""
        try:
            got = count_levels("no_such_file.txt")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("没有这个文件：一共 0 关" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "没有这个文件：一共 0 关")


if __name__ == "__main__":
    unittest.main(verbosity=2)
