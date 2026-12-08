# 第 1 关测试：字母和数字
# 老师提供，学生不用改。怎么运行见 guide.md。
# 最后一行是 OK：全部通过。最后一行是 FAILED：往上找 FAIL 的那几条，看中文说明和 AssertionError 后面的“你的 != 应该的”。

import unittest
import sys

for stream in (sys.stdout, sys.stderr):  # 有的电脑的控制台显示不了中文，换成 UTF-8；学生不用管
    try:
        "中文".encode(stream.encoding or "ascii")
    except (LookupError, UnicodeEncodeError):
        stream.reconfigure(encoding="utf-8")

from cipher import letter_pos, letter_at, shift_letter


class TestStage1(unittest.TestCase):

    def test_01(self):
        """letter_pos：a 是第 0 个字母"""
        try:
            got = letter_pos('a')
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("letter_pos：a 是第 0 个字母" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "letter_pos：a 是第 0 个字母")

    def test_02(self):
        """letter_pos：c 是第 2 个字母"""
        try:
            got = letter_pos('c')
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("letter_pos：c 是第 2 个字母" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 2, "letter_pos：c 是第 2 个字母")

    def test_03(self):
        """letter_pos：z 是第 25 个字母"""
        try:
            got = letter_pos('z')
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("letter_pos：z 是第 25 个字母" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 25, "letter_pos：z 是第 25 个字母")

    def test_04(self):
        """letter_pos：空格不是字母，交回 -1"""
        try:
            got = letter_pos(' ')
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("letter_pos：空格不是字母，交回 -1" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, -1, "letter_pos：空格不是字母，交回 -1")

    def test_05(self):
        """letter_pos：只认小写字母：大写的 A 交回 -1"""
        try:
            got = letter_pos('A')
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("letter_pos：只认小写字母：大写的 A 交回 -1" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, -1, "letter_pos：只认小写字母：大写的 A 交回 -1")

    def test_06(self):
        """letter_pos：数字 3 不是字母，交回 -1"""
        try:
            got = letter_pos('3')
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("letter_pos：数字 3 不是字母，交回 -1" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, -1, "letter_pos：数字 3 不是字母，交回 -1")

    def test_07(self):
        """letter_pos：感叹号不是字母，交回 -1"""
        try:
            got = letter_pos('!')
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("letter_pos：感叹号不是字母，交回 -1" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, -1, "letter_pos：感叹号不是字母，交回 -1")

    def test_08(self):
        """letter_at：第 0 个是 a"""
        try:
            got = letter_at(0)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("letter_at：第 0 个是 a" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 'a', "letter_at：第 0 个是 a")

    def test_09(self):
        """letter_at：第 25 个是 z"""
        try:
            got = letter_at(25)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("letter_at：第 25 个是 z" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 'z', "letter_at：第 25 个是 z")

    def test_10(self):
        """letter_at：26 转了一圈，回到 a"""
        try:
            got = letter_at(26)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("letter_at：26 转了一圈，回到 a" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 'a', "letter_at：26 转了一圈，回到 a")

    def test_11(self):
        """letter_at：27 转了一圈，是 b"""
        try:
            got = letter_at(27)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("letter_at：27 转了一圈，是 b" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 'b', "letter_at：27 转了一圈，是 b")

    def test_12(self):
        """letter_at：52 转了两圈，回到 a"""
        try:
            got = letter_at(52)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("letter_at：52 转了两圈，回到 a" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 'a', "letter_at：52 转了两圈，回到 a")

    def test_13(self):
        """letter_at：100 转了三圈还多 22，是 w"""
        try:
            got = letter_at(100)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("letter_at：100 转了三圈还多 22，是 w" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 'w', "letter_at：100 转了三圈还多 22，是 w")

    def test_14(self):
        """letter_at：-1 往回退一个，是 z"""
        try:
            got = letter_at(-1)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("letter_at：-1 往回退一个，是 z" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 'z', "letter_at：-1 往回退一个，是 z")

    def test_15(self):
        """letter_at：-26 往回退一圈，回到 a"""
        try:
            got = letter_at(-26)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("letter_at：-26 往回退一圈，回到 a" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 'a', "letter_at：-26 往回退一圈，回到 a")

    def test_16(self):
        """letter_at：-27 往回退一圈多一个，是 z"""
        try:
            got = letter_at(-27)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("letter_at：-27 往回退一圈多一个，是 z" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 'z', "letter_at：-27 往回退一圈多一个，是 z")

    def test_17(self):
        """shift_letter：a 往后移 3 个是 d"""
        try:
            got = shift_letter('a', 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("shift_letter：a 往后移 3 个是 d" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 'd', "shift_letter：a 往后移 3 个是 d")

    def test_18(self):
        """shift_letter：x 往后移 3 个，过了 z 从 a 接着数，是 a"""
        try:
            got = shift_letter('x', 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("shift_letter：x 往后移 3 个，过了 z 从 a 接着数，是 a" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 'a', "shift_letter：x 往后移 3 个，过了 z 从 a 接着数，是 a")

    def test_19(self):
        """shift_letter：z 往后移 1 个是 a"""
        try:
            got = shift_letter('z', 1)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("shift_letter：z 往后移 1 个是 a" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 'a', "shift_letter：z 往后移 1 个是 a")

    def test_20(self):
        """shift_letter：d 往前移 3 个是 a"""
        try:
            got = shift_letter('d', -3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("shift_letter：d 往前移 3 个是 a" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 'a', "shift_letter：d 往前移 3 个是 a")

    def test_21(self):
        """shift_letter：a 往前移 1 个是 z"""
        try:
            got = shift_letter('a', -1)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("shift_letter：a 往前移 1 个是 z" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 'z', "shift_letter：a 往前移 1 个是 z")

    def test_22(self):
        """shift_letter：移 26 个正好一圈，还是 c"""
        try:
            got = shift_letter('c', 26)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("shift_letter：移 26 个正好一圈，还是 c" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 'c', "shift_letter：移 26 个正好一圈，还是 c")

    def test_23(self):
        """shift_letter：移 29 个等于移 3 个，c 变 f"""
        try:
            got = shift_letter('c', 29)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("shift_letter：移 29 个等于移 3 个，c 变 f" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 'f', "shift_letter：移 29 个等于移 3 个，c 变 f")

    def test_24(self):
        """shift_letter：往前移 28 个等于往前移 2 个，b 变 z"""
        try:
            got = shift_letter('b', -28)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("shift_letter：往前移 28 个等于往前移 2 个，b 变 z" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 'z', "shift_letter：往前移 28 个等于往前移 2 个，b 变 z")

    def test_25(self):
        """shift_letter：空格不移，还是空格"""
        try:
            got = shift_letter(' ', 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("shift_letter：空格不移，还是空格" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, ' ', "shift_letter：空格不移，还是空格")

    def test_26(self):
        """shift_letter：大写字母不移，还是 A"""
        try:
            got = shift_letter('A', 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("shift_letter：大写字母不移，还是 A" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 'A', "shift_letter：大写字母不移，还是 A")

    def test_27(self):
        """shift_letter：标点不移，还是 !"""
        try:
            got = shift_letter('!', 5)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("shift_letter：标点不移，还是 !" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, '!', "shift_letter：标点不移，还是 !")


if __name__ == "__main__":
    unittest.main(verbosity=2)
