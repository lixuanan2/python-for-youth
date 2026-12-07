# 仓库小帮手 —— 老师的网页版前端（第 @STAGE@ 关）。学生不用改，也不用看懂。
# 先运行 test_stage@STAGE@.py，全部通过以后再运行这个文件：它会打开浏览器，在网页上玩你写的游戏。
# 每做完一关，网页上就多一样东西：
#   第 1 关：画出你的 new_game 读出来的地图          第 2 关：每一格由你的 cell 画；看 board_lines
#   第 3 关：方向键走、推箱子（move）               第 4 关：还差几个、过关（boxes_left、is_won）
#   第 5 关：撤销、重来（undo、restart）            第 6 关：关卡从 levels.txt 读（load_level、count_levels）
#   第 7 关：关卡名字和最好成绩（Level）            第 8 关：成绩存进 best.txt（load_pack、save_best、load_best）
# 后面几关的东西在网页上是灰的，写着“第 N 关解锁”。它和 play.py 用的是同一组函数，你写的 sokoban.py 一行都不用改。
# 网页在 web 文件夹里，图片在 web/assets：wall、floor、target、box、box_on、player。换成自己画的也行，文件名不变就好。
#
# 网页和这个文件怎么说话（以后别的语言的后端照这一套做）：
#   POST /api/levels   发 {}              回一共几关、每关的名字
#   POST /api/start    发 {"level": 1}    开第几关
#   POST /api/move     发 {"dir": "U"}    走一步（第 3 关起）
#   POST /api/undo、/api/restart  发 {}   撤销、重来（第 5 关起）
#   POST /api/lines    发 {}              看 board_lines 交回什么（第 2 关起）
#   回的都是 JSON，calls 是这一步调用了你的哪些函数、交回了什么：
#     {"ok": true, "level": 1, "total": 6, "title": "小试身手", "cells": ["########", …], "steps": 0, "moves": "",
#      "left": 1, "won": false, "calls": [...]}
#     {"ok": false, "error": "先让 test_stage3.py 全部通过。", "detail": "..."}   你的函数出错了，或者交回的东西不对
# 只在这台电脑上打开（127.0.0.1），别的电脑连不进来。按 Ctrl+C 结束。

import json
import os
import sys
import threading
import traceback
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer

import sokoban as s

for stream in (sys.stdout, sys.stderr):  # 有的电脑的控制台显示不了中文，换成 UTF-8；学生不用管
    try:
        "中文".encode(stream.encoding or "ascii")
    except (LookupError, UnicodeEncodeError):
        stream.reconfigure(encoding="utf-8")

STAGE = @STAGE@
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)  # 你的函数按文件名读 levels.txt、best.txt：在这个文件所在的文件夹里找；学生不用管
WEB = os.path.join(HERE, "web")
LEVEL_FILE = os.path.join(HERE, "levels.txt")
BEST_FILE = os.path.join(HERE, "best.txt")
HINT = "先让 test_stage@STAGE@.py 全部通过。"
TYPES = {".html": "text/html; charset=utf-8", ".png": "image/png", ".svg": "image/svg+xml", ".css": "text/css", ".js": "text/javascript"}
KEYS = ("game", "rows", "cols", "ground", "boxes", "player", "steps", "moves", "level")
# 第 6 关以前，关卡写在这里（和 levels.txt 里的一样）
BUILT_IN = [
    ("小试身手", ["########", "#@  $ .#", "########"]),
    ("拐个弯", ["#######", "#@    #", "#  $  #", "### # #", "  #  .#", "  #####"]),
    ("三只箱子", ["########", "# .  . #", "# $##$ #", "#  @   #", "## $ ###", " # .  #", " ######"]),
    ("两头跑", ["########", "#  .   #", "# $##$ #", "#@  .  #", "########"]),
    ("绕远路", ["  #####", "###   #", "#  $# ##", "# #  . #", "#  $ # #", "##.@   #", " #######"]),
    ("大仓库", [" #######", " #  .  #", "##$# $ ##", "#  @  . #", "# $##.# #", "#.   $  #", "#########"]),
]
calls = []  # 这一步调用了你的哪些函数；网页右边列出来
now = {"level": 1, "game": None, "pack": None}  # 网页上正在玩的这一盘


class Trouble(Exception):
    # 你的函数出错了，或者交回来的东西不对
    pass


def shown(value):
    # 网页上怎么写一个值：一盘游戏写成 game，太长的列表只写开头
    if type(value) == dict:
        return "game"
    if type(value) == str:
        return '"' + value + '"' if len(value) != 1 else "'" + value + "'"
    if type(value) == list and len(value) > 3:
        return "[" + ", ".join(shown(v) for v in value[:2]) + ", …共 " + str(len(value)) + " 个]"
    if type(value) == list:
        return "[" + ", ".join(shown(v) for v in value) + "]"
    if type(value).__name__ == "Level":
        return "Level"
    return repr(value)


def call(function, *args, name=None):
    # 调用你写的函数，记下它交回了什么；出错时找出是 sokoban.py 的哪一行
    name = name or function.__name__
    try:
        got = function(*args)
    except Exception as e:
        where = name
        for frame in traceback.extract_tb(e.__traceback__):
            if frame.filename.endswith("sokoban.py"):
                where = "sokoban.py 第 " + str(frame.lineno) + " 行：" + (frame.line or "")
        raise Trouble(where + "（" + type(e).__name__ + ": " + str(e) + "）")
    calls.append(name + "(" + ", ".join(shown(a) for a in args) + ") 交回 " + shown(got))
    return got


def check_game(game, name):
    # 交回来的一盘游戏，字典里该有的都要有
    if type(game) != dict or any(k not in game for k in KEYS[1:]):
        raise Trouble(name + " 交回来的不是一盘游戏（字典里要有 " + "、".join(KEYS[1:]) + "）：" + shown(game))
    if len(game["ground"]) != game["rows"] or len(game["boxes"]) != game["rows"]:
        raise Trouble(name + " 交回的 ground、boxes 行数和 rows 不一样")
    return game


def file_titles():
    # 第 7 关还没有 load_title：前端自己从 levels.txt 里找每关的名字
    heads, fresh = [], True
    with open(LEVEL_FILE, encoding="utf-8") as f:
        for text in f:
            text = text.rstrip("\n")
            if text.strip() == "":
                fresh = True
            elif fresh:
                heads.append(text[1:] if text.startswith(";") else "第 %d 关" % (len(heads) + 1))
                fresh = False
    return heads


def pack():
    # 第 7 关起，每关是一个 Level（第 8 关由你的 load_pack 读出来，成绩由 load_best 读回来）
    if now["pack"] is None:
        if STAGE >= 8:
            got = call(s.load_pack, "levels.txt")
            call(s.load_best, "best.txt", got)
        else:
            names = file_titles()
            got = [call(s.Level, names[k], s.load_level("levels.txt", k + 1), name="Level") for k in range(len(names))]
        now["pack"] = got
    return now["pack"]


def total():
    if STAGE >= 7:
        return len(pack())
    if STAGE == 6:
        return call(s.count_levels, "levels.txt")
    return len(BUILT_IN)


def title(k):
    if STAGE >= 7:
        return call(str, pack()[k - 1], name="str")
    if STAGE == 6:
        return "第 %d 关" % k
    return BUILT_IN[k - 1][0]


def start(k):
    if STAGE >= 7:
        return check_game(call(pack()[k - 1].start, name="start"), "start")
    if STAGE == 6:
        lines = call(s.load_level, "levels.txt", k)
    else:
        lines = BUILT_IN[k - 1][1]
    return check_game(call(s.new_game, lines), "new_game")


def look(game, y, x):
    # 一格画成什么。第 2 关起问你的 cell；第 1 关前端自己看字典
    if STAGE >= 2:
        got = s.cell(game, y, x)
        if got not in ("#", " ", ".", "$", "*", "@", "+"):
            raise Trouble("cell(game, %d, %d) 交回 %s，应该是地图上的一个字符" % (y, x, shown(got)))
        return got
    if game["player"] == [y, x]:
        return "@" if game["ground"][y][x] != "." else "+"
    if game["boxes"][y][x]:
        return "$" if game["ground"][y][x] != "." else "*"
    return game["ground"][y][x]


def state():
    game, k = now["game"], now["level"]
    try:
        cells = ["".join(look(game, y, x) for x in range(game["cols"])) for y in range(game["rows"])]
    except Trouble:
        raise
    except Exception as e:  # 你的 cell 出错了，或者字典里的东西不对
        raise Trouble(("cell" if STAGE >= 2 else "new_game 交回的字典") + " 出错了（" + type(e).__name__ + ": " + str(e) + "）")
    if STAGE >= 2:
        calls.append("cell(game, …) 画了 %d 行 %d 列" % (game["rows"], game["cols"]))
    if STAGE >= 4:
        left = call(s.boxes_left, game)
        won = call(s.is_won, game)
        if type(left) != int or type(won) != bool:
            raise Trouble("boxes_left 要交回整数，is_won 要交回 True 或 False")
    else:
        left = sum(row.count("$") for row in cells)  # 第 4 关以前前端自己数
        won = left == 0
    answer = {"ok": True, "level": k, "total": total(), "title": title(k), "cells": cells, "steps": game["steps"],
              "moves": game["moves"], "left": left, "won": won, "best": None}
    if won and STAGE >= 7:
        level = pack()[k - 1]
        call(level.set_best, game["steps"], name="set_best")
        if STAGE >= 8:
            call(s.save_best, "best.txt", pack())
        answer["title"] = title(k)
    return answer


def answer(path, asked):
    del calls[:]
    try:
        if path == "/api/levels":
            got = {"ok": True, "total": total(), "heads": [title(k) for k in range(1, total() + 1)]}
            if got["total"] == 0:
                raise Trouble("读不出关卡：一共 0 关")
        elif path == "/api/start":
            k = int(asked.get("level", 1))
            if not 1 <= k <= total():
                k = 1
            now["level"] = k
            now["game"] = start(k)
            got = state()
        elif now["game"] is None:
            got = {"ok": False, "message": "先开一关。"}
        elif path == "/api/move":
            if STAGE < 3:
                return {"ok": False, "message": "走路要等第 3 关解锁。", "calls": []}
            now["game"] = check_game(call(s.move, now["game"], str(asked.get("dir", ""))), "move")
            got = state()
        elif path in ("/api/undo", "/api/restart"):
            if STAGE < 5:
                return {"ok": False, "message": "撤销、重来要等第 5 关解锁。", "calls": []}
            function = s.undo if path == "/api/undo" else s.restart
            now["game"] = check_game(call(function, now["game"]), function.__name__)
            got = state()
        elif path == "/api/lines":
            if STAGE < 2:
                return {"ok": False, "message": "board_lines 要等第 2 关解锁。", "calls": []}
            lines = call(s.board_lines, now["game"])
            got = {"ok": True, "lines": lines if type(lines) == list else [repr(lines)]}
        else:
            got = {"ok": False, "message": "没有这个接口：" + path}
    except Trouble as e:
        got = {"ok": False, "error": HINT, "detail": str(e)}
    except Exception as e:  # 交回的东西不对，前端用它时出了错（比如字典里少了东西）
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
        return json.loads(urllib.request.urlopen(request, timeout=10).read().decode("utf-8"))

    def fail(name, got):
        print("自检没通过（" + name + "）：" + got.get("error", got.get("message", "")) + " " + got.get("detail", ""))
        sys.exit(1)

    def need(name, ok, detail):
        if not ok:
            fail(name, {"error": HINT, "detail": detail})

    page = urllib.request.urlopen(url + "/", timeout=10).read().decode("utf-8")
    names = ("wall", "floor", "target", "box", "box_on", "player")
    pictures = [urllib.request.urlopen(url + "/assets/" + n + ".png", timeout=10).read() for n in names]
    if "仓库小帮手" not in page or any(not p.startswith(b"\x89PNG") for p in pictures):
        print("自检没通过：网页或图片打不开")
        sys.exit(1)
    done = ["网页", "6 张图片"]
    got = ask("/api/levels")
    if not got.get("ok"):
        fail("关卡", got)
    need("关卡", got["total"] == 6, "一共应该是 6 关，网页收到的是 " + str(got["total"]))
    if STAGE >= 7:
        need("关卡名字", got["heads"][0].startswith("小试身手"), "第 1 关的名字应该是“小试身手”，网页收到的是 " + got["heads"][0])
    got = ask("/api/start", {"level": 1})
    if not got.get("ok"):
        fail("开局", got)
    need("开局", got["cells"] == BUILT_IN[0][1], "第 1 关画出来应该是 " + str(BUILT_IN[0][1]) + "，网页收到的是 " + str(got["cells"]))
    done += ["开局"]
    if STAGE >= 2:
        lines = ask("/api/lines")
        if not lines.get("ok"):
            fail("board_lines", lines)
        need("board_lines", lines["lines"] == BUILT_IN[0][1], "board_lines 交回 " + str(lines["lines"]))
        done.append("画出来")
    if STAGE >= 3:
        for d in "RRRR":
            got = ask("/api/move", {"dir": d})
            if not got.get("ok"):
                fail("走路", got)
        need("推箱子", got["moves"] == "RRRR" and got["won"], "第 1 关往右走 4 步就过关，网页收到 moves=" + got["moves"] + "，过关=" + str(got["won"]))
        done += ["走路", "推箱子", "过关"]
    if STAGE >= 5:
        ask("/api/start", {"level": 1})
        ask("/api/move", {"dir": "R"})
        ask("/api/move", {"dir": "R"})
        got = ask("/api/undo")
        if not got.get("ok"):
            fail("撤销", got)
        need("撤销", got["steps"] == 1 and got["moves"] == "R", "走两步撤销一步，应该剩 1 步，网页收到 " + str(got["steps"]) + " 步")
        got = ask("/api/restart")
        need("重来", got.get("ok") and got["steps"] == 0, "重来以后应该是 0 步")
        done += ["撤销", "重来"]
    if STAGE >= 6:
        done.append("从 levels.txt 读关卡")
    if STAGE >= 7:
        ask("/api/start", {"level": 1})
        for d in "RRRR":
            got = ask("/api/move", {"dir": d})
        need("最好成绩", got.get("ok") and "最好 4 步" in got["title"], "过关以后名字后面应该写“最好 4 步”，网页收到的是 " + str(got.get("title")))
        done.append("最好成绩")
    if STAGE >= 8:
        need("存档", os.path.isfile(BEST_FILE), "过关以后应该存进 best.txt")
        done.append("存进 best.txt")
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
    print("仓库小帮手网页版（第 " + str(STAGE) + " 关）：" + url + "/")
    print("浏览器没有自己打开的话，把上面的网址复制到浏览器里。按 Ctrl+C 结束。")
    webbrowser.open(url + "/")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("再见！")


main()
