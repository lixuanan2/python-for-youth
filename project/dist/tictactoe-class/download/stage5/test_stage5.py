# 第 5 关测试：电脑来下
# 老师提供，学生不用改。怎么运行见 guide.md。
# 最后一行是 OK：全部通过。最后一行是 FAILED：往上找 FAIL 的那几条，看中文说明和 AssertionError 后面的“你的 != 应该的”。

import unittest
import sys

for stream in (sys.stdout, sys.stderr):  # 有的电脑的控制台显示不了中文，换成 UTF-8；学生不用管
    try:
        "中文".encode(stream.encoding or "ascii")
    except (LookupError, UnicodeEncodeError):
        stream.reconfigure(encoding="utf-8")

from tictactoe import Board


class TestStage5(unittest.TestCase):

    def test_01(self):
        """X 下 2 号格，横排 0 1 2 连成，会赢"""
        b = Board("XX.OO....")
        self.assertEqual(b.wins_with(2, 'X'), True, "X 下 2 号格，横排 0 1 2 连成，会赢")

    def test_02(self):
        """X 下 5 号格不会赢"""
        b = Board("XX.OO....")
        self.assertEqual(b.wins_with(5, 'X'), False, "X 下 5 号格不会赢")

    def test_03(self):
        """O 下 5 号格，横排 3 4 5 连成，会赢"""
        b = Board("XX.OO....")
        self.assertEqual(b.wins_with(5, 'O'), True, "O 下 5 号格，横排 3 4 5 连成，会赢")

    def test_04(self):
        """wins_with 只是试一试，这一盘不能变"""
        b = Board("XX.OO....")
        b.wins_with(2, 'X')
        self.assertEqual(b.get_cells(), "XX.OO....", "wins_with 只是试一试，这一盘不能变")

    def test_05(self):
        """轮到 X：下 2 号格就赢"""
        b = Board("XX.OO....")
        self.assertEqual(b.computer_move(), 2, "轮到 X：下 2 号格就赢")

    def test_06(self):
        """轮到 O：下 2 号格就赢"""
        b = Board("OO.XX.X..")
        self.assertEqual(b.computer_move(), 2, "轮到 O：下 2 号格就赢")

    def test_07(self):
        """轮到 O：X 下 2 号格就赢了，要堵住 2"""
        b = Board("XX..O....")
        self.assertEqual(b.computer_move(), 2, "轮到 O：X 下 2 号格就赢了，要堵住 2")

    def test_08(self):
        """轮到 O：要堵住斜线的 8 号格"""
        b = Board("X...X..O.")
        self.assertEqual(b.computer_move(), 8, "轮到 O：要堵住斜线的 8 号格")

    def test_09(self):
        """轮到 O：自己能赢（5 号格）比堵对方（2 号格）更要紧"""
        b = Board("XX.OO.X..")
        self.assertEqual(b.computer_move(), 5, "轮到 O：自己能赢（5 号格）比堵对方（2 号格）更要紧")

    def test_10(self):
        """没有要赢、要堵的：下第一个空格"""
        b = Board("X........")
        self.assertEqual(b.computer_move(), 1, "没有要赢、要堵的：下第一个空格")

    def test_11(self):
        """空棋盘：下 0 号格"""
        b = Board(".........")
        self.assertEqual(b.computer_move(), 0, "空棋盘：下 0 号格")

    def test_12(self):
        """轮到 O：X 下 6 或 8 都会赢，先堵编号小的 6"""
        b = Board("XOXOX....")
        self.assertEqual(b.computer_move(), 6, "轮到 O：X 下 6 或 8 都会赢，先堵编号小的 6")

    def test_13(self):
        """computer_move 只是选一格，这一盘不能变"""
        b = Board("XX.OO....")
        b.computer_move()
        self.assertEqual(b.get_cells(), "XX.OO....", "computer_move 只是选一格，这一盘不能变")

    def test_14(self):
        """堵的时候也是试着下，这一盘不能变"""
        b = Board("XX..O....")
        b.computer_move()
        self.assertEqual(b.get_cells(), "XX..O....", "堵的时候也是试着下，这一盘不能变")


if __name__ == "__main__":
    unittest.main(verbosity=2)
