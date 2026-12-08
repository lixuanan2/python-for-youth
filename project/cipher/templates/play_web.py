# 密码小队 —— 老师的网页版前端“密码转盘”（第 @STAGE@ 关）。学生不用改，也不用看懂。
# 先运行 test_stage@STAGE@.py，全部通过以后再运行这个文件：它会打开浏览器，在网页上用你写的函数。
# 每做完一关，网页上就多一样东西：
#   第 1 关：密码转盘，换钥匙就转（letter_at、shift_letter），点字母看它是第几个（letter_pos）
#   第 2 关：加密、解密一句话（encrypt、decrypt）
#   第 3 关：破解老师的密信，26 把钥匙的分数排出来（count_letters、score、best_key）
#   第 4 关：破解报告（make_report、better、crack）
#   第 5 关：口令加密、解密，打开最后一封信（word_shift、encrypt_word、decrypt_word）
# 后面几关的东西在网页上是灰的，写着“第 N 关解锁”。它和 play.py 用的是同一组函数，你写的 cipher.py 一行都不用改。
# 网页在 web 文件夹里，不用图片。
#
# 网页和这个文件怎么说话（以后别的语言的后端照这一套做）：
#   POST /api/wheel    发 {"k": 3}                                转盘：每个字母移 k 个变成什么
#   POST /api/pos      发 {"ch": "c"}                             这个字母是第几个
#   POST /api/letters  发 {}                                      老师的密信
#   POST /api/lock     发 {"how": "encrypt", "text": "…", "k": 3}  加密、解密一句话（第 2 关起）
#   POST /api/crack    发 {"i": 1}                                破解第几封密信（第 3 关起）
#   POST /api/word     发 {"how": "encrypt", "text": "…", "word": "mima"}   口令加密、解密（第 5 关起）
#   回的都是 JSON，calls 是这一步调用了你的哪些函数、交回了什么：
#     {"ok": true, "top": ["a", …], "bottom": ["d", …], "calls": [...]}
#     {"ok": false, "error": "先让 test_stage3.py 全部通过。", "detail": "..."}   你的函数出错了，或者交回的东西不对
# 只在这台电脑上打开（127.0.0.1），别的电脑连不进来。按 Ctrl+C 结束。

import json
import os
import sys
import threading
import traceback
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer

import cipher

for stream in (sys.stdout, sys.stderr):  # 有的电脑的控制台显示不了中文，换成 UTF-8；学生不用管
    try:
        "中文".encode(stream.encoding or "ascii")
    except (LookupError, UnicodeEncodeError):
        stream.reconfigure(encoding="utf-8")

STAGE = @STAGE@
HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.join(HERE, "web")
HINT = "先让 test_stage@STAGE@.py 全部通过。"
TYPES = {".html": "text/html; charset=utf-8", ".png": "image/png", ".svg": "image/svg+xml", ".css": "text/css", ".js": "text/javascript"}
ABC = "abcdefghijklmnopqrstuvwxyz"  # 前端自己检查用，和你的函数无关
# 老师的密信，和 play.py 里的一样：前四封各用一把钥匙，最后一封用了口令，口令藏在第 4 封里
LETTERS = [
    "kxdq blqj mld ux pl pd aldr gxl",
    "xtyr etly qlyr ifp klt nlz nslyr ut sp",
    "fc qo wuha tuc dcui mbc bio gcuh xy aoc tc fc",
    "gbp ovb fp mlun epu kl rvb spun zop epun epun",
    "dwam uq ao jma cxv pnbvt rb yhgk jh xbv ja",
]
calls = []  # 这一步调用了你的哪些函数；网页右边列出来


class Trouble(Exception):
    # 你的函数出错了，或者交回来的东西不对
    pass


def shown(value):
    # 网页上怎么写一个值：报告写成字典，字符串加引号
    if type(value) == dict:
        return "{" + ", ".join(shown(k) + ": " + shown(v) for k, v in value.items()) + "}"
    if type(value) == str:
        return '"' + value + '"' if len(value) != 1 else "'" + value + "'"
    return repr(value)


def call(function, *args):
    # 调用你写的函数，记下它交回了什么；出错时找出是 cipher.py 的哪一行
    name = function.__name__
    try:
        got = function(*args)
    except Exception as e:
        where = name
        for frame in traceback.extract_tb(e.__traceback__):
            if frame.filename.endswith("cipher.py"):
                where = "cipher.py 第 " + str(frame.lineno) + " 行：" + (frame.line or "")
        raise Trouble(where + "（" + type(e).__name__ + ": " + str(e) + "）")
    calls.append(name + "(" + ", ".join(shown(a) for a in args) + ") 交回 " + shown(got))
    return got


def need(ok, what):
    if not ok:
        raise Trouble(what)


def a_letter(got, name):
    need(type(got) == str and len(got) == 1, name + " 要交回一个字符，交回的是 " + shown(got))
    return got


def a_text(got, name):
    need(type(got) == str, name + " 要交回一句话（字符串），交回的是 " + shown(got))
    return got


def an_int(got, name):
    need(type(got) == int, name + " 要交回整数，交回的是 " + shown(got))
    return got


def a_report(got, name):
    need(type(got) == dict and "key" in got and "plain" in got and "score" in got,
         name + " 要交回破解报告（字典里要有 key、plain、score），交回的是 " + shown(got))
    return {"key": an_int(got["key"], name + " 的 key"), "plain": a_text(got["plain"], name + " 的 plain"),
            "score": an_int(got["score"], name + " 的 score")}


def wheel(k):
    top, bottom = [], []
    for p in range(26):
        ch = a_letter(call(cipher.letter_at, p), "letter_at")
        top.append(ch)
        bottom.append(a_letter(call(cipher.shift_letter, ch, k), "shift_letter"))
    return {"ok": True, "k": k, "top": top, "bottom": bottom}


def crack(i):
    text = LETTERS[i - 1]
    if i == len(LETTERS):
        if STAGE >= 5:
            return {"ok": True, "i": i, "text": text, "word": True,
                    "message": "这一封用的是口令，一把钥匙解不开。它已经放进上面的框了：口令藏在第 4 封信里，填好口令，点“用口令解密”。"}
        return {"ok": True, "i": i, "text": text, "word": True, "message": "这一封用的是口令，一把钥匙解不开，到第 5 关再拆。"}
    rows = []
    for k in range(26):
        plain = a_text(call(cipher.decrypt, text, k), "decrypt")
        rows.append({"key": k, "plain": plain, "score": an_int(call(cipher.score, plain), "score")})
    got = {"ok": True, "i": i, "text": text, "rows": rows,
           "count": an_int(call(cipher.count_letters, text), "count_letters"),
           "best": an_int(call(cipher.best_key, text), "best_key")}
    if STAGE >= 4:
        got["report"] = a_report(call(cipher.crack, text), "crack")
    return got


def clean_word(typed):
    # 口令只留字母，大写当小写：打成 "xing xing" 或 "XingXing"，用的都是 xingxing（和 play.py 一样）
    word = ""
    for ch in typed.lower():
        if "a" <= ch <= "z":
            word = word + ch
    return word


def answer(path, asked):
    del calls[:]
    try:
        if path == "/api/wheel":
            got = wheel(int(asked.get("k", 3)))
        elif path == "/api/pos":
            ch = str(asked.get("ch", "a"))[:1]
            got = {"ok": True, "ch": ch, "pos": an_int(call(cipher.letter_pos, ch), "letter_pos")}
        elif path == "/api/letters":
            got = {"ok": True, "letters": LETTERS}
        elif path == "/api/lock":
            if STAGE < 2:
                return {"ok": False, "message": "加密、解密要等第 2 关解锁。", "calls": []}
            function = cipher.encrypt if asked.get("how") == "encrypt" else cipher.decrypt
            got = {"ok": True, "result": a_text(call(function, str(asked.get("text", "")), int(asked.get("k", 3))), function.__name__)}
        elif path == "/api/crack":
            if STAGE < 3:
                return {"ok": False, "message": "破解要等第 3 关解锁。", "calls": []}
            i = int(asked.get("i", 1))
            got = crack(i if 1 <= i <= len(LETTERS) else 1)
        elif path == "/api/word":
            if STAGE < 5:
                return {"ok": False, "message": "口令要等第 5 关解锁。", "calls": []}
            typed = str(asked.get("word", ""))
            word = clean_word(typed)
            function = cipher.encrypt_word if asked.get("how") == "encrypt" else cipher.decrypt_word
            got = {"ok": True, "word": word, "cleaned": word != typed,
                   "result": a_text(call(function, str(asked.get("text", "")), word), function.__name__)}
        else:
            got = {"ok": False, "message": "没有这个接口：" + path}
    except Trouble as e:
        got = {"ok": False, "error": HINT, "detail": str(e)}
    except Exception as e:  # 交回的东西不对，前端用它时出了错
        got = {"ok": False, "error": HINT, "detail": type(e).__name__ + ": " + str(e)}
    got["calls"] = list(calls)
    return got


class Handler(BaseHTTPRequestHandler):
    # http.server 要求这样写一个类；里面只有两件事：送网页文件、回答网页的问题
    def do_GET(self):
        path = self.path.split("?")[0]  # 网址后面的 ?… 不管
        name = "index.html" if path in ("/", "/index.html") else path.lstrip("/")
        file = os.path.normpath(os.path.join(WEB, name))
        if not file.startswith(WEB) or not os.path.isfile(file):
            self.send_error(404)
            return
        with open(file, "rb") as f:
            self.send(f.read(), TYPES.get(os.path.splitext(file)[1], "application/octet-stream"))

    def do_POST(self):
        size = int(self.headers.get("Content-Length", 0))
        try:
            asked = json.loads(self.rfile.read(size) or b"{}")
        except ValueError:
            asked = {}
        self.send(json.dumps(answer(self.path, asked), ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")

    def send(self, data, kind):
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass  # 不在终端里刷屏


def self_test(url):
    # 老师检查用：python play_web.py --selftest。不开浏览器，像网页一样按接口试这一关有的东西
    import urllib.request

    def ask(path, asked=None):
        request = urllib.request.Request(url + path, json.dumps(asked or {}).encode("utf-8"), {"Content-Type": "application/json"})
        got = json.loads(urllib.request.urlopen(request, timeout=10).read().decode("utf-8"))
        if not got.get("ok"):
            print("自检没通过（" + path + "）：" + got.get("error", got.get("message", "")) + " " + got.get("detail", ""))
            sys.exit(1)
        return got

    def need_here(name, ok, detail):
        if not ok:
            print("自检没通过（" + name + "）：" + HINT + " " + detail)
            sys.exit(1)

    page = urllib.request.urlopen(url + "/", timeout=10).read().decode("utf-8")
    if "密码小队" not in page:
        print("自检没通过：网页打不开")
        sys.exit(1)
    done = ["网页"]
    got = ask("/api/wheel", {"k": 3})
    need_here("转盘", "".join(got["top"]) == ABC, "外圈应该是 a 到 z，网页收到的是 " + "".join(got["top"]))
    need_here("转盘", "".join(got["bottom"]) == ABC[3:] + ABC[:3], "钥匙 3 时里圈应该从 d 开始，网页收到的是 " + "".join(got["bottom"]))
    got = ask("/api/pos", {"ch": "c"})
    need_here("第几个", got["pos"] == 2, "c 应该是第 2 个，网页收到的是 " + str(got["pos"]))
    done += ["转盘", "第几个"]
    if STAGE >= 2:
        got = ask("/api/lock", {"how": "encrypt", "text": "ni hao", "k": 1})
        need_here("加密", got["result"] == "oj ibp", "ni hao 用钥匙 1 加密应该是 oj ibp，网页收到的是 " + got["result"])
        got = ask("/api/lock", {"how": "decrypt", "text": "oj ibp", "k": 1})
        need_here("解密", got["result"] == "ni hao", "oj ibp 用钥匙 1 解密应该是 ni hao，网页收到的是 " + got["result"])
        done += ["加密", "解密"]
    if STAGE >= 3:
        got = ask("/api/crack", {"i": 1})
        need_here("破解", got["best"] == 3 and got["rows"][3]["plain"] == "huan ying jia ru mi ma xiao dui",
                  "第 1 封应该是钥匙 3，网页收到的是钥匙 " + str(got["best"]))
        letters = len([ch for ch in LETTERS[0] if ch in ABC])
        need_here("数字母", got["count"] == letters, "第 1 封有 %d 个字母，网页收到的是 %s" % (letters, got["count"]))
        done += ["破解前 4 封"]
    if STAGE >= 4:
        report = ask("/api/crack", {"i": 4})["report"]
        need_here("破解报告", report["key"] == 7 and report["plain"].startswith("zui hou"), "第 4 封的报告应该是钥匙 7，网页收到的是 " + shown(report))
        done.append("破解报告")
    if STAGE >= 5:
        got = ask("/api/word", {"how": "decrypt", "text": LETTERS[-1], "word": "xing xing"})
        need_here("口令", got["word"] == "xingxing" and got["result"] == "gong xi ni men wan cheng le quan bu ren wu",
                  "最后一封用口令 xingxing 解开，网页收到的是 " + got["result"])
        done.append("口令打开最后一封")
    print("自检通过（第 " + str(STAGE) + " 关）：" + "、".join(done) + "都对。")


def main():
    server = HTTPServer(("127.0.0.1", 0), Handler)  # 端口写 0：让电脑自己挑一个空着的
    url = "http://127.0.0.1:" + str(server.server_address[1])
    if "--selftest" in sys.argv:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            self_test(url)
        finally:
            server.shutdown()
        return
    print("密码小队网页版（第 " + str(STAGE) + " 关）：" + url + "/")
    print("浏览器没有自己打开的话，把上面的网址复制到浏览器里。按 Ctrl+C 结束。")
    webbrowser.open(url + "/")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("再见！")


main()
