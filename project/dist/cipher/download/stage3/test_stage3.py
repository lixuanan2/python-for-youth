# 第 3 关测试：给一句话打分
# 老师提供，学生不用改。怎么运行见 guide.md。
# 最后一行是 OK：全部通过。最后一行是 FAILED：往上找 FAIL 的那几条，看中文说明和 AssertionError 后面的“你的 != 应该的”。

import unittest
import sys

for stream in (sys.stdout, sys.stderr):  # 有的电脑的控制台显示不了中文，换成 UTF-8；学生不用管
    try:
        "中文".encode(stream.encoding or "ascii")
    except (LookupError, UnicodeEncodeError):
        stream.reconfigure(encoding="utf-8")

from cipher import letter_pos, letter_at, shift_letter, encrypt, decrypt, count_letters, score, best_key


class TestStage3(unittest.TestCase):

    def test_01(self):
        """count_letters：ni hao 有 5 个字母（空格不算）"""
        try:
            got = count_letters("ni hao")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("count_letters：ni hao 有 5 个字母（空格不算）" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 5, "count_letters：ni hao 有 5 个字母（空格不算）")

    def test_02(self):
        """count_letters：空的一句话，0 个字母"""
        try:
            got = count_letters("")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("count_letters：空的一句话，0 个字母" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "count_letters：空的一句话，0 个字母")

    def test_03(self):
        """count_letters：a b c! 有 3 个字母"""
        try:
            got = count_letters("a b c!")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("count_letters：a b c! 有 3 个字母" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 3, "count_letters：a b c! 有 3 个字母")

    def test_04(self):
        """count_letters：大写字母不算，ABC 是 0 个"""
        try:
            got = count_letters("ABC")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("count_letters：大写字母不算，ABC 是 0 个" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "count_letters：大写字母不算，ABC 是 0 个")

    def test_05(self):
        """count_letters：123 go 有 2 个字母"""
        try:
            got = count_letters("123 go")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("count_letters：123 go 有 2 个字母" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 2, "count_letters：123 go 有 2 个字母")

    def test_06(self):
        """score：a 得 9 分"""
        try:
            got = score("a")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("score：a 得 9 分" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 9, "score：a 得 9 分")

    def test_07(self):
        """score：v 得 0 分"""
        try:
            got = score("v")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("score：v 得 0 分" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "score：v 得 0 分")

    def test_08(self):
        """score：ai 是 9 + 9 = 18 分"""
        try:
            got = score("ai")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("score：ai 是 9 + 9 = 18 分" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 18, "score：ai 是 9 + 9 = 18 分")

    def test_09(self):
        """score：空格不得分，a a 还是 18 分"""
        try:
            got = score("a a")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("score：空格不得分，a a 还是 18 分" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 18, "score：空格不得分，a a 还是 18 分")

    def test_10(self):
        """score：ni hao 是 8 + 9 + 7 + 9 + 8 = 41 分"""
        try:
            got = score("ni hao")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("score：ni hao 是 8 + 9 + 7 + 9 + 8 = 41 分" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 41, "score：ni hao 是 8 + 9 + 7 + 9 + 8 = 41 分")

    def test_11(self):
        """score：没有字母，0 分"""
        try:
            got = score("!? 12")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("score：没有字母，0 分" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "score：没有字母，0 分")

    def test_12(self):
        """score：大写字母不得分，Ab 只算 b，5 分"""
        try:
            got = score("Ab")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("score：大写字母不得分，Ab 只算 b，5 分" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 5, "score：大写字母不得分，Ab 只算 b，5 分")

    def test_13(self):
        """best_key：用 3 加密的整句，猜出钥匙 3"""
        try:
            got = best_key(encrypt("wo men ming tian qu gong yuan wan", 3))
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("best_key：用 3 加密的整句，猜出钥匙 3" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 3, "best_key：用 3 加密的整句，猜出钥匙 3")

    def test_14(self):
        """best_key：用 7 加密的整句，猜出钥匙 7"""
        try:
            got = best_key(encrypt("bao zang mai zai da shu xia mian", 7))
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("best_key：用 7 加密的整句，猜出钥匙 7" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 7, "best_key：用 7 加密的整句，猜出钥匙 7")

    def test_15(self):
        """best_key：用 25 加密的整句，猜出钥匙 25（最后一把钥匙也要试）"""
        try:
            got = best_key(encrypt("fang xue hou zai cao chang jian", 25))
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("best_key：用 25 加密的整句，猜出钥匙 25（最后一把钥匙也要试）" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 25, "best_key：用 25 加密的整句，猜出钥匙 25（最后一把钥匙也要试）")

    def test_16(self):
        """best_key：没加密的话，钥匙是 0"""
        try:
            got = best_key("wo men ming tian qu gong yuan wan")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("best_key：没加密的话，钥匙是 0" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "best_key：没加密的话，钥匙是 0")

    def test_17(self):
        """best_key：没有字母，每把钥匙一样高分，留最小的 0"""
        try:
            got = best_key("123 !")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("best_key：没有字母，每把钥匙一样高分，留最小的 0" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "best_key：没有字母，每把钥匙一样高分，留最小的 0")


if __name__ == "__main__":
    unittest.main(verbosity=2)
