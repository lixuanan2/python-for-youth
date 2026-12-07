# 第 3 关测试：走一步、推箱子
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

from sokoban import count_cols, blank_game, read_cell, new_game, cell, board_lines, step_row, step_col, is_free, move

LEVEL_A = [
    "#######",
    "#     #",
    "#  $  #",
    "#  @  #",
    "#  $. #",
    "#  $# #",
    "#######",
]


class TestStage3(unittest.TestCase):

    def test_01(self):
        """往 'U' 走一步，行号变 -1"""
        try:
            got = step_row('U')
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往 'U' 走一步，行号变 -1" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, -1, "往 'U' 走一步，行号变 -1")

    def test_02(self):
        """往 'D' 走一步，行号变 1"""
        try:
            got = step_row('D')
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往 'D' 走一步，行号变 1" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 1, "往 'D' 走一步，行号变 1")

    def test_03(self):
        """往 'L' 走一步，行号变 0"""
        try:
            got = step_row('L')
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往 'L' 走一步，行号变 0" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "往 'L' 走一步，行号变 0")

    def test_04(self):
        """往 'R' 走一步，行号变 0"""
        try:
            got = step_row('R')
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往 'R' 走一步，行号变 0" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "往 'R' 走一步，行号变 0")

    def test_05(self):
        """往 'X' 走一步，行号变 0"""
        try:
            got = step_row('X')
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往 'X' 走一步，行号变 0" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "往 'X' 走一步，行号变 0")

    def test_06(self):
        """往 'U' 走一步，列号变 0"""
        try:
            got = step_col('U')
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往 'U' 走一步，列号变 0" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "往 'U' 走一步，列号变 0")

    def test_07(self):
        """往 'D' 走一步，列号变 0"""
        try:
            got = step_col('D')
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往 'D' 走一步，列号变 0" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "往 'D' 走一步，列号变 0")

    def test_08(self):
        """往 'L' 走一步，列号变 -1"""
        try:
            got = step_col('L')
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往 'L' 走一步，列号变 -1" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, -1, "往 'L' 走一步，列号变 -1")

    def test_09(self):
        """往 'R' 走一步，列号变 1"""
        try:
            got = step_col('R')
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往 'R' 走一步，列号变 1" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 1, "往 'R' 走一步，列号变 1")

    def test_10(self):
        """往 'X' 走一步，列号变 0"""
        try:
            got = step_col('X')
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往 'X' 走一步，列号变 0" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "往 'X' 走一步，列号变 0")

    def test_11(self):
        """(1, 1) 是空地，能站"""
        try:
            g = new_game(LEVEL_A)
            got = is_free(g, 1, 1)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("(1, 1) 是空地，能站" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, True, "(1, 1) 是空地，能站")

    def test_12(self):
        """(0, 0) 是墙，不能站"""
        try:
            g = new_game(LEVEL_A)
            got = is_free(g, 0, 0)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("(0, 0) 是墙，不能站" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, False, "(0, 0) 是墙，不能站")

    def test_13(self):
        """(2, 3) 有箱子，不能站"""
        try:
            g = new_game(LEVEL_A)
            got = is_free(g, 2, 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("(2, 3) 有箱子，不能站" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, False, "(2, 3) 有箱子，不能站")

    def test_14(self):
        """(4, 4) 是目标，能站"""
        try:
            g = new_game(LEVEL_A)
            got = is_free(g, 4, 4)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("(4, 4) 是目标，能站" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, True, "(4, 4) 是目标，能站")

    def test_15(self):
        """地图外头 (-1, 3) 不能站"""
        try:
            g = new_game(LEVEL_A)
            got = is_free(g, -1, 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("地图外头 (-1, 3) 不能站" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, False, "地图外头 (-1, 3) 不能站")

    def test_16(self):
        """地图外头 (3, 7) 不能站"""
        try:
            g = new_game(LEVEL_A)
            got = is_free(g, 3, 7)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("地图外头 (3, 7) 不能站" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, False, "地图外头 (3, 7) 不能站")

    def test_17(self):
        """上面是空地：人往上走到 (2, 4)"""
        try:
            g = new_game(LEVEL_A)
            g["player"] = [3, 4]
            g = move(g, 'U')
            got = g["player"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("上面是空地：人往上走到 (2, 4)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [2, 4], "上面是空地：人往上走到 (2, 4)")

    def test_18(self):
        """走成一步，步数是 1"""
        try:
            g = new_game(LEVEL_A)
            g["player"] = [3, 4]
            g = move(g, 'U')
            got = g["steps"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("走成一步，步数是 1" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 1, "走成一步，步数是 1")

    def test_19(self):
        """走成一步，moves 记下 \"U\""""
        try:
            g = new_game(LEVEL_A)
            g["player"] = [3, 4]
            g = move(g, 'U')
            got = g["moves"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("走成一步，moves 记下 \"U\"" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "U", "走成一步，moves 记下 \"U\"")

    def test_20(self):
        """往左走：(1, 2) 走到 (1, 1)"""
        try:
            g = new_game(LEVEL_A)
            g["player"] = [1, 2]
            g = move(g, 'L')
            got = g["player"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往左走：(1, 2) 走到 (1, 1)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [1, 1], "往左走：(1, 2) 走到 (1, 1)")

    def test_21(self):
        """往右走：(1, 1) 走到 (1, 2)"""
        try:
            g = new_game(LEVEL_A)
            g["player"] = [1, 1]
            g = move(g, 'R')
            got = g["player"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往右走：(1, 1) 走到 (1, 2)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [1, 2], "往右走：(1, 1) 走到 (1, 2)")

    def test_22(self):
        """往下走：(1, 1) 走到 (2, 1)"""
        try:
            g = new_game(LEVEL_A)
            g["player"] = [1, 1]
            g = move(g, 'D')
            got = g["player"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往下走：(1, 1) 走到 (2, 1)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [2, 1], "往下走：(1, 1) 走到 (2, 1)")

    def test_23(self):
        """上面是墙：人不动"""
        try:
            g = new_game(LEVEL_A)
            g["player"] = [1, 1]
            g = move(g, 'U')
            got = g["player"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("上面是墙：人不动" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [1, 1], "上面是墙：人不动")

    def test_24(self):
        """撞墙不算步数"""
        try:
            g = new_game(LEVEL_A)
            g["player"] = [1, 1]
            g = move(g, 'U')
            got = g["steps"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("撞墙不算步数" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "撞墙不算步数")

    def test_25(self):
        """不认识的方向 'X'：不动，也不算步数"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'X')
            got = g["steps"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("不认识的方向 'X'：不动，也不算步数" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "不认识的方向 'X'：不动，也不算步数")

    def test_26(self):
        """往上推箱子：人走到箱子原来的 (2, 3)"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'U')
            got = g["player"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往上推箱子：人走到箱子原来的 (2, 3)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [2, 3], "往上推箱子：人走到箱子原来的 (2, 3)")

    def test_27(self):
        """往上推箱子：箱子到了 (1, 3)"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'U')
            got = cell(g, 1, 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往上推箱子：箱子到了 (1, 3)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '$', "往上推箱子：箱子到了 (1, 3)")

    def test_28(self):
        """往上推箱子：画出来的地图"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'U')
            got = board_lines(g)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往上推箱子：画出来的地图" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ["#######", "#  $  #", "#  @  #", "#     #", "#  $. #", "#  $# #", "#######"], "往上推箱子：画出来的地图")

    def test_29(self):
        """箱子顶到墙，再推：人还在 (2, 3)"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'U')
            g = move(g, 'U')
            got = g["player"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("箱子顶到墙，再推：人还在 (2, 3)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [2, 3], "箱子顶到墙，再推：人还在 (2, 3)")

    def test_30(self):
        """箱子顶到墙，再推：步数还是 1"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'U')
            g = move(g, 'U')
            got = g["steps"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("箱子顶到墙，再推：步数还是 1" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 1, "箱子顶到墙，再推：步数还是 1")

    def test_31(self):
        """两个箱子挨着，推不动：人还在 (3, 3)"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'D')
            got = g["player"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("两个箱子挨着，推不动：人还在 (3, 3)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, [3, 3], "两个箱子挨着，推不动：人还在 (3, 3)")

    def test_32(self):
        """两个箱子挨着，推不动：下面的箱子还在 (4, 3)"""
        try:
            g = new_game(LEVEL_A)
            g = move(g, 'D')
            got = cell(g, 4, 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("两个箱子挨着，推不动：下面的箱子还在 (4, 3)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '$', "两个箱子挨着，推不动：下面的箱子还在 (4, 3)")

    def test_33(self):
        """往下推箱子：箱子从 (2, 3) 到了 (3, 3)"""
        try:
            g = new_game(LEVEL_A)
            g["player"] = [1, 3]
            g = move(g, 'D')
            got = cell(g, 3, 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往下推箱子：箱子从 (2, 3) 到了 (3, 3)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '$', "往下推箱子：箱子从 (2, 3) 到了 (3, 3)")

    def test_34(self):
        """往左推箱子：箱子从 (2, 3) 到了 (2, 2)"""
        try:
            g = new_game(LEVEL_A)
            g["player"] = [2, 4]
            g = move(g, 'L')
            got = cell(g, 2, 2)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往左推箱子：箱子从 (2, 3) 到了 (2, 2)" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '$', "往左推箱子：箱子从 (2, 3) 到了 (2, 2)")

    def test_35(self):
        """往右把箱子推上目标：那一格画 '*'"""
        try:
            g = new_game(LEVEL_A)
            g["player"] = [4, 2]
            g = move(g, 'R')
            got = cell(g, 4, 4)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("往右把箱子推上目标：那一格画 '*'" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '*', "往右把箱子推上目标：那一格画 '*'")

    def test_36(self):
        """走成的方向连起来；撞墙那次不记"""
        try:
            g = new_game(LEVEL_A)
            g["player"] = [1, 1]
            g = move(g, 'R')
            g = move(g, 'R')
            g = move(g, 'D')
            g = move(g, 'U')
            g = move(g, 'U')
            got = g["moves"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("走成的方向连起来；撞墙那次不记" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "RRDU", "走成的方向连起来；撞墙那次不记")


if __name__ == "__main__":
    unittest.main(verbosity=2)
