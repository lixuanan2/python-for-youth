"""The files of each stage: what students get (starter, tests, front end, guide) and the teacher's answers.

Shared by Python and C++ (language "python" or "cpp"); a project gives its data in <project>/stages.py and its
front end and helpers in <project>/templates/. Nothing here writes to disk: build.py and verify.py do.
"""
import json
import re
from pathlib import Path

BASICS_COURSE = Path(__file__).resolve().parents[2] / "basics" / "course.json"


def lesson_name(folder):
    """第 15 课 参数与返回值: the number in front of the basics folder name and the title from basics/course.json."""
    titles = {item["id"]: item["title"] for item in json.loads(BASICS_COURSE.read_text(encoding="utf-8")) if "id" in item}
    return "第 %d 课 %s" % (int(re.match(r"\d+", folder).group()), titles[folder])


PROVIDED_MARK = "===== 老师写好的：前几关的参考答案，不用改 ====="
GIVEN_MARK = "===== 老师写好的，不用改 ====="  # constants or a struct the project gives every stage (PROJECT["given_py"])
ANSWER_MARK = "===== 参考答案 ====="


def your_mark(n):
    return "===== 第 %d 关：你来写 =====" % n


def short(language):
    return "py" if language == "python" else "cpp"


# A project whose students write one class, method by method (a project for after lessons 32 and 33), says so in
# PROJECT["class"]: {"name": "Board", "py_open": ["class Board:"], "cpp_open": ["class Board {", "private:", …,
# "public:"], "cpp_close": ["};"]}. Its methods are written like functions in "functions", with signatures indented
# inside the class (py_sig "    def can_put(self, i):", cpp_sig "    bool canPut(int i) {" and "cpp_name": "canPut").
# Its tests make an object and call methods on it: (cells, [(method, [args]), …], what the last call gives, what),
# with "str" for str(object) (C++: toString()); to check two things, write two tests.
def klass(proj):
    return proj.PROJECT.get("class")


def unit(proj):
    """What a stage asks for: 函数, or 方法 in a class project."""
    return "方法" if klass(proj) else "函数"


def indent(line):
    return line[:len(line) - len(line.lstrip())]


def names(language, proj, n):
    """File names in a stage folder: the student's file, the tests and the front end."""
    if language == "python":
        return proj.PROJECT["module"] + ".py", "test_stage%d.py" % n, "play.py"
    return proj.PROJECT["module"] + ".h", "test_stage%d.cpp" % n, "play.cpp"


def doc_lines(fn, lang):
    out = []
    for line in fn["doc"]:
        if line.startswith("PY: "):
            if lang != "py":
                continue
            line = line[4:]
        if line.startswith("CPP: "):
            if lang != "cpp":
                continue
            line = line[5:]
        if lang == "cpp":
            line = line.replace("True", "true").replace("False", "false")
        out.append(line)
    return out


def comment(lines, lang, indent=""):
    mark = "#" if lang == "py" else "//"
    return [(indent + mark + " " + l).rstrip() for l in lines]


def block(fn, lang, answer):
    """One function: its header, the explanation as comments, and the answer or the placeholder.
    A stage that writes a class among functions puts the class's first lines in its first method's py_before /
    cpp_before (class Level:, or class Level { private: … public:) and C++'s closing }; in the last method's cpp_after."""
    sig = fn[lang + "_sig"]
    inner = indent(sig) + "    "  # a method inside a class is indented one step more
    lines = fn.get(lang + "_before", []) + [sig] + comment(doc_lines(fn, lang), lang, inner) + (fn[lang + "_body"] if answer else fn[lang + "_stub"])
    if lang == "cpp":
        lines.append(indent(sig) + "}")
    lines += fn.get(lang + "_after", [])
    return "\n".join(lines) + "\n"


def blocks(stages, lang, answer, in_class=False):
    # Functions are two blank lines apart; methods inside a class, one.
    fns = [fn for st in stages for fn in st["functions"]]
    out = ""
    for k, fn in enumerate(fns):
        if k:
            method = in_class or (indent(fn[lang + "_sig"]) and not fn.get(lang + "_before"))
            out += "\n" if method else "\n\n"
        out += block(fn, lang, answer)
    return out


def shown(fn, language="python"):
    """How the guide, the slides and the map name a function (a method can say whose it is: show "Level.get_best")."""
    if language == "python":
        return fn.get("show", fn["name"])
    return fn.get("cpp_show", fn.get("cpp_name", fn["name"]))


def top_names(proj, n):
    """What stage n's tests import: every function and class written in stages 1 to n (not the methods)."""
    out = []
    for st in proj.STAGES:
        for fn in st["functions"] if st["id"] <= n else []:
            head = (fn.get("py_before") or [""])[0]
            if head.startswith("class "):
                out.append(head[6:].split(":")[0].split("(")[0].strip())
            elif not indent(fn["py_sig"]):
                out.append(fn["name"])
    return out


def cpp_head(proj):
    return [""] + ["#include <%s>" % h for h in proj.PROJECT.get("cpp_includes", ["string"])] + ["using namespace std;"]


def given(proj, lang):
    """The block every stage's file starts with when the project gives constants or a struct (PROJECT["given_py"])."""
    lines = proj.PROJECT.get("given_" + lang)
    if not lines:
        return ""
    mark = "#" if lang == "py" else "//"
    return "\n\n%s %s\n" % (mark, GIVEN_MARK) + "\n".join(lines) + "\n"


def fn_names(st, language="python"):
    """The names a stage asks for, as students write them in this language (a C++ method may be camelCase)."""
    return [fn["name"] if language == "python" else fn.get("cpp_name", fn["name"]) for fn in st["functions"]]


def student_file(proj, st, language):
    lang = short(language)
    n = st["id"]
    me, test, play = names(language, proj, n)
    earlier = [s for s in proj.STAGES if s["id"] < n]
    what = unit(proj)
    head = [
        "%s —— 第 %d 关：%s" % (proj.PROJECT["title"], n, st["title"]),
        "你只改最下面“第 %d 关：你来写”里的%s。" % (n, what),
        "%s%s名和参数不能改：老师的测试按这些名字检查。" % ("类名、" if klass(proj) else "", what),
        "写完%s运行 %s 检查；全部通过再运行 %s 玩。" % ("保存，" if lang == "cpp" else "", test, play),
    ]
    if lang == "cpp":
        head.append("这个文件没有 main，不要单独编译它；要编译运行的是 %s。" % test)
    head += [""] + proj.BOARD_PICTURE
    lines = comment(head, lang)
    if lang == "cpp":
        lines += cpp_head(proj)
    out = "\n".join(lines) + "\n" + given(proj, lang)
    mark = "#" if lang == "py" else "//"
    cls = klass(proj)
    if cls:  # the marks and the methods go inside the class
        out += "\n\n" + "\n".join(cls[lang + "_open"]) + "\n"
        mark = "    " + mark
    if earlier:
        out += "\n%s %s\n\n" % (mark, PROVIDED_MARK) if cls else "\n\n%s %s\n\n" % (mark, PROVIDED_MARK)
        out += blocks(earlier, lang, True, bool(cls))
    out += "\n\n%s %s\n" % (mark, your_mark(n)) if not cls else "\n%s %s\n" % (mark, your_mark(n))
    out += "%s 把下面%s里的 return 换成你的代码。现在的 return 只是占位，测试会不通过。\n\n" % (mark, unit(proj))
    out += blocks([st], lang, False, bool(cls))
    if cls and lang == "cpp":
        out += "\n".join(cls["cpp_close"]) + "\n"
    return out


def answer_file(proj, st, language):
    lang = short(language)
    n = st["id"]
    upto = [s for s in proj.STAGES if s["id"] <= n]
    lines = comment(["%s —— 第 1 到 %d 关的参考答案（老师用，不要发给学生）" % (proj.PROJECT["title"], n)], lang)
    if lang == "cpp":
        lines += cpp_head(proj)
    mark = "#" if lang == "py" else "//"
    cls = klass(proj)
    if not cls:
        return "\n".join(lines) + "\n" + given(proj, lang) + "\n\n%s %s\n\n" % (mark, ANSWER_MARK) + blocks(upto, lang, True)
    close = "\n".join(cls["cpp_close"]) + "\n" if lang == "cpp" else ""
    return ("\n".join(lines) + "\n\n\n" + "\n".join(cls[lang + "_open"]) + "\n    %s %s\n\n" % (mark, ANSWER_MARK)
            + blocks(upto, lang, True, True) + close)


def lit(v, lang):
    if isinstance(v, tuple) and v[0] == "c":
        return "'%s'" % v[1]
    if isinstance(v, bool):
        if lang == "py":
            return "True" if v else "False"
        return "true" if v else "false"
    if isinstance(v, int):
        return str(v)
    return '"%s"' % v.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")


def call(name, args, lang):
    return "%s(%s)" % (name, ", ".join(lit(a, lang) for a in args))


def method_call(obj, name, args, lang, cpp_names):
    """b.can_put(4), str(b) / b.toString(): one call of a class project's test."""
    if name == "str":
        return "str(%s)" % obj if lang == "py" else "%s.toString()" % obj
    return "%s.%s(%s)" % (obj, name if lang == "py" else cpp_names[name], ", ".join(lit(a, lang) for a in args))


def cpp_method_names(proj):
    return {fn["name"]: fn.get("cpp_name", fn["name"]) for st in proj.STAGES for fn in st["functions"]}


def py_test(proj, st):
    if any(isinstance(t, dict) for t in st["tests"]):
        return py_steps_test(proj, st)
    n = st["id"]
    cls = klass(proj)
    lines = [
        "# 第 %d 关测试：%s" % (n, st["title"]),
        "# 老师提供，学生不用改。怎么运行见 guide.md。",
        "# 最后一行是 OK：全部通过。最后一行是 FAILED：往上找 FAIL 的那几条，看中文说明和 AssertionError 后面的“你的 != 应该的”。",
        "",
        "import unittest",
    ] + PY_CONSOLE + [
        "",
        "from %s import %s" % (proj.PROJECT["module"], cls["name"] if cls else ", ".join(fn_names(st))),
        "",
        "",
        "class TestStage%d(unittest.TestCase):" % n,
    ]
    for k, (first, rest, want, what) in enumerate(st["tests"], 1):
        lines += ["", "    def test_%02d(self):" % k, '        """%s"""' % what]
        if cls:  # make the object, call the methods in order, check what the last one gives
            lines.append("        b = %s(%s)" % (cls["name"], lit(first, "py")))
            lines += ["        " + method_call("b", m, a, "py", {}) for m, a in rest[:-1]]
            got = method_call("b", rest[-1][0], rest[-1][1], "py", {})
        else:
            got = call(first, rest, "py")
        lines.append("        self.assertEqual(%s, %s, \"%s\")" % (got, lit(want, "py"), what))
    lines += ["", "", 'if __name__ == "__main__":', "    unittest.main(verbosity=2)"]
    return "\n".join(lines) + "\n"


def cpp_check_fn(want):
    if isinstance(want, tuple) and want[0] == "c":
        return "check_char"
    if isinstance(want, bool):
        return "check_bool"
    if isinstance(want, int):
        return "check_int"
    return "check_text"


def cpp_test(proj, st):
    if any(isinstance(t, dict) for t in st["tests"]):
        return cpp_steps_test(proj, st)
    n = st["id"]
    lines = [
        "// 第 %d 关测试：%s" % (n, st["title"]),
        "// 老师提供，学生不用改。编译运行这个文件，怎么运行见 guide.md。",
        "// 它会用同一个文件夹里你写的 %s.h。" % proj.PROJECT["module"],
        "",
        '#include "%s.h"' % proj.PROJECT["module"],
        '#include "check.h"',
        "",
        "int main() {",
    ]
    cls, names = klass(proj), cpp_method_names(proj)
    for first, rest, want, what in st["tests"]:
        if cls:  # each test in its own braces: a fresh object made from its cells
            lines.append('    {')
            lines.append('        %s b(%s);' % (cls["name"], lit(first, "cpp")))
            lines += ['        %s;' % method_call("b", m, a, "cpp", names) for m, a in rest[:-1]]
            lines.append('        %s(%s, %s, "%s");' % (cpp_check_fn(want), method_call("b", rest[-1][0], rest[-1][1], "cpp", names), lit(want, "cpp"), what))
            lines.append('    }')
        else:
            lines.append('    %s(%s, %s, "%s");' % (cpp_check_fn(want), call(first, rest, "cpp"), lit(want, "cpp"), what))
    lines += ["    return check_summary();", "}"]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- tests in steps
#
# A test can be a dict instead of a tuple: a few steps, then one thing to check. The same table makes the Python and
# the C++ tests (as in project-research/sokoban/tools/make_tests.py).
#   {"steps": [...], "check": expression, "kind": "int", "want": 7, "what": "关卡 A 有 7 行"}
# Steps:
#   ("let", "g", expr)          g = expr                       (C++: Type g = expr; the type from PROJECT["cpp_types"])
#   ("do", expr)                expr                           a call whose result is not kept
#   ("put", "g", r, c)          put the player at (r, c)       (PROJECT["pos_field"])
# Expressions:
#   ("fn", name, args…)         name(args)
#   ("new", Class, args…)       Class(args)
#   ("call", obj, method, args…)  obj.method(args)              (C++: the method's cpp_name)
#   ("field", "g", "rows")      g["rows"]                      (C++: g.rows)
#   ("grid", "g", "boxes", r, c)  g["boxes"][r][c]              (C++: g.boxes[r][c])
#   ("index", expr, i), ("len", expr), ("str", obj), ("lvl", "A")   [i], len(…), str(…) / toString(), LEVEL_A
#   ("text", "a")               "a": a string even when it is one letter (C++: a string, not a char)
#   a name in PROJECT["test_vars"] is a variable; any other string is a literal: one letter is a character
# A test may carry "note_cpp": a line the C++ test prints just before it. Put such a test last: when the student's code
# stops the whole program there (n % 0), the note is the last thing printed and says in Chinese what went wrong.
# Kinds: bool, int, char, text, map (a list of strings; C++ vector<string>), pos (where the player is).
# The levels the tests name are TEST_LEVELS in stages.py. In Python every test turns an error in the student's code
# into a failure that says which test it was, so a half-written stage still fails cleanly.

def step_vars(proj):
    return set(proj.PROJECT.get("test_vars", []))


def step_py(proj, e):
    if isinstance(e, bool):
        return "True" if e else "False"
    if isinstance(e, int):
        return str(e)
    if isinstance(e, str):
        if e in step_vars(proj):
            return e
        return repr(e) if len(e) == 1 else json.dumps(e, ensure_ascii=False)
    tag, args = e[0], e[1:]
    if tag == "lvl":
        return "LEVEL_" + args[0]
    if tag == "text":
        return json.dumps(args[0], ensure_ascii=False)
    if tag in ("new", "fn"):
        return "%s(%s)" % (args[0], ", ".join(step_py(proj, a) for a in args[1:]))
    if tag == "call":
        return "%s.%s(%s)" % (step_py(proj, args[0]), args[1], ", ".join(step_py(proj, a) for a in args[2:]))
    if tag == "field":
        return '%s["%s"]' % (args[0], args[1])
    if tag == "grid":
        return '%s["%s"][%d][%d]' % args
    if tag == "index":
        return "%s[%d]" % (step_py(proj, args[0]), args[1])
    if tag == "len":
        return "len(%s)" % step_py(proj, args[0])
    if tag == "str":
        return "str(%s)" % step_py(proj, args[0])
    raise ValueError(e)


def step_cpp(proj, e):
    names = cpp_method_names(proj)
    if isinstance(e, bool):
        return "true" if e else "false"
    if isinstance(e, int):
        return str(e)
    if isinstance(e, str):
        if e in step_vars(proj):
            return e
        return "'%s'" % e if len(e) == 1 else json.dumps(e, ensure_ascii=False)
    tag, args = e[0], e[1:]
    if tag == "lvl":
        return "LEVEL_" + args[0]
    if tag == "text":
        return json.dumps(args[0], ensure_ascii=False)
    if tag == "new":
        return "%s(%s)" % (args[0], ", ".join(step_cpp(proj, a) for a in args[1:]))
    if tag == "fn":
        return "%s(%s)" % (names.get(args[0], args[0]), ", ".join(step_cpp(proj, a) for a in args[1:]))
    if tag == "call":
        return "%s.%s(%s)" % (step_cpp(proj, args[0]), names.get(args[1], args[1]), ", ".join(step_cpp(proj, a) for a in args[2:]))
    if tag == "field":
        return "%s.%s" % (args[0], args[1])
    if tag == "grid":
        return "%s.%s[%d][%d]" % args
    if tag == "index":
        return "%s[%d]" % (step_cpp(proj, args[0]), args[1])
    if tag == "len":
        return "(int)%s.size()" % step_cpp(proj, args[0])
    if tag == "str":
        return "%s.toString()" % step_cpp(proj, args[0])
    raise ValueError(e)


def step_cpp_type(proj, e):
    if e[0] == "new":
        return e[1]
    name = e[1] if e[0] == "fn" else e[2] if e[0] == "call" else None
    return proj.PROJECT.get("cpp_types", {})[name]


def cpp_words(proj, text):
    """A test's words as C++ students read them: true, false and the C++ names of methods."""
    for a, b in list(cpp_method_names(proj).items()) + [("True", "true"), ("False", "false")]:
        text = text.replace(a, b)
    return text


def levels_named(proj, st):
    text = repr(st["tests"])
    return [k for k in sorted(getattr(proj, "TEST_LEVELS", {})) if "('lvl', '%s')" % k in text]


def pos_field(proj, lang):
    return proj.PROJECT.get("pos_field", {"py": "player", "cpp": ["pr", "pc"]})[lang]


def py_steps_test(proj, st):
    n = st["id"]
    lines = [
        "# 第 %d 关测试：%s" % (n, st["title"]),
        "# 老师提供，学生不用改。怎么运行见 guide.md。",
        "# 最后一行是 OK：全部通过。最后一行是 FAILED：往上找 FAIL 的那几条，看中文说明和 AssertionError 后面的“你的 != 应该的”。",
        "",
        "import unittest",
    ] + PY_CONSOLE
    if proj.PROJECT.get("tests_chdir"):
        lines += ["import os", "", "os.chdir(os.path.dirname(os.path.abspath(__file__)))  # 在这个文件所在的文件夹里找文件；学生不用管"]
    lines += ["", "from %s import %s" % (proj.PROJECT["module"], ", ".join(top_names(proj, n)))]
    for k in levels_named(proj, st):
        lines += ["", "LEVEL_%s = [" % k] + ["    %s," % json.dumps(row) for row in proj.TEST_LEVELS[k]] + ["]"]
    lines += ["", "", "class TestStage%d(unittest.TestCase):" % n]
    field = pos_field(proj, "py")
    for k, t in enumerate(st["tests"], 1):
        what = json.dumps(t["what"], ensure_ascii=False)
        body = []
        for s in t["steps"]:
            if s[0] == "let":
                body.append("%s = %s" % (s[1], step_py(proj, s[2])))
            elif s[0] == "do":
                body.append(step_py(proj, s[1]))
            elif s[0] == "put":
                body.append('%s["%s"] = [%d, %d]' % (s[1], field, s[2], s[3]))
        got = step_py(proj, t["check"])
        if t["kind"] == "pos":
            got = '%s["%s"]' % (got, field)
            want = "[%d, %d]" % t["want"]
        elif t["kind"] in ("map", "text"):
            want = json.dumps(t["want"], ensure_ascii=False)
        else:
            want = step_py(proj, t["want"])
        lines += ["", "    def test_%02d(self):" % k, '        """%s"""' % t["what"].replace('"', '\\"'), "        try:"]
        lines += ["            " + b for b in body] + ["            got = " + got]
        lines += ["        except Exception as e:  # 你的程序在这里出错了：也算这一条没通过，并说出错在哪",
                  "            self.fail(%s + \"（运行出错：\" + type(e).__name__ + \": \" + str(e) + \"）\")" % what,
                  "        self.assertEqual(got, %s, %s)" % (want, what)]
    lines += ["", "", 'if __name__ == "__main__":', "    unittest.main(verbosity=2)"]
    return "\n".join(lines) + "\n"


LINES_TEXT = [
    "// 把几行连成一段字，方便比较：每行后面一个 '|'",
    "string lines_text(vector<string> v) {",
    "    string s = \"\";",
    "    int n = v.size();",
    "    for (int i = 0; i < n; i++) {",
    "        s = s + v[i] + \"|\";",
    "    }",
    "    return s;",
    "}",
]


def cpp_steps_test(proj, st):
    n = st["id"]
    module = proj.PROJECT["module"]
    lines = ["// 第 %d 关测试：%s" % (n, st["title"]), "// 老师提供，学生不用改。编译运行这个文件，怎么运行见 guide.md。",
             "// 它会用同一个文件夹里你写的 %s.h。" % module, "", '#include "%s.h"' % module, '#include "check.h"']
    file = proj.PROJECT.get("test_file")
    uses_file = file and file in repr(st["tests"])
    if uses_file:
        lines.append("#include <iostream>")
    for k in levels_named(proj, st):
        lines += ["", "vector<string> LEVEL_%s = {" % k] + ["    %s," % json.dumps(row) for row in proj.TEST_LEVELS[k]] + ["};"]
    if any(t["kind"] == "map" for t in st["tests"]):
        lines += [""] + LINES_TEXT
    lines += ["", "int main() {"]
    if uses_file:
        lines += ['    ifstream file("%s");' % file, "    if (!file) {",
                  '        cout << "找不到 %s：要在这个文件夹里运行测试。" << endl;' % file, "    }"]
    row, col = pos_field(proj, "cpp")
    for t in st["tests"]:
        what = cpp_words(proj, t["what"]).replace("\\", "\\\\").replace('"', '\\"')  # inside a C++ string literal
        body, declared, guards = [], set(), []
        # A vector the test reads by index (pack[2]) is checked for size first: C++ does not stop at a missing item,
        # so a short (or still empty) vector fails this test cleanly instead of crashing the whole test program.
        far = {}
        for v, i in re.findall(r"\('index', '(\w+)', (\d+)\)", repr(t)):
            far[v] = max(far.get(v, 0), int(i))
        for s in t["steps"]:
            if s[0] == "let":
                head = "" if s[1] in declared else step_cpp_type(proj, s[2]) + " "
                declared.add(s[1])
                body.append("%s%s = %s;" % (head, s[1], step_cpp(proj, s[2])))
                if s[1] in far and s[1] not in guards:
                    guards.append(s[1])
                    body.append("if ((int)%s.size() > %d) {" % (s[1], far[s[1]]))
            elif s[0] == "do":
                body.append(step_cpp(proj, s[1]) + ";")
            elif s[0] == "put":
                body += ["%s.%s = %d;" % (s[1], row, s[2]), "%s.%s = %d;" % (s[1], col, s[3])]
        got = step_cpp(proj, t["check"])
        if t["kind"] == "pos":
            body.append('check_int(%s.%s, %d, "%s（行）");' % (got, row, t["want"][0], what))
            body.append('check_int(%s.%s, %d, "%s（列）");' % (got, col, t["want"][1], what))
        elif t["kind"] == "map":
            body.append('check_text(lines_text(%s), %s, "%s");' % (got, json.dumps("".join(r + "|" for r in t["want"]), ensure_ascii=False), what))
        elif t["kind"] == "text":
            body.append('check_text(%s, %s, "%s");' % (got, json.dumps(t["want"], ensure_ascii=False), what))
        else:
            check = {"bool": "check_bool", "int": "check_int", "char": "check_char"}[t["kind"]]
            body.append('%s(%s, %s, "%s");' % (check, got, step_cpp(proj, t["want"]), what))
        for v in reversed(guards):
            body.append("} else {")
            body.append('check_int((int)%s.size(), %d, "%s（%s 里的个数不够）");' % (v, far[v] + 1, what, v))
            body.append("}")
        depth = 0
        for k, b in enumerate(body):  # indent what the size checks wrap
            depth -= b.startswith("}")
            body[k] = "    " * depth + b
            depth += b.endswith("{")
        if t.get("note_cpp"):
            lines.append("    cout << %s << endl;" % json.dumps(t["note_cpp"], ensure_ascii=False))
        lines += ["    {"] + ["        " + b for b in body] + ["    }"]
    lines += ["    return check_summary();", "}"]
    return "\n".join(lines) + "\n"


def needs(st, language):
    """The basics lessons a stage builds on: [(folder name, what it covers)]."""
    out = []
    for item in st["needs_py" if language == "python" else "needs_cpp"]:
        folder, _, about = item.partition(" ")
        out.append((folder, about))
    return out


def split_example(e):
    note = ""
    if e.endswith("）") and "（" in e:
        k = e.rfind("（")
        note = "：" + e[k + 1:-1]
        e = e[:k]
    return e.strip(), note


def spec(fn, language):
    """A function as the guide and the slides tell it: signature, plain lines and examples."""
    lang = short(language)
    sig = (fn["py_sig"] if lang == "py" else fn["cpp_sig"].rstrip(" {")).strip()
    plain, examples = [], []
    for line in doc_lines(fn, lang):
        s = line.strip()
        if s.startswith("例子："):
            examples.append(split_example(s[3:]))
        elif examples and line.startswith("      "):
            examples.append(split_example(s))
        else:
            plain.append(s)
    return sig, plain, examples


# Teacher files print Chinese. Through a pipe on a Windows whose code page cannot hold it (an English Windows, or an
# editor that reads the output without setting PYTHONIOENCODING), print fails with UnicodeEncodeError. These lines
# switch only such a stream to UTF-8; consoles and Chinese Windows keep what they have.
PY_CONSOLE = [
    "import sys",
    "",
    "for stream in (sys.stdout, sys.stderr):  # 有的电脑的控制台显示不了中文，换成 UTF-8；学生不用管",
    "    try:",
    "        \"中文\".encode(stream.encoding or \"ascii\")",
    "    except (LookupError, UnicodeEncodeError):",
    "        stream.reconfigure(encoding=\"utf-8\")",
]


def stage_challenge(proj, n, py):
    ch = proj.CHALLENGES[n]
    if ch.startswith("PY: "):
        ch = ch.split("|")[0][4:] if py else ch.split("|")[1][5:]
    return ch


def dev_doc(proj, language):
    """The project's development document, the main thing students read: what we build, the stages in order, and
    for each stage its goal, the functions with their exact names and contracts, examples, the basics lessons it
    needs and how to run its tests. One file; every stage folder ships the same copy as guide.md."""
    py = language == "python"
    lang = "python" if py else "cpp"
    me, test1, play = names(language, proj, 1)
    last = len(proj.STAGES)
    L = ["# %s：开发文档（%s）" % (proj.PROJECT["title"], "Python" if py else "C++"), ""]
    L += ["## 我们要做什么", "", proj.PROJECT["lead"], ""]
    start = proj.PROJECT["start"][language]
    L += ["**开始之前**：先学完基础课件的%s（`%s`），才能做第 1 关。每关还要先学完哪几课，见下面的表。" % (lesson_name(start), start), ""]
    L += ["```"] + proj.BOARD_PICTURE + ["```", ""]
    L += [line for line in proj.PROJECT.get("class_note_py" if py else "class_note_cpp", [])]  # a class project says what the class is
    L += ["## 一关一关来", "", "| 关 | 做什么 | 要写的%s | 要先学完 |" % unit(proj), "| --- | --- | --- | --- |"]
    for st in proj.STAGES:
        L.append("| %d | %s | %s | %s |" % (st["id"], st["title"], "、".join("`%s`" % shown(fn, language) for fn in st["functions"]),
                                           "、".join(f for f, _ in needs(st, language))))
    L += ["", "%s名和参数必须照这份文档写，一个字母也不能改：老师的测试按这些名字检查。" % ("类名、方法" if klass(proj) else "函数"), ""]
    L += ["## 每关的文件夹", "", "每关一个文件夹（`stage1` 到 `stage%d`），老师用 U 盘发。打开哪一关，就用编辑器打开那一个文件夹。" % last, ""]
    L += ["| 文件 | 谁写 | 做什么 |", "| --- | --- | --- |",
          "| `%s` | **你** | 只改最下面“第 N 关：你来写”的部分；上面是前几关的参考答案，可以看、不用改 |" % me,
          "| `test_stageN.%s` | 老师 | 检查你写对没有 |" % ("py" if py else "cpp")]
    if not py:
        L.append("| `check.h` | 老师 | 测试用的小工具 |")
    L += ["| `%s` | 老师 | 测试全过以后用来玩 |" % play]
    L += ["| %s | 老师 | %s |" % row for row in getattr(proj, "FILES_PY" if py else "FILES_CPP", [])]
    L += ["| `guide.md` | 老师 | 就是这份开发文档 |", ""]
    L += ["## 怎么运行测试", ""]
    if py:
        L += [
            "任选一种（下面的 N 换成第几关）：",
            "",
            "- **PyCharm**：File → Open，选 `stageN` 文件夹。左边右键 `test_stageN.py` → Run。",
            "- **VS Code**：File → Open Folder，选这个文件夹。打开 `test_stageN.py`，点右上角的 ▶（Run Python File）。要先装好 Python 扩展。",
            "- **IDLE**：打开 `test_stageN.py`，按 F5。",
            "- **命令行**：在这个文件夹的地址栏里输入 `cmd` 回车，再输入 `python test_stageN.py`（不行就试 `py test_stageN.py`）。",
            "",
            "怎么看结果：每条测试两行，第二行后面是 `ok` 或 `FAIL`。最后一行是 `OK` 就是全部通过；是 `FAILED (failures=3)` 就是有 3 条没通过，往上找 `FAIL`，看中文说明和 `AssertionError` 后面“你的 != 应该的”。",
            "",
            "如果出现 `ImportError` 或 `NameError`：多半是函数名写错了，或者 `%s` 不在同一个文件夹里。" % me,
            "",
            "不要在文件夹窗口里双击 `.py` 文件：窗口会一闪就关，看不到结果。用编辑器打开再运行。",
        ]
    else:
        L += [
            "任选一种（下面的 N 换成第几关）：",
            "",
            "- **Dev-C++**：文件 → 打开，选 `test_stageN.cpp`，按 F11（编译运行）。要打开的是测试文件，**不是** `%s`（它没有 main，单独编译会出错）。改完 `%s` 先保存，再回到测试文件按 F11。" % (me, me),
            "- **VS Code**：File → Open Folder，选这个文件夹。打开 `test_stageN.cpp`，点右上角的 ▶（Run C/C++ File）。要先装好 C/C++ 扩展和 MinGW 编译器。",
            "- **命令行**：在这个文件夹里输入 `g++ test_stageN.cpp -o test_stageN`，再输入 `test_stageN`。",
            "",
            "怎么看结果：每条一行，`[对]` 或 `[错]`；错的会写“应该是”和“你的是”。最后一行“通过 几 / 几”。",
            "",
            "如果编译出错，说找不到某个函数：多半是函数名写错了，或者 `%s` 不在同一个文件夹里。如果中文显示成乱码，告诉老师（教室电脑的设置问题，不是你写错了）。" % me,
        ]
    L.append("")
    for st in proj.STAGES:
        n = st["id"]
        L += ["## 第 %d 关：%s" % (n, st["title"]), "", st["goal"], ""]
        L += ["- **要先学完**：" + "、".join("%s（%s）" % (f, a) if a else f for f, a in needs(st, language)),
              "- **大约要多久**：" + (st.get("minutes_cpp", st["minutes"]) if not py else st["minutes"]),
              "- **文件夹**：`stage%d`，测试是 `%s`" % (n, names(language, proj, n)[1])]
        if not py:
            L += ["- **先看补页** `%s`" % extra for extra in st.get("extra_cpp", []) if extra.endswith(".md")]
        L.append("")
        if not py and st.get("note_cpp"):
            L += st["note_cpp"] + [""]
        L += [line for text in st.get("before_py" if py else "before_cpp", []) for line in (text, "")]
        for fn in st["functions"]:
            sig, plain, examples = spec(fn, language)
            title = shown(fn, language)
            L += ["### `%s`" % title, "", "```%s" % lang, sig, "```", ""]
            L += ["- " + line for line in plain]
            if examples:
                L += ["", "例子：", ""] + ["- `%s`%s" % e for e in examples]
            L.append("")
        L += ["**测试全过以后**：运行 `%s`。%s" % (play, proj.PLAY_NOTES[n]), ""]
        L += [line for text in st.get("after_py" if py else "after_cpp", []) for line in (text, "")]
        if "play_web.py" in st.get("extra_py" if py else "extra_cpp", []) and n in getattr(proj, "WEB_NOTES", {}):
            run = "运行 `play_web.py`" if py else "先编译 `api.cpp`，再用 Python 运行 `play_web.py`"
            L += ["**网页版**：%s，浏览器会打开一个网页。%s" % (run, proj.WEB_NOTES[n]), ""]
        L += ["**做完了？想一想**：" + stage_challenge(proj, n, py), ""]
    return "\n".join(L)


def stage_files(proj, folder, st, language):
    """{file name: text} for the folder students get for one stage. No answers in it."""
    n = st["id"]
    me, test, play = names(language, proj, n)
    templates = Path(folder) / "templates"
    files = {me: student_file(proj, st, language),
             test: py_test(proj, st) if language == "python" else cpp_test(proj, st),
             play: (templates / play).read_text(encoding="utf-8").replace("@STAGE@", str(n)),
             "guide.md": dev_doc(proj, language)}
    if language == "cpp":
        files["check.h"] = (templates / "check.h").read_text(encoding="utf-8")
    # Extra files for one stage, from templates/: a page to read first, another front end, its pictures (bytes).
    for extra in st.get("extra_py" if language == "python" else "extra_cpp", []):
        source = templates / extra
        files[extra] = source.read_bytes() if source.suffix in BINARY else source.read_text(encoding="utf-8").replace("@STAGE@", str(n))
    return files


BINARY = (".png", ".gif", ".wav")


def as_bytes(data):
    """A stage file as it goes on disk or into a zip: text in UTF-8, pictures as they are."""
    return data if isinstance(data, bytes) else data.encode("utf-8")
