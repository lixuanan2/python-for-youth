# 第 2 关测试：整句加密、解密
# 老师提供，学生不用改。怎么运行见 guide.md。
# 最后一行是 OK：全部通过。最后一行是 FAILED：往上找 FAIL 的那几条，看中文说明和 AssertionError 后面的“你的 != 应该的”。

import unittest
import sys

for stream in (sys.stdout, sys.stderr):  # 有的电脑的控制台显示不了中文，换成 UTF-8；学生不用管
    try:
        "中文".encode(stream.encoding or "ascii")
    except (LookupError, UnicodeEncodeError):
        stream.reconfigure(encoding="utf-8")

from cipher import letter_pos, letter_at, shift_letter, encrypt, decrypt


class TestStage2(unittest.TestCase):

    def test_01(self):
        """encrypt：abc 每个字母移 1 个，是 bcd"""
        try:
            got = encrypt("abc", 1)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("encrypt：abc 每个字母移 1 个，是 bcd" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "bcd", "encrypt：abc 每个字母移 1 个，是 bcd")

    def test_02(self):
        """encrypt：xyz 移 3 个，过了 z 从头数，是 abc"""
        try:
            got = encrypt("xyz", 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("encrypt：xyz 移 3 个，过了 z 从头数，是 abc" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "abc", "encrypt：xyz 移 3 个，过了 z 从头数，是 abc")

    def test_03(self):
        """encrypt：空格留着，ni hao 移 1 个是 oj ibp"""
        try:
            got = encrypt("ni hao", 1)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("encrypt：空格留着，ni hao 移 1 个是 oj ibp" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "oj ibp", "encrypt：空格留着，ni hao 移 1 个是 oj ibp")

    def test_04(self):
        """encrypt：标点和数字留着"""
        try:
            got = encrypt("go, 3 ren!", 2)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("encrypt：标点和数字留着" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "iq, 3 tgp!", "encrypt：标点和数字留着")

    def test_05(self):
        """encrypt：大写字母留着，Hi 移 1 个是 Hj"""
        try:
            got = encrypt("Hi", 1)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("encrypt：大写字母留着，Hi 移 1 个是 Hj" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "Hj", "encrypt：大写字母留着，Hi 移 1 个是 Hj")

    def test_06(self):
        """encrypt：钥匙是 0，一个字都不变"""
        try:
            got = encrypt("abc", 0)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("encrypt：钥匙是 0，一个字都不变" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "abc", "encrypt：钥匙是 0，一个字都不变")

    def test_07(self):
        """encrypt：钥匙是 26，转一圈，一个字都不变"""
        try:
            got = encrypt("abc", 26)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("encrypt：钥匙是 26，转一圈，一个字都不变" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "abc", "encrypt：钥匙是 26，转一圈，一个字都不变")

    def test_08(self):
        """encrypt：空的一句话，交回空的"""
        try:
            got = encrypt("", 5)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("encrypt：空的一句话，交回空的" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "", "encrypt：空的一句话，交回空的")

    def test_09(self):
        """encrypt：整句移 3 个"""
        try:
            got = encrypt("wo men ming tian qu gong yuan wan", 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("encrypt：整句移 3 个" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "zr phq plqj wldq tx jrqj bxdq zdq", "encrypt：整句移 3 个")

    def test_10(self):
        """decrypt：bcd 往回移 1 个，是 abc"""
        try:
            got = decrypt("bcd", 1)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("decrypt：bcd 往回移 1 个，是 abc" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "abc", "decrypt：bcd 往回移 1 个，是 abc")

    def test_11(self):
        """decrypt：abc 往回移 3 个，是 xyz"""
        try:
            got = decrypt("abc", 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("decrypt：abc 往回移 3 个，是 xyz" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "xyz", "decrypt：abc 往回移 3 个，是 xyz")

    def test_12(self):
        """decrypt：oj ibp 往回移 1 个，是 ni hao"""
        try:
            got = decrypt("oj ibp", 1)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("decrypt：oj ibp 往回移 1 个，是 ni hao" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "ni hao", "decrypt：oj ibp 往回移 1 个，是 ni hao")

    def test_13(self):
        """decrypt：先加密再解密，变回原来那句"""
        try:
            got = decrypt(encrypt("bao zang mai zai da shu xia mian", 7), 7)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("decrypt：先加密再解密，变回原来那句" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "bao zang mai zai da shu xia mian", "decrypt：先加密再解密，变回原来那句")

    def test_14(self):
        """decrypt：钥匙是 -1，等于往后移 1 个"""
        try:
            got = decrypt("abc", -1)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("decrypt：钥匙是 -1，等于往后移 1 个" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "bcd", "decrypt：钥匙是 -1，等于往后移 1 个")


if __name__ == "__main__":
    unittest.main(verbosity=2)
