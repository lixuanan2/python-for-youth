# 第 2 关测试：下一步棋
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


class TestStage2(unittest.TestCase):

    def test_01(self):
        """4 号格放 X"""
        b = Board(".........")
        b.set_cell(4, 'X')
        self.assertEqual(b.get_cells(), "....X....", "4 号格放 X")

    def test_02(self):
        """8 号格放 O，0 号格的 X 不动"""
        b = Board("X........")
        b.set_cell(8, 'O')
        self.assertEqual(b.get_cells(), "X.......O", "8 号格放 O，0 号格的 X 不动")

    def test_03(self):
        """放 '.' 就是把 0 号格擦掉"""
        b = Board("X........")
        b.set_cell(0, '.')
        self.assertEqual(b.get_cells(), ".........", "放 '.' 就是把 0 号格擦掉")

    def test_04(self):
        """没有 9 号格，不改"""
        b = Board(".........")
        b.set_cell(9, 'X')
        self.assertEqual(b.get_cells(), ".........", "没有 9 号格，不改")

    def test_05(self):
        """没有 -1 号格，不改"""
        b = Board(".........")
        b.set_cell(-1, 'O')
        self.assertEqual(b.get_cells(), ".........", "没有 -1 号格，不改")

    def test_06(self):
        """'A' 不是棋子，不改"""
        b = Board(".........")
        b.set_cell(4, 'A')
        self.assertEqual(b.get_cells(), ".........", "'A' 不是棋子，不改")

    def test_07(self):
        """2 号格空着，下得了，put 交回 True"""
        b = Board("XO.......")
        self.assertEqual(b.put(2, 'X'), True, "2 号格空着，下得了，put 交回 True")

    def test_08(self):
        """下完 2 号格是 X，别的格不变"""
        b = Board("XO.......")
        b.put(2, 'X')
        self.assertEqual(b.get_cells(), "XOX......", "下完 2 号格是 X，别的格不变")

    def test_09(self):
        """0 号格已经有 X，下不了，put 交回 False"""
        b = Board("XO.......")
        self.assertEqual(b.put(0, 'O'), False, "0 号格已经有 X，下不了，put 交回 False")

    def test_10(self):
        """下不了就什么都不改"""
        b = Board("XO.......")
        b.put(0, 'O')
        self.assertEqual(b.get_cells(), "XO.......", "下不了就什么都不改")

    def test_11(self):
        """没有 9 号格，put 交回 False"""
        b = Board(".........")
        self.assertEqual(b.put(9, 'X'), False, "没有 9 号格，put 交回 False")

    def test_12(self):
        """同一盘连下两步"""
        b = Board(".........")
        b.put(0, 'X')
        b.put(4, 'O')
        self.assertEqual(b.get_cells(), "X...O....", "同一盘连下两步")


if __name__ == "__main__":
    unittest.main(verbosity=2)
