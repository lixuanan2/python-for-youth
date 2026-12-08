# 第 4 关测试：破解报告
# 老师提供，学生不用改。怎么运行见 guide.md。
# 最后一行是 OK：全部通过。最后一行是 FAILED：往上找 FAIL 的那几条，看中文说明和 AssertionError 后面的“你的 != 应该的”。

import unittest
import sys

for stream in (sys.stdout, sys.stderr):  # 有的电脑的控制台显示不了中文，换成 UTF-8；学生不用管
    try:
        "中文".encode(stream.encoding or "ascii")
    except (LookupError, UnicodeEncodeError):
        stream.reconfigure(encoding="utf-8")

from cipher import letter_pos, letter_at, shift_letter, encrypt, decrypt, count_letters, score, best_key, make_report, better, crack


class TestStage4(unittest.TestCase):

    def test_01(self):
        """make_report：钥匙记的是 1"""
        try:
            r = make_report("dbc", 1)
            got = r["key"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("make_report：钥匙记的是 1" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 1, "make_report：钥匙记的是 1")

    def test_02(self):
        """make_report：dbc 用钥匙 1 解出来是 cab"""
        try:
            r = make_report("dbc", 1)
            got = r["plain"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("make_report：dbc 用钥匙 1 解出来是 cab" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "cab", "make_report：dbc 用钥匙 1 解出来是 cab")

    def test_03(self):
        """make_report：cab 得 4 + 9 + 5 = 18 分"""
        try:
            r = make_report("dbc", 1)
            got = r["score"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("make_report：cab 得 4 + 9 + 5 = 18 分" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 18, "make_report：cab 得 4 + 9 + 5 = 18 分")

    def test_04(self):
        """make_report：钥匙 0，解出来就是原来那句"""
        try:
            r = make_report("ni hao", 0)
            got = r["plain"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("make_report：钥匙 0，解出来就是原来那句" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "ni hao", "make_report：钥匙 0，解出来就是原来那句")

    def test_05(self):
        """better：后一份分高，交回后一份"""
        try:
            r = better(make_report("bj", 0), make_report("bj", 1))
            got = r["key"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("better：后一份分高，交回后一份" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 1, "better：后一份分高，交回后一份")

    def test_06(self):
        """better：前一份分高，交回前一份"""
        try:
            r = better(make_report("bj", 1), make_report("bj", 0))
            got = r["key"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("better：前一份分高，交回前一份" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 1, "better：前一份分高，交回前一份")

    def test_07(self):
        """better：一样高分，留前一份"""
        try:
            r = better(make_report("ab", 0), make_report("ba", 0))
            got = r["plain"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("better：一样高分，留前一份" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "ab", "better：一样高分，留前一份")

    def test_08(self):
        """crack：用 5 加密的整句，报告的钥匙是 5"""
        try:
            r = crack(encrypt("wo men ming tian qu gong yuan wan", 5))
            got = r["key"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("crack：用 5 加密的整句，报告的钥匙是 5" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 5, "crack：用 5 加密的整句，报告的钥匙是 5")

    def test_09(self):
        """crack：报告里解出来的就是原话"""
        try:
            r = crack(encrypt("wo men ming tian qu gong yuan wan", 5))
            got = r["plain"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("crack：报告里解出来的就是原话" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "wo men ming tian qu gong yuan wan", "crack：报告里解出来的就是原话")

    def test_10(self):
        """crack：报告的分数是原话的分数"""
        try:
            r = crack(encrypt("wo men ming tian qu gong yuan wan", 5))
            got = r["score"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("crack：报告的分数是原话的分数" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 184, "crack：报告的分数是原话的分数")

    def test_11(self):
        """crack：用 25 加密的整句，钥匙是 25（最后一把也要试）"""
        try:
            r = crack(encrypt("fang xue hou zai cao chang jian", 25))
            got = r["key"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("crack：用 25 加密的整句，钥匙是 25（最后一把也要试）" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 25, "crack：用 25 加密的整句，钥匙是 25（最后一把也要试）")

    def test_12(self):
        """crack：没加密的话，钥匙是 0"""
        try:
            r = crack("bao zang mai zai da shu xia mian")
            got = r["key"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("crack：没加密的话，钥匙是 0" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "crack：没加密的话，钥匙是 0")

    def test_13(self):
        """crack：空的一句话，钥匙 0，解出来也是空的"""
        try:
            r = crack("")
            got = r["plain"]
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("crack：空的一句话，钥匙 0，解出来也是空的" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "", "crack：空的一句话，钥匙 0，解出来也是空的")


if __name__ == "__main__":
    unittest.main(verbosity=2)
