# 第 3 关测试：谁赢了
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


class TestStage3(unittest.TestCase):

    def test_01(self):
        """0 1 2 三格都是 X"""
        b = Board("XXX......")
        self.assertEqual(b.line_owner(0, 1, 2), 'X', "0 1 2 三格都是 X")

    def test_02(self):
        """0 1 2 不一样，没人占"""
        b = Board("XXO......")
        self.assertEqual(b.line_owner(0, 1, 2), '.', "0 1 2 不一样，没人占")

    def test_03(self):
        """三格都是空的，不算谁占"""
        b = Board(".........")
        self.assertEqual(b.line_owner(0, 1, 2), '.', "三格都是空的，不算谁占")

    def test_04(self):
        """0 3 6 三格都是 O"""
        b = Board("O..O..O..")
        self.assertEqual(b.line_owner(0, 3, 6), 'O', "0 3 6 三格都是 O")

    def test_05(self):
        """斜线 0 4 8 都是 X"""
        b = Board("X...X...X")
        self.assertEqual(b.line_owner(0, 4, 8), 'X', "斜线 0 4 8 都是 X")

    def test_06(self):
        """第一横排 O 赢"""
        b = Board("OOO.X.X..")
        self.assertEqual(b.winner(), 'O', "第一横排 O 赢")

    def test_07(self):
        """第二横排 X 赢"""
        b = Board("...XXX.O.")
        self.assertEqual(b.winner(), 'X', "第二横排 X 赢")

    def test_08(self):
        """差一点但没人赢"""
        b = Board("O.XO.XX..")
        self.assertEqual(b.winner(), '.', "差一点但没人赢")

    def test_09(self):
        """中间一竖 O 赢"""
        b = Board(".O..O..O.")
        self.assertEqual(b.winner(), 'O', "中间一竖 O 赢")

    def test_10(self):
        """左边一竖 0 3 6 X 赢"""
        b = Board("XO.XO.X..")
        self.assertEqual(b.winner(), 'X', "左边一竖 0 3 6 X 赢")

    def test_11(self):
        """右边一竖 2 5 8 O 赢"""
        b = Board("XXO.XO..O")
        self.assertEqual(b.winner(), 'O', "右边一竖 2 5 8 O 赢")

    def test_12(self):
        """斜线 0 4 8 X 赢"""
        b = Board("X...X...X")
        self.assertEqual(b.winner(), 'X', "斜线 0 4 8 X 赢")

    def test_13(self):
        """斜线 2 4 6 O 赢"""
        b = Board("..O.O.O..")
        self.assertEqual(b.winner(), 'O', "斜线 2 4 6 O 赢")

    def test_14(self):
        """最下面一横排 X 赢"""
        b = Board("......XXX")
        self.assertEqual(b.winner(), 'X', "最下面一横排 X 赢")

    def test_15(self):
        """下满了也没人赢，是平局"""
        b = Board("XOXXOOOXX")
        self.assertEqual(b.winner(), '.', "下满了也没人赢，是平局")

    def test_16(self):
        """空棋盘没人赢"""
        b = Board(".........")
        self.assertEqual(b.winner(), '.', "空棋盘没人赢")


if __name__ == "__main__":
    unittest.main(verbosity=2)
