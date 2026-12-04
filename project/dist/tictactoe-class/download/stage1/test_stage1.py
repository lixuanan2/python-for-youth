# 第 1 关测试：摆好一盘棋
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


class TestStage1(unittest.TestCase):

    def test_01(self):
        """造的时候给的棋盘，get_cells 原样交回"""
        b = Board("X...O....")
        self.assertEqual(b.get_cells(), "X...O....", "造的时候给的棋盘，get_cells 原样交回")

    def test_02(self):
        """空棋盘，get_cells 交回 9 个点"""
        b = Board(".........")
        self.assertEqual(b.get_cells(), ".........", "空棋盘，get_cells 交回 9 个点")

    def test_03(self):
        """0 号格是 X"""
        b = Board("X...O....")
        self.assertEqual(b.get_cell(0), 'X', "0 号格是 X")

    def test_04(self):
        """4 号格是 O"""
        b = Board("X...O....")
        self.assertEqual(b.get_cell(4), 'O', "4 号格是 O")

    def test_05(self):
        """1 号格是空的"""
        b = Board("X...O....")
        self.assertEqual(b.get_cell(1), '.', "1 号格是空的")

    def test_06(self):
        """没有 9 号格，交回 '?'"""
        b = Board("X...O....")
        self.assertEqual(b.get_cell(9), '?', "没有 9 号格，交回 '?'")

    def test_07(self):
        """没有 -1 号格，交回 '?'"""
        b = Board("X...O....")
        self.assertEqual(b.get_cell(-1), '?', "没有 -1 号格，交回 '?'")

    def test_08(self):
        """空棋盘的 4 号格可以下"""
        b = Board(".........")
        self.assertEqual(b.can_put(4), True, "空棋盘的 4 号格可以下")

    def test_09(self):
        """1 号格空着，可以下"""
        b = Board("X...O....")
        self.assertEqual(b.can_put(1), True, "1 号格空着，可以下")

    def test_10(self):
        """0 号格已经有 X，不能下"""
        b = Board("X...O....")
        self.assertEqual(b.can_put(0), False, "0 号格已经有 X，不能下")

    def test_11(self):
        """4 号格已经有 O，不能下"""
        b = Board("X...O....")
        self.assertEqual(b.can_put(4), False, "4 号格已经有 O，不能下")

    def test_12(self):
        """只剩 8 号格是空的，可以下"""
        b = Board("XOXOXOXO.")
        self.assertEqual(b.can_put(8), True, "只剩 8 号格是空的，可以下")

    def test_13(self):
        """没有 9 号格，不能下"""
        b = Board(".........")
        self.assertEqual(b.can_put(9), False, "没有 9 号格，不能下")

    def test_14(self):
        """没有 -1 号格，不能下"""
        b = Board(".........")
        self.assertEqual(b.can_put(-1), False, "没有 -1 号格，不能下")


if __name__ == "__main__":
    unittest.main(verbosity=2)
