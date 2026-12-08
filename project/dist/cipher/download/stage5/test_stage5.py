# 第 5 关测试：口令密码
# 老师提供，学生不用改。怎么运行见 guide.md。
# 最后一行是 OK：全部通过。最后一行是 FAILED：往上找 FAIL 的那几条，看中文说明和 AssertionError 后面的“你的 != 应该的”。

import unittest
import sys

for stream in (sys.stdout, sys.stderr):  # 有的电脑的控制台显示不了中文，换成 UTF-8；学生不用管
    try:
        "中文".encode(stream.encoding or "ascii")
    except (LookupError, UnicodeEncodeError):
        stream.reconfigure(encoding="utf-8")

from cipher import letter_pos, letter_at, shift_letter, encrypt, decrypt, count_letters, score, best_key, make_report, better, crack, word_shift, encrypt_word, decrypt_word


class TestStage5(unittest.TestCase):

    def test_01(self):
        """word_shift：口令 abc 的第 0 个字母 a，移 0 个"""
        try:
            got = word_shift("abc", 0)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("word_shift：口令 abc 的第 0 个字母 a，移 0 个" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "word_shift：口令 abc 的第 0 个字母 a，移 0 个")

    def test_02(self):
        """word_shift：口令 abc 的第 1 个字母 b，移 1 个"""
        try:
            got = word_shift("abc", 1)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("word_shift：口令 abc 的第 1 个字母 b，移 1 个" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 1, "word_shift：口令 abc 的第 1 个字母 b，移 1 个")

    def test_03(self):
        """word_shift：口令用完了从头再来，第 3 个又是 a"""
        try:
            got = word_shift("abc", 3)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("word_shift：口令用完了从头再来，第 3 个又是 a" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 0, "word_shift：口令用完了从头再来，第 3 个又是 a")

    def test_04(self):
        """word_shift：口令 key，第 4 个是 e，移 4 个"""
        try:
            got = word_shift("key", 4)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("word_shift：口令 key，第 4 个是 e，移 4 个" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 4, "word_shift：口令 key，第 4 个是 e，移 4 个")

    def test_05(self):
        """word_shift：口令只有一个字母 b，第几个都移 1 个"""
        try:
            got = word_shift("b", 10)
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("word_shift：口令只有一个字母 b，第几个都移 1 个" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, 1, "word_shift：口令只有一个字母 b，第几个都移 1 个")

    def test_06(self):
        """encrypt_word：aaa 用口令 abc，分别移 0、1、2 个，是 abc"""
        try:
            got = encrypt_word("aaa", "abc")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("encrypt_word：aaa 用口令 abc，分别移 0、1、2 个，是 abc" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "abc", "encrypt_word：aaa 用口令 abc，分别移 0、1、2 个，是 abc")

    def test_07(self):
        """encrypt_word：xyz 用口令 bcd，分别移 1、2、3 个，是 yac"""
        try:
            got = encrypt_word("xyz", "bcd")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("encrypt_word：xyz 用口令 bcd，分别移 1、2、3 个，是 yac" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "yac", "encrypt_word：xyz 用口令 bcd，分别移 1、2、3 个，是 yac")

    def test_08(self):
        """encrypt_word：口令只有一个字母 b，和移 1 个一样"""
        try:
            got = encrypt_word("ni hao", "b")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("encrypt_word：口令只有一个字母 b，和移 1 个一样" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "oj ibp", "encrypt_word：口令只有一个字母 b，和移 1 个一样")

    def test_09(self):
        """encrypt_word：空格不用掉口令的字母，a a a 是 a b c"""
        try:
            got = encrypt_word("a a a", "abc")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("encrypt_word：空格不用掉口令的字母，a a a 是 a b c" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "a b c", "encrypt_word：空格不用掉口令的字母，a a a 是 a b c")

    def test_10(self):
        """encrypt_word：大写字母、空格不移，也不用掉口令的字母"""
        try:
            got = encrypt_word("Hi there", "ab")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("encrypt_word：大写字母、空格不移，也不用掉口令的字母" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "Hi uhfrf", "encrypt_word：大写字母、空格不移，也不用掉口令的字母")

    def test_11(self):
        """encrypt_word：整句用口令 mima"""
        try:
            got = encrypt_word("bao zang mai zai da shu xia mian", "mima")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("encrypt_word：整句用口令 mima" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "nia zmvs mmq lau lm stc jim uuaz", "encrypt_word：整句用口令 mima")

    def test_12(self):
        """decrypt_word：abc 用口令 abc 解回来，是 aaa"""
        try:
            got = decrypt_word("abc", "abc")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("decrypt_word：abc 用口令 abc 解回来，是 aaa" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "aaa", "decrypt_word：abc 用口令 abc 解回来，是 aaa")

    def test_13(self):
        """decrypt_word：yac 用口令 bcd 解回来，是 xyz"""
        try:
            got = decrypt_word("yac", "bcd")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("decrypt_word：yac 用口令 bcd 解回来，是 xyz" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "xyz", "decrypt_word：yac 用口令 bcd 解回来，是 xyz")

    def test_14(self):
        """decrypt_word：空格不用掉口令的字母，a b c 解回 a a a"""
        try:
            got = decrypt_word("a b c", "abc")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("decrypt_word：空格不用掉口令的字母，a b c 解回 a a a" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "a a a", "decrypt_word：空格不用掉口令的字母，a b c 解回 a a a")

    def test_15(self):
        """decrypt_word：先用口令加密再解密，变回原来那句"""
        try:
            got = decrypt_word(encrypt_word("fang xue hou zai cao chang jian", "mima"), "mima")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("decrypt_word：先用口令加密再解密，变回原来那句" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "fang xue hou zai cao chang jian", "decrypt_word：先用口令加密再解密，变回原来那句")

    def test_16(self):
        """encrypt_word：口令是空的，原样交回"""
        try:
            got = encrypt_word("abc", "")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("encrypt_word：口令是空的，原样交回" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "abc", "encrypt_word：口令是空的，原样交回")

    def test_17(self):
        """decrypt_word：口令是空的，原样交回"""
        try:
            got = decrypt_word("abc", "")
        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪
            self.fail("decrypt_word：口令是空的，原样交回" + "（运行出错：" + type(e).__name__ + ": " + str(e) + "）")
        self.assertEqual(got, "abc", "decrypt_word：口令是空的，原样交回")


if __name__ == "__main__":
    unittest.main(verbosity=2)
