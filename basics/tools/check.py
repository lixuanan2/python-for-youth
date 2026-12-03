#!/usr/bin/env python3
"""Check code, answers, claims and offline rules for every lesson. Standard library only."""
import ast
import hashlib
import html
from html.parser import HTMLParser
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('builder', ROOT / 'tools/build.py')
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tierrules  # noqa: E402
import traces  # noqa: E402  (next to this file, like algo.py)

TRACES = []  # (lesson, trace pages checked, [(page, why not)])
TEXT_FILES = {'.html', '.py', '.cpp', '.h', '.txt', '.md', '.json', '.js', '.css', '.csv'}
HIDDEN_ROLES = ['学生小改写', '独立迁移']  # Students write these, so the answers stay out of dist/, except a challenge's own answer page.
# Starters students open to run or change a program must hold it; only 独立迁移 may start empty.
EMPTY_ROLES = ['独立迁移']
ROLES = ['语法小演示', '基础例题', '学生小改写', '独立迁移']  # tasks.json roles; lessons have no open mini-project any more
# Lines that do not count as a program: comments, blank, and a language's empty frame.
FRAME = {'python': re.compile(r'(#.*|pass|import [\w., ]+|from \w+ import [\w., *]+)?$'),
         'cpp': re.compile(r'(//.*|#include\s*<\w+>|using namespace std;|int main\(\)\s*\{|return 0;|[{}])?$')}
# Old filler that once stood in for a program; it speaks to the teacher, not the student.
PLACEHOLDERS = ['按本知识点任务独立编写']


LANGUAGE = builder.site()['language']
SUFFIX = {'python': '.py', 'cpp': '.cpp'}[LANGUAGE]
WORK = tempfile.TemporaryDirectory(prefix='lesson-check-')
BUILT = {}


def find_compiler():
    compiler = os.environ.get('CXX') or shutil.which('clang++') or shutil.which('g++')
    assert compiler, 'No C++ compiler found'
    return compiler


# The compiler the online IDE uses, whose wording the pages show: cpp.sh compiles with clang.
IDE_COMPILER = {'cpp': 'clang'}
# Which lines of an error box (div.tb) are the IDE's own words and must equal a claim on that page, and what the IDE
# puts in front of them. A language without an entry is not checked yet; Python's tracebacks could opt in here.
BOX_LINES = {'cpp': (re.compile(r'error:|warning:|note:|generated\.'), 'main.cpp:')}


def texts(value, compiler=None):
    """The lines a claim's "error" or "warning" promises: a string, a list of lines, or one of those per compiler
    ({"gcc": …, "clang": …}). compiler picks the entry; a compiler without one promises nothing."""
    if isinstance(value, dict):
        value = value.get(compiler)
    if value is None:
        return []
    return [value] if isinstance(value, str) else list(value)


def local_compiler():
    """The entry of a per-compiler claim that this machine's compiler should print."""
    version = subprocess.run([find_compiler(), '--version'], capture_output=True, text=True).stdout
    return 'clang' if 'clang' in version else 'gcc'


def compile_cpp(source, sources=None):
    """Compile C++11 once per program; a failed compile comes back as the result. sources ({"budget.h": text,
    "budget.cpp": text}) go into one folder with the program as main.cpp, and every .cpp there is compiled and linked
    together, so a missing budget.cpp is a link error as it is for a student."""
    key = (source, tuple(sorted((sources or {}).items())))
    if key in BUILT:
        return BUILT[key]
    compiler = find_compiler()
    digest = hashlib.sha256(repr(key).encode()).hexdigest()[:16]
    exe = Path(WORK.name) / (digest + ('.exe' if os.name == 'nt' else ''))
    # Newer clang refuses a chained comparison such as 60 <= x < 90; g++ and cpp.sh only warn, as lesson 5 shows.
    flags = ['-std=c++11', '-Wall', '-Wextra', '-pedantic', '-Wno-error=parentheses']
    if not sources:
        BUILT[key] = exe, subprocess.run([compiler, *flags, '-x', 'c++', '-', '-o', str(exe)], input=source.encode(), capture_output=True, timeout=60)
        return BUILT[key]
    assert 'main.cpp' not in sources, 'sources: the program itself is main.cpp; name the other files'
    build = Path(WORK.name) / ('src-' + digest)
    build.mkdir(exist_ok=True)
    for name, text in {'main.cpp': source, **sources}.items():
        (build / name).write_text(text, encoding='utf-8', newline='\n')
    units = ['main.cpp'] + sorted(name for name in sources if name.endswith('.cpp'))
    BUILT[key] = exe, subprocess.run([compiler, *flags, *units, '-o', str(exe)], capture_output=True, timeout=60, cwd=build)
    return BUILT[key]


def run(source, stdin, folder=None, sources=None):
    """Run a program in a folder of its own, gone afterwards, so a file it writes stays out of the lessons and the next
    program starts with none. Give a folder to run several programs in the same one. sources are the program's other
    files ({"budget.py": text}): Python finds them next to it, C++ compiles them with it (see compile_cpp)."""
    if folder is None:
        with tempfile.TemporaryDirectory(prefix='lesson-run-') as own:
            return run(source, stdin, own, sources)
    if LANGUAGE == 'python':
        for name, text in (sources or {}).items():
            (Path(folder) / name).write_text(text, encoding='utf-8', newline='\n')
        # -E -s and not -I: the folder is the program's own, and a lesson's program may import a module put next to it.
        command = [sys.executable, '-E', '-s', '-X', 'utf8', '-c', source]
    else:
        exe, built = compile_cpp(source, sources)
        if built.returncode:
            return built
        command = [str(exe)]
    return subprocess.run(command, input=stdin.encode(), capture_output=True, timeout=5, cwd=folder)


def lesson_texts(files, lesson, where):
    """{"words.txt": "tests/words.txt"} -> {"words.txt": its text}: files of the lesson, each going into the folder itself."""
    texts = {}
    for name, source in files.items():
        assert re.fullmatch(r'[^/\\\\:]+', name) and name not in ('.', '..'), f'{where}: a file goes into the folder itself, not {name}'
        path = lesson / source
        assert path.is_file() and path.resolve().is_relative_to(lesson.resolve()) and '..' not in Path(source).parts, \
            f'{where}: no such file in the lesson: {source}'
        texts[name] = path.read_text(encoding='utf-8')
    return texts


def put_files(folder, files, lesson, where):
    """"files": {"words.txt": "tests/words.txt"}: what is already in the folder when the program starts, copied from the lesson."""
    for name, text in lesson_texts(files, lesson, where).items():
        (Path(folder) / name).write_text(text, encoding='utf-8', newline='\n')


def compiles(source, sources=None):
    if LANGUAGE == 'python':
        try:
            compile(source, 'page', 'exec')
            return True
        except SyntaxError:
            return False
    return compile_cpp(source, sources)[1].returncode == 0


class Pages(HTMLParser):
    """The code each page hands the IDE, worked out the way deck.js does it."""

    def __init__(self, text):
        super().__init__()
        self.pages, self.lines, self.orig = [], None, False
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = (attrs.get('class') or '').split()
        if tag == 'section' and (attrs.get('id') or '').startswith('page-'):
            self.pages.append(dict(ide=attrs.get('data-ide'), full=None, lines=[], slots=0, button=False, code=None, site=False,
                                   steps=int(attrs.get('data-steps') or 1), changes=[]))
        if not self.pages:
            return
        page = self.pages[-1]
        if tag == 'pre' and 'code' in classes:
            self.lines = page['lines']
            if 'was' in classes:
                # The old version of a code change: shown first, never sent to the IDE.
                page['changes'].append(dict(old=[], old_file=attrs.get('data-file'), old_full=attrs.get('data-full'), new=None))
                self.lines = page['changes'][-1]['old']
            elif page['changes'] and page['changes'][-1]['new'] is None:
                change = page['changes'][-1]
                change.update(new=len(page['lines']), new_file=attrs.get('data-file'), new_full=attrs.get('data-full'),
                              at=attrs.get('data-change'))
            if page['full'] is None and 'was' not in classes:
                page['full'] = attrs.get('data-full')
        if self.lines is not None and tag == 'span' and 'ln' in classes:
            self.lines.append('')
        if tag == 'span' and 'orig' in classes:
            self.orig = True  # "原来是 continue" after a changed line: a note, not code
        if self.lines is not None and tag == 'input' and 'slot' in classes and self.lines:
            assert self.lines is page['lines'] and not page['changes'], 'A code change cannot hold yellow boxes'
            page['slots'] += 1
            self.lines[-1] += attrs.get('value') or ''
        if tag == 'a' and 'data-site' in attrs:
            page['site'] = True
        if tag == 'a' and 'ide' in classes and 'data-site' not in attrs and not page['button']:
            page['button'], page['code'] = True, attrs.get('data-code')

    def handle_data(self, data):
        if self.lines and not self.orig:
            self.lines[-1] += data

    def handle_endtag(self, tag):
        if tag == 'span' and self.orig:
            self.orig = False
        if tag == 'pre' and self.lines is not None:
            page = self.pages[-1]
            change = page['changes'][-1] if page['changes'] else None
            if change and isinstance(change['new'], int) and self.lines is page['lines']:
                change['new'] = page['lines'][change['new']:]
            self.lines = None

    def ide_code(self, page):
        if page['code'] is not None:
            return page['code']
        return page['ide'] or page['full'] or '\n'.join(page['lines'])


def check_changes(text, folder):
    """Both versions of a code change are programs the page shows, so each must be tested: a data-file or a claim on that page."""
    claims = json.loads((folder / 'tests/claims.json').read_text(encoding='utf-8'))
    count = 0
    for number, page in enumerate(Pages(text).pages, 1):
        for change in page['changes']:
            where = f'{folder.name} page {number}'
            assert isinstance(change['new'], list) and change['new'], f'{where}: pre.code.was must be followed by the new version, a pre.code'
            assert change['at'] and 2 <= int(change['at']) <= page['steps'], f'{where}: the new version needs data-change, a step of this page from 2 on'
            for lines, file, full in ((change['old'], change['old_file'], change['old_full']),
                                      (change['new'], change.get('new_file'), change.get('new_full'))):
                code = '\n'.join(lines).strip()
                assert code, f'{where}: an empty version in a code change'
                # A page that shows only some lines (C++ often does) gives the whole program in data-full.
                whole = {code, (full or '').strip()} - {''}
                if not file:  # with data-file, check_deck compares the page with that tested file
                    assert any(c['page'] == number and c['code'].strip() in whole and ('stdout' in c or 'error' in c or 'warning' in c) for c in claims), \
                        f'{where}: a version of the code change without data-file needs a claim with its output in tests/claims.json'
            count += 1
    return count


def check_algos(text):
    """An algorithm demo plays a real run of the page's program: it must end where the program really ends."""
    count = 0
    for number, section in enumerate(re.findall(r'<section id="page-\d+".*?</section>', text, re.S), 1):
        found = builder.algo.Demos(section)
        for demo in found.demos:
            where = f'page {number}'
            data = json.loads(demo['trace'])
            steps, start, end = data['steps'], data['steps'][0], data['steps'][-1]
            code, first = found.program()
            assert data['language'] == LANGUAGE and data['first'] == first, f'{where}: rebuild the demo'
            result = run(code, demo['stdin'])
            assert result.returncode == 0 and result.stdout.decode().replace('\r\n', '\n') == end['out'], \
                f'{where}: the demo does not end with what the program prints'
            if data['kind'] == 'sort':
                assert sorted(end['list']) == sorted(start['list']), f'{where}: the sort lost or gained numbers'
                assert end['list'][-1] == max(start['list']), f'{where}: after a pass the biggest number must be last'
                assert not end['sorted'] or end['list'] == sorted(start['list']), f'{where}: the demo says sorted but is not'
            if data['kind'] == 'search':
                assert end['found'] and end['mid'] == end['target'], f'{where}: the search demo must find its number'
                assert all(s['lo'] <= s['target'] <= s['hi'] for s in steps), f'{where}: the number left the range'
            if data['kind'] == 'try':
                assert end['hits'] and all(s['hit'] == (s['left'] == s['right']) for s in steps if s['type'] == 'try'), \
                    f'{where}: the try demo must find an answer'
            lines = code.split('\n')
            assert all(s['line'] is None or 1 <= s['line'] <= len(lines) for s in steps), f'{where}: a step points at no line'
            shown = len(found.code)
            assert any(s['line'] and first <= s['line'] < first + shown for s in steps), f'{where}: no step runs a line the page shows'
            count += 1
    return count


def check_briefs(lesson, folder, tasks, sections):
    """The task told at the top of a starter (tasks.json "brief") must match its page, its tested program and no more."""
    comment = '#' if LANGUAGE == 'python' else '//'
    for task in tasks:
        where = f'{folder.name} task {task["id"]}'
        assert task['role'] in ROLES, f'{where}: role {task["role"]} is not one of {ROLES}'
        if task['role'] not in builder.BRIEF_ROLES:
            assert 'brief' not in task, f'{where}: only practice students write gets a brief'
            continue
        brief = task.get('brief')
        assert brief and brief.get('title') and brief.get('goal'), f'{where}: practice needs a brief with a title and a goal'
        header = builder.brief_header(task, comment)
        assert len(header.splitlines()) <= builder.BRIEF_LINES, f'{where}: the brief is longer than {builder.BRIEF_LINES} lines'
        # Nothing may read like missing text: the sample shows every output line, and the task says what it means.
        # Only the sample input may hold dots, as data (a map like .#..).
        for line in header.splitlines():
            assert line.startswith(comment + ' 例如输入') or not re.search(r'……|\.\.\.', line), f'{where}: the brief leaves something out: {line}'
        # Courseware never labels work: 作业 as a topic (作业还剩几页) is fine, as a label it is not.
        assert not re.search(r'必做|选做|课后作业|作业[：:]', header), f'{where}: no 必做, 选做 or 作业 labels in a brief'
        # The page is where the task is taught: the title, every number and every quoted word of the brief are on it.
        page = squash(html.unescape(re.sub(r'<[^>]+>', '', sections[task['page'] - 1])))
        told = ' '.join([brief['title']] + brief['goal'])
        for fact in [brief['title']] + re.findall(r'-?\d+(?:\.\d+)?', told) + re.findall(r'“([^”]+)”', told):
            assert squash(fact) in page, f'{where}: the brief says {fact}, page {task["page"]} does not'
        # The sample is what the real program does.
        solution = (folder / task['solution']).read_text(encoding='utf-8')
        if brief.get('sample', True):
            given, want = brief.get('input', task['sample_input']), brief.get('output', task['sample_output'])
            with tempfile.TemporaryDirectory(prefix='lesson-run-') as own:
                put_files(own, task.get('files', {}), folder, where)
                result = run(solution, given, own, lesson_texts(task.get('sources', {}), folder, where))
            assert result.stdout.decode().replace('\r\n', '\n') == want, f'{where}: the brief sample is not what {task["solution"]} prints'
        # No answer: no line of the solution that the starter does not already have.
        starter = (folder / task['starter']).read_text(encoding='utf-8')
        for line in solution.split('\n'):
            key = line.strip()
            if len(squash(key)) >= 8 and not key.startswith(comment) and key not in starter:
                assert key not in header, f'{where}: the brief gives away {key}'
    for file, task in builder.starters(lesson):
        name = file.relative_to(folder).as_posix()
        body = file.read_text(encoding='utf-8')
        for filler in PLACEHOLDERS:
            assert filler not in body, f'{folder.name}/{name}: placeholder text instead of a program: {filler}'
        if not task or task['role'] not in EMPTY_ROLES:
            assert any(not FRAME[LANGUAGE].match(line.strip()) for line in body.split('\n')), \
                f'{folder.name}/{name}: the starter has no program, but students open it to run or change one'
        built = builder.DIST / lesson['id'] / name
        assert built.read_bytes() == builder.starter_text(lesson, name).encode(builder.file_encoding(built)), f'Rebuild dist: {lesson["id"]}/{name}'


# Programs that a careless copy changes: an escape inside a string (\n, \t, \\), a group reference (\1, \g<0>), and what
# HTML escapes (&, <, quotes). check_tools puts them on a page the way build.py does and reads them back.
TRICKY = {
    'python': 'print("a\\nb\\t\\\\")\nprint(r"\\1 \\g<0>", \'&amp; < >\')\n',
    'cpp': '#include <cstdio>\nint main() {\n    int x = 3;\n    printf("%d\\n\\1 & <\\\\>\\n", x);\n    return 0;\n}\n',
}


def check_tools():
    """The way build.py puts an "ide": true program on its page keeps the program as it is."""
    code = TRICKY[LANGUAGE]
    slides = '<section id="page-1" class="slide"><p>one</p></section>\n<section id="page-2" class="slide"><p>two</p></section>'
    pages = Pages(builder.mark_ide(slides, [{'page': 2, 'code': code}], 'check_tools'))
    assert pages.pages[0]['ide'] is None and pages.pages[1]['ide'] == code, \
        f'build.py changes an IDE program on its way to the page: {pages.pages[1]["ide"]!r} is not {code!r}'
    assert compiles(code), f'check_tools: the sample program does not compile: {code!r}'
    # A website button gets its address from "sites", is an IDE-looking button, and is not the page's IDE button.
    demo = {'demo': {'name': 'Demo', 'url': 'https://example.org/?a=1&b=2'}}
    made = builder.fill_sites('<section id="page-1" class="slide"><a class="site step s2" data-site="demo"></a></section>', 'check_tools', demo)
    assert ('<a class="ide site step s2" data-site="demo" href="https://example.org/?a=1&amp;b=2" target="_blank" rel="noopener noreferrer">'
            '▶ 打开 Demo</a>') in made, f'build.py fills a website button wrongly: {made}'
    assert not Pages(made).pages[0]['button'], 'check.py takes a website button for the page\'s IDE button'
    # A page of two files with only a website button: nothing goes to the IDE, so its half a program is not checked there.
    split = Pages(builder.fill_sites('<section id="page-1" class="slide"><pre class="code"><span class="ln">int total(int a, int b);</span></pre>'
                                     '<a class="site" data-site="demo"></a></section>', 'check_tools', demo)).pages[0]
    assert goes_to_site(split), 'a page with only a website button would send its code to the IDE'
    for bad in ('<a class="site" data-site="nowhere"></a>', '<a class="r site" data-site="demo"></a>', '<a class="site" data-site="demo" href="x"></a>'):
        try:
            builder.fill_sites(bad, 'check_tools', demo)
        except AssertionError:
            continue
        raise AssertionError(f'build.py lets a wrong website button through: {bad}')
    # "sources": a program's other files go with it. C++ compiles every .cpp together, so leaving one out fails to link.
    if LANGUAGE == 'cpp':
        main = '#include <iostream>\n#include "budget.h"\nint main() {\n    std::cout << total(2, 3) << std::endl;\n    return 0;\n}\n'
        header = '#ifndef BUDGET_H\n#define BUDGET_H\nint total(int a, int b);\n#endif\n'
        body = '#include "budget.h"\nint total(int a, int b) {\n    return a + b;\n}\n'
        whole = run(main, '', None, {'budget.h': header, 'budget.cpp': body})
        assert whole.returncode == 0 and whole.stdout.decode().strip() == '5', f'sources: main with budget.h and budget.cpp does not run: {plain(whole.stderr)}'
        missing = compile_cpp(main, {'budget.h': header})[1]
        assert missing.returncode != 0 and 'total' in plain(missing.stderr), 'sources: without budget.cpp the program must fail to link'
        assert compile_cpp(main)[1].returncode != 0, 'a program that includes budget.h cannot compile alone'
    else:
        done = run('import budget\nprint(budget.total(2, 3))\n', '', None, {'budget.py': 'def total(a, b):\n    return a + b\n'})
        assert done.returncode == 0 and done.stdout.decode().strip() == '5', f'sources: a program does not find budget.py next to it: {plain(done.stderr)}'


def goes_to_site(page):
    """A page with a website button and no IDE button sends nothing to the IDE: deck.js points its quick button at the website."""
    return page['site'] and not page['button']


def check_ide(text, folder):
    """What a page sends to the IDE must be a whole program, so the student can press Run."""
    claims = json.loads((folder / 'tests/claims.json').read_text(encoding='utf-8'))
    pages = Pages(text)
    hint = 'mark the whole program in tests/claims.json with "ide": true'
    marked = {c['page']: c['code'] for c in claims if c.get('ide')}
    for number, page in enumerate(pages.pages, 1):
        # The deck carries the marked program letter for letter: a \n inside a string stays \n, not a line break.
        assert page['ide'] == marked.get(number), \
            f'{folder.name} page {number}: the IDE program on the page is not the one tests/claims.json marks "ide": true; rebuild'
        if goes_to_site(page):
            continue  # its code goes to the website, file by file; claims with "sources" check it
        code = pages.ide_code(page).strip()
        assert not (page['ide'] and page['slots']), f'{folder.name} page {number} has yellow boxes, so its IDE code must follow them, not "ide"'
        if not code or any(c['page'] == number and c['code'].strip() == code for c in claims):
            continue  # nothing to send, or a claim already runs exactly this program
        if LANGUAGE == 'cpp':
            assert re.search(r'\bmain\s*\(', code), f'{folder.name} page {number} sends only part of a program to the IDE; {hint}'
        assert compiles(code), f'{folder.name} page {number} sends code that does not compile to the IDE; {hint}'
        if LANGUAGE == 'python':
            try:
                result = run(code, '')
            except subprocess.TimeoutExpired:
                continue
            assert b'NameError' not in result.stderr, f'{folder.name} page {number} sends code that uses a name it never sets; {hint}'


class Deck(HTMLParser):
    """Collect program text from <pre data-file> and every local link."""

    def __init__(self, text):
        super().__init__()
        self.shown, self.links, self.file, self.lines = [], [], None, []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'pre' and 'data-file' in attrs:
            self.file, self.lines, self.range = attrs['data-file'], [], attrs.get('data-lines')
        if self.file and tag == 'span' and 'ln' in (attrs.get('class') or '').split():
            self.lines.append('')
        if tag == 'a' and attrs.get('href'):
            self.links.append(attrs['href'])
        if tag in ('script', 'link') and (attrs.get('src') or attrs.get('href')):
            raise AssertionError('External resource: ' + str(attrs))

    def handle_data(self, data):
        if self.file and self.lines:
            self.lines[-1] += data

    def handle_endtag(self, tag):
        if tag == 'pre' and self.file:
            self.shown.append((self.file, '\n'.join(self.lines), self.range))
            self.file = None


def check_programs(folder):
    cases = json.loads((folder / 'tests/contracts.json').read_text(encoding='utf-8'))
    # A file that is another program's "sources" (budget.cpp beside main) is compiled with that program, not alone.
    # A program that has "sources" in its contracts is compiled with them.
    with_main = {path for case in cases for path in case.get('sources', {}).values()}
    own_sources = {case['source']: case['sources'] for case in cases if case.get('sources')}
    scripts = sorted(folder.glob(f'starter/*{SUFFIX}')) + sorted(folder.glob(f'solutions/*{SUFFIX}'))
    for script in scripts:
        if script.relative_to(folder).as_posix() in with_main:
            continue
        code = script.read_text(encoding='utf-8')
        assert '\t' not in code, f'Tab indentation: {script}'
        if LANGUAGE == 'python':
            ast.parse(code, filename=str(script))
        else:
            sources = lesson_texts(own_sources.get(script.relative_to(folder).as_posix(), {}), folder, f'{folder.name} contracts.json')
            built = compile_cpp(code, sources)[1]
            assert built.returncode == 0 and not built.stderr, f'{script}: {built.stderr.decode()}'
    covered = set()
    for case in cases:
        # "files" puts files in place first; "sources" are the program's other files, compiled or imported with it
        # (see compile_cpp); "then" runs on in the same folder, the same program unless a step names a source.
        assert {'source', 'input', 'expected'} <= set(case) <= {'source', 'input', 'expected', 'files', 'sources', 'then'}, f'Wrong keys in contracts.json: {case}'
        later = case.get('then', [])
        assert later or 'then' not in case, f'Contract with an empty "then": {case}'
        for step in later:
            assert {'input', 'expected'} <= set(step) <= {'source', 'input', 'expected'}, f'A step in "then" has input and expected, and may have a source: {step}\n{case}'
        with tempfile.TemporaryDirectory(prefix='lesson-run-') as own:
            put_files(own, case.get('files', {}), folder, f'{folder.name} contracts.json')
            sources = lesson_texts(case.get('sources', {}), folder, f'{folder.name} contracts.json')
            for number, step in enumerate([case] + later, 1):
                at = f'run {number} of {case}' if later else f'{case}'
                result = run((folder / step.get('source', case['source'])).read_text(encoding='utf-8'),
                             (folder / step['input']).read_text(encoding='utf-8'), own, sources)
                assert result.returncode == 0, (at, result.stderr)
                assert result.stdout.decode().replace('\r\n', '\n') == (folder / step['expected']).read_text(encoding='utf-8'), f'Output mismatch: {at}'
                covered.add(step.get('source', case['source']))
            covered |= {path for path in case.get('sources', {}).values() if path.startswith('solutions/')}
    solutions = {p.relative_to(folder).as_posix() for p in folder.glob(f'solutions/*{SUFFIX}')}
    assert covered == solutions, f'Solutions without tests: {solutions - covered}'
    return len(scripts), len(cases)


def plain(stderr):
    # GCC prints curly quotes in a UTF-8 locale and straight ones elsewhere, such as on Windows.
    return stderr.decode(errors='replace').replace('‘', "'").replace('’', "'")


def check_claims(folder):
    """Outputs, errors and warnings the slides promise must happen in a real run."""
    claims = json.loads((folder / 'tests/claims.json').read_text(encoding='utf-8'))
    compiler = local_compiler() if LANGUAGE == 'cpp' else None
    for claim in claims:
        unknown = set(claim) - {'page', 'code', 'stdin', 'stdout', 'error', 'warning', 'ide', 'files', 'sources', 'then'}
        assert not unknown, f'Unknown key in claims.json: {", ".join(sorted(unknown))}: {claim}'
        assert not ('then' in claim or 'files' in claim) or 'stdout' in claim or 'error' in claim, \
            f'A claim with "then" or "files" needs stdout or error, or it is never run: {claim}'
        # "sources": the program's other files ({"budget.h": "tests/budget.h"}), compiled with it (C++) or put next to it.
        sources = lesson_texts(claim.get('sources', {}), folder, f'{folder.name} claims.json')
        if 'warning' in claim:
            # A warning does not stop the program: it must compile, and the compiler must say it.
            if LANGUAGE == 'cpp':
                built = compile_cpp(claim['code'], sources)[1]
                assert built.returncode == 0, f'A warning claim must compile: {claim}\n{plain(built.stderr)}'
                said = plain(built.stderr)
            else:
                assert compiles(claim['code']), f'A warning claim must compile: {claim}'
                said = plain(run(claim['code'], claim.get('stdin', ''), None, sources).stderr)
            for line in texts(claim['warning'], compiler):
                assert line in said, f'Warning not printed: {line}\n{claim}\n{said}'
        if 'stdout' not in claim and 'error' not in claim:
            if 'warning' in claim:
                continue  # it compiled and gave its warning; that is all the page shows
            # A program that never stops, given to the IDE as it is: it only has to compile.
            assert claim.get('ide'), f'Claim without stdout, error or warning: {claim}'
            assert compiles(claim['code'], sources), f'IDE program does not compile: {claim}'
            continue
        # "then": more runs in the same folder, one after another, for a program that finds what an earlier run wrote. Each
        # has stdout or error, may have stdin, and runs the same program unless it brings its own code.
        later = claim.get('then', [])
        assert later or 'then' not in claim, f'Claim with an empty "then": {claim}'
        for step in later:
            assert set(step) <= {'code', 'stdin', 'stdout', 'error'} and ('stdout' in step) != ('error' in step), \
                f'A step in "then" has stdout or error, and may have code and stdin: {step}\n{claim}'
        with tempfile.TemporaryDirectory(prefix='lesson-run-') as own:
            put_files(own, claim.get('files', {}), folder, f'{folder.name} claims.json')
            for number, step in enumerate([claim] + later, 1):
                at = f'run {number} of {claim}' if later else f'{claim}'
                result = run(step.get('code', claim['code']), step.get('stdin', ''), own, sources)
                if 'error' in step:
                    stderr = plain(result.stderr)
                    assert result.returncode != 0, f'Claim failed, the program did not stop with an error: {at}'
                    for line in texts(step['error'], compiler):
                        assert line in stderr, f'Claim failed: {line}\n{at}\n{stderr}'
                else:
                    assert result.returncode == 0 and result.stdout.decode().replace('\r\n', '\n') == step['stdout'], \
                        f'Claim failed: {at}\nit printed {result.stdout.decode(errors="replace")!r} {plain(result.stderr)}'
    return len(claims)


def box_line(text, prefix):
    """A line as an error box shows it and as a claim gives it: no file name in front, no … at the end, single spaces."""
    text = text.strip()
    if prefix and text.startswith(prefix):
        text = text[len(prefix):]
    text = re.sub(r'\s*…$', '', text)
    return re.sub(r'\s+', ' ', text).strip()


def check_boxes(text, claims, folder):
    """Each IDE line in an error box (div.tb) must be the text of an error or warning claim on that page, so the page
    shows what the IDE really prints. Returns how many lines were checked."""
    if LANGUAGE not in BOX_LINES:
        return 0
    pattern, prefix = BOX_LINES[LANGUAGE]
    checked = 0
    for number, section in enumerate(re.findall(r'<section id="page-\d+".*?</section>', text, re.S), 1):
        want = {box_line(line, prefix) for c in claims if c['page'] == number
                for key in ('error', 'warning') for line in texts(c.get(key), IDE_COMPILER.get(LANGUAGE))}
        for box in re.findall(r'<div class="tb\b[^"]*"[^>]*>(.*?)</div>', section, re.S):
            for part in re.split(r'<br\s*/?>|\n', box):
                shown = box_line(html.unescape(re.sub(r'<[^>]+>', '', part)), prefix)
                if pattern.search(shown):
                    checked += 1
                    assert shown in want, f'{folder.name} page {number}: the error box shows a line no claim on that page gives:\n  {shown}\n' \
                        f'  claims there: {sorted(want) or "none"}'
    return checked


def check_deck(lesson, folder):
    built = builder.DIST / lesson['id'] / 'index.html'
    text = built.read_text(encoding='utf-8')
    assert text == builder.render(lesson), f'Rebuild dist: {lesson["id"]}'
    assert not re.search(r'/Users/|/home/|[A-Za-z]:\\\\', text), 'Absolute path in deck'
    assert not re.search(r'@import|https?://[^"\')\s]+\.(?:js|css)\b', text), 'Remote resource in deck'
    deck = Deck(text)
    assert deck.shown, 'Deck shows no tested program'
    # No code anywhere in the deck (pages, answer pages, a size written by hand) is smaller than the build allows.
    small = [(label, int(size)) for label, body in re.findall(r'<section [^>]*aria-label="([^"]*)"(.*?)</section>', text, re.S)
             for size in re.findall(r'class="editor[^"]*"[^>]*--fs:(\d+)px', body) if int(size) < builder.MIN_CODE]
    assert not small, f'{lesson["id"]}: code below {builder.MIN_CODE}px: ' + ', '.join(f'{l} ({n}px)' for l, n in small) + \
        '; show fewer lines, move the sentences to steps, or split the page'
    check_ide(text, folder)
    changes = check_changes(text, folder)
    algos = check_algos(text)
    claims = json.loads((folder / 'tests/claims.json').read_text(encoding='utf-8'))
    boxes = check_boxes(text, claims, folder)
    traced, untraced, wrong = traces.check_deck(text, claims, LANGUAGE, folder)
    assert not wrong, f'{folder.name}: a trace page lights lines out of step with a real run\n' + \
        '\n'.join(f'  page {n}: {note}' for n, note in wrong)
    TRACES.append((folder.name, traced, untraced))
    for file, code, lines in deck.shown:
        want = (folder / file).read_text(encoding='utf-8').strip()
        if lines:
            first, last = map(int, lines.split('-'))
            want = '\n'.join(want.split('\n')[first - 1:last]).strip()
        assert code.strip() == want, f'Slide code differs from {file}'
    pages = builder.page_count(text)
    tasks = json.loads((folder / 'tasks.json').read_text(encoding='utf-8'))
    sections = re.findall(r'<section id="page-\d+".*?</section>', text, re.S)
    check_briefs(lesson, folder, tasks, sections)
    # Each challenge (独立迁移) has one reference-answer page, right after it or after its hint page, and its answer may
    # show there only. Every other answer students write stays off the slides.
    answer_at = {}
    for n, section in enumerate(sections, 1):
        found = re.search(r'data-answer="([^"]+)"', section)
        if found:
            assert found.group(1) not in answer_at, f'{folder.name}: two answer pages for task {found.group(1)}'
            answer_at[found.group(1)] = n
    for task in tasks:
        if task['role'] != '独立迁移':
            assert task['id'] not in answer_at, f'{folder.name}: only a challenge (独立迁移) gets an answer page, not task {task["id"]}'
            continue
        n = answer_at.get(task['id'])
        assert n, f'{folder.name}: challenge {task["id"]} needs its answer page: <!-- @answer {task["id"]} | … --> after its hint page'
        between = sections[task['page']:n - 1]
        assert n > task['page'] and all('aria-label="提示"' in b for b in between) and len(between) <= 1, \
            f'{folder.name}: the answer to {task["id"]} goes right after the challenge (page {task["page"]}) or its hint page, not on page {n}'
    for task in tasks:
        assert 1 <= task['page'] <= pages, f'Bad page: {task["id"]}'
        assert (folder / task['starter']).is_file() and (folder / task['solution']).is_file()
        if task['role'] in HIDDEN_ROLES:
            own = sections[answer_at[task['id']] - 1] if task['id'] in answer_at else ''
            text_now = text.replace(own, '') if own else text
            attributes = [unquote(html.unescape(v)) for v in re.findall(r'="([^"]*)"', text_now)]
            shown = squash(html.unescape(re.sub(r'<[^>]+>', '', text_now)) + ''.join(attributes))
            answer = (folder / task['solution']).read_text(encoding='utf-8').strip()
            escaped = html.escape(answer, quote=True).replace('\n', '&#10;')
            assert answer not in text_now and escaped not in text_now, f'Answer shown on slides: {task["solution"]}'
            # Spaces and line breaks may differ on a page, so compare with all whitespace removed,
            # in the visible text, in every attribute (IDE links carry code) and in every file given to students.
            key = squash(answer)
            assert key != squash((folder / task['starter']).read_text(encoding='utf-8')), f'Starter is the answer: {task["starter"]}'
            assert key not in shown, f'Answer shown on slides: {task["solution"]}'
            for file in built.parent.rglob('*'):
                if file.is_file() and file.suffix in TEXT_FILES and file != built:
                    given = file.read_text(encoding='utf-8')
                    for form in (given, html.unescape(given)):
                        assert key not in squash(form), f'Answer in {file.relative_to(builder.DIST)}'
    for link in deck.links:
        parts = urlsplit(link)
        if not parts.scheme and parts.path:
            assert (built.parent / unquote(parts.path)).is_file(), f'Broken link: {link}'
    assert '<a class="ide' in text, 'Deck has no IDE link'
    return pages, changes, algos, boxes


def squash(text):
    return re.sub(r'\s+', '', text)


def check_dist():
    assert not list(builder.DIST.rglob('solutions')) and not list(builder.DIST.rglob('tests')), 'Teacher material in dist'
    for key, info in builder.site().get('sites', {}).items():
        assert re.fullmatch(r'[a-z0-9-]+', key) and set(info) == {'name', 'url'} and info['url'].startswith('https://'), \
            f'site.json "sites": {key} needs a name and an https url: {info}'
    index = builder.DIST / 'index.html'
    text = index.read_text(encoding='utf-8')
    assert text == builder.render_index(builder.course()), 'Rebuild dist index'
    assert not re.search(r'/Users/|/home/', text), 'Absolute path in index'
    links = local_links(index)
    for lesson in builder.lessons():
        pages = builder.page_count((builder.DIST / lesson['id'] / 'index.html').read_text(encoding='utf-8'))
        said = re.search(rf'(\d+) 页，[^\n]*\n<nav [^>]*><a href="{lesson["id"]}/index\.html"', text)
        assert said and int(said.group(1)) == pages, f'dist/index.html says {said and said.group(1)} pages for {lesson["id"]}, its deck has {pages}'
        page = builder.DIST / lesson['id'] / 'starter' / 'index.html'
        assert page.is_file() and page.read_text(encoding='utf-8') == builder.render_starter(lesson), f'Rebuild dist starter page: {lesson["id"]}'
        lab = builder.lab_files(lesson)
        for name, made in lab.items():
            built = builder.DIST / lesson['id'] / 'lab' / name
            assert built.is_file() and built.read_text(encoding='utf-8') == made, f'Rebuild dist: {lesson["id"]}/lab/{name}'
        deck = (builder.DIST / lesson['id'] / 'index.html').read_text(encoding='utf-8')
        for paths in re.findall(r'data-lab="([^"]*)"', deck):
            for path in paths.split():
                folder, _, name = path.partition('/')
                assert folder == lesson['id'] and name in lab, f'{lesson["id"]}: a lab button opens {path}, but lab.json makes no such file for this lesson'
        # A website button opens the address site.json gives it, in a new tab.
        sites = builder.site().get('sites', {})
        for button in re.findall(r'<a [^>]*data-site="[^"]*"[^>]*>', deck):
            key, href = re.search(r'data-site="([^"]*)"', button).group(1), re.search(r'href="([^"]*)"', button)
            assert key in sites and href and html.unescape(href.group(1)) == sites[key]['url'] and 'target="_blank"' in button, \
                f'{lesson["id"]}: rebuild dist, or add "{key}" to site.json "sites": {button}'
        stale = builder.stale_starters(lesson)
        assert not stale, f'Rebuild dist: {lesson["id"]} still has starters the lesson took out: {[f.name for f in stale]}'
        links += local_links(page)
    return len(links)


def check_pdf_links(pdf):
    """A link in a PDF is an address on the web, or opens a file seen from the PDF's own folder."""
    for raw in builder.PDF_URI.findall(pdf.read_bytes()):
        parts = urlsplit(re.sub(rb'\\(.)', rb'\1', raw, flags=re.S).decode('ascii'))
        assert parts.scheme in ('http', 'https') or (not parts.scheme and (pdf.parent / unquote(parts.path)).resolve().is_file()), \
            f'Link in {pdf.relative_to(builder.DIST).as_posix()} opens nothing: {raw.decode()}'


def local_links(page):
    """Every local link must open a file: GitHub Pages lists no folders, so a link to one is a 404 online."""
    text = page.read_text(encoding='utf-8')
    assert not re.search(r'/Users/|/home/|[A-Za-z]:\\\\', text), f'Absolute path in {page.relative_to(builder.DIST)}'
    links = []
    for link in re.findall(r'href="([^"]+)"', text):
        parts = urlsplit(html.unescape(link))
        if parts.scheme or not parts.path:
            continue
        target = (page.parent / unquote(parts.path)).resolve()
        assert target.is_relative_to(builder.DIST.resolve()), f'Link leaves dist: {page.relative_to(builder.DIST)}: {link}'
        assert target.is_file(), f'Link to a folder or a missing file: {page.relative_to(builder.DIST)}: {link}'
        links.append(link)
    return links


def check_docs():
    """Every Markdown link in the whole repository opens a file in it: someone who clones only this repository has nothing else."""
    repo = ROOT.parent.resolve()
    count = 0
    for doc in repo.rglob('*.md'):
        if {'.git', 'dist', 'node_modules', '.preview'} & set(doc.relative_to(repo).parts):
            continue
        name = doc.relative_to(repo).as_posix()
        for link in re.findall(r'\]\(<?([^)#>\s]*)>?(?:#[^)\s]*)?(?:\s+"[^"]*")?\)', doc.read_text(encoding='utf-8')):
            if not link or urlsplit(link).scheme:
                continue
            target = (doc.parent / unquote(link)).resolve()
            assert target.is_relative_to(repo), f'Link leaves the repository: {name}: {link}'
            assert target.exists(), f'Broken link: {name}: {link}'
            count += 1
    return count


def check_readme():
    """The course table in basics/README.md gives each lesson the page count the home page (dist/index.html) gives it.
    A row is | [课](dist/<lesson>/index.html) | 主题 | 页数 |, for main and extra lessons alike."""
    home = (builder.DIST / 'index.html').read_text(encoding='utf-8')
    built = {lesson: int(n) for n, lesson in re.findall(r'，(\d+) 页，[^<]*</p></div>\s*<nav [^>]*><a href="([^"/]+)/index\.html">', home)}
    rows = re.findall(r'^\|[^|]*\(dist/([^)/]+)/index\.html\)[^|]*\|[^|]*\|\s*(\d+)\s*\|', (ROOT / 'README.md').read_text(encoding='utf-8'), re.M)
    lessons = [lesson['id'] for lesson in builder.lessons()]
    assert sorted(built) == sorted(lessons), 'The home page does not give a page count for every lesson'
    wrong = [f'{lesson}: no row' for lesson in lessons if lesson not in dict(rows)]
    wrong += [f'{lesson}: {"two rows" if lesson in built else "a row, but no such lesson"}' for lesson, _ in rows
              if lesson not in built or [l for l, _ in rows].count(lesson) > 1]
    wrong += [f'{lesson}: says {n}, the home page says {built[lesson]}' for lesson, n in rows if lesson in built and int(n) != built[lesson]]
    assert not wrong, 'Course table in README.md is out of date:\n' + '\n'.join(f'  {w}' for w in dict.fromkeys(wrong))


LAYOUTS = ['cover', 'notes', 'walk', 'predict', 'columns', 'try', 'ask', 'hints']


def check_layouts(lesson, folder):
    """Pages moved to layouts: each names one of the eight layouts (or is a free page, class free), and outside free
    pages nothing carries left/top/right/bottom; build.py stops on a code box with colours written by hand (a bug hunt
    and a box with yellow boxes may keep theirs). A lesson marked "structured" in course.json has moved every page."""
    text = (folder / 'slides.html').read_text(encoding='utf-8')
    moved = 0
    for n, section in enumerate(re.findall(r'<section\b.*?</section>', text, re.S), 1):
        classes = re.search(r'<section class="([^"]*)"', section).group(1).split()
        named = [c[4:] for c in classes if c.startswith('lay-')]
        where = f'{folder.name} page {n} of slides.html'
        if not named and 'free' not in classes:
            assert not builder.structured(lesson), \
                f'{where}: the lesson is marked structured; name one layout ({", ".join("lay-" + l for l in LAYOUTS)}) or make it a free page (class free)'
            continue
        moved += 1
        assert len(named) <= 1 and all(l in LAYOUTS for l in named) and (named or 'free' in classes), \
            f'{where}: one layout, one of {", ".join("lay-" + l for l in LAYOUTS)}'
        if 'free' in classes:
            continue
        # A part a layout cannot hold may keep its own place with class free; its children go with it.
        kept = section
        while (found := re.search(r'<(\w+)[^>]*class="[^"]*\bfree\b[^"]*"[^>]*>', kept)):
            tag, start, depth, at = found.group(1), found.start(), 0, found.start()
            for m in re.finditer(f'<{tag}\\b|</{tag}>', kept[start:]):
                depth += -1 if m.group().startswith('</') else 1
                if depth == 0:
                    at = start + m.end()
                    break
            kept = kept[:start] + kept[at:]
        tierrules.check_section(section, where)
        placed = re.findall(r'style="[^"]*(?<![\w-])(left|top|right|bottom)\s*:', kept)
        assert not placed, f'{where}: the layout places its parts; take out {", ".join(sorted(set(placed)))} (or mark the part free)'
    return moved


# Every attribute a page may carry; add a new one here when a component needs it.
ATTRIBUTES = set("""class style type value href target rel id aria-label inputmode autocomplete spellcheck maxlength
    data-steps data-at data-chapter data-file data-full data-lines data-light data-point data-stdin data-mod data-change
    data-code data-code-file data-right data-fb data-empty data-bug data-yes data-no data-op data-var data-kind data-eval
    data-algo data-list data-size data-lo data-hi data-mid data-target data-speed data-lab data-site""".split())


class Attributes(HTMLParser):
    """Every tag that carries an attribute no page uses: (line, tag, name)."""

    def __init__(self, text):
        super().__init__()
        self.unknown = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        self.unknown += [(self.getpos()[0], tag, name) for name, _ in attrs if name not in ATTRIBUTES]


def check_attributes(folder):
    """An English quote inside data-fb="..." ends the attribute there; the rest of the sentence turns into attribute names
    nobody knows, and students see half a sentence. Write such a quote as &quot;."""
    found = Attributes((folder / 'slides.html').read_text(encoding='utf-8')).unknown
    lines = {}
    for line, tag, name in found:
        lines.setdefault((line, tag), []).append(name)
    assert not found, f'{folder.name}: unknown attribute; a quote inside an attribute is written &quot; (a new attribute goes into ATTRIBUTES)\n' + \
        '\n'.join(f'  slides.html line {line}, <{tag}>: {" ".join(names)}' for (line, tag), names in lines.items())


def check_course():
    """Extra lessons (附加课程) in course.json: "extra": 1, 2 ... in order, all after the main route, in a stage of their
    own, with an id that does not start with digits (the main lessons' number comes from the digits in front of the id)."""
    items = builder.course()
    extras = [item for item in items if 'extra' in item]
    for n, item in enumerate(extras, 1):
        where = f'course.json: extra lesson "{item.get("title")}"'
        assert item['extra'] == n and type(item['extra']) is int, f'{where}: number the extra lessons 1, 2 ... in order ("extra": {n})'
        assert not re.match(r'\d', item.get('id', '')), f'{where}: an extra lesson\'s id does not start with digits, e.g. x{n}-printf-scanf'
    if extras:
        first = items.index(extras[0])
        assert all('extra' in item for item in items[first:]), 'course.json: extra lessons come after every main lesson'
        shared = {item['stage'] for item in extras} & {item['stage'] for item in items[:first]}
        assert not shared, f'course.json: extra lessons have a stage of their own, not {", ".join(sorted(shared))}'
    return sum('id' in item for item in extras)


def main():
    scripts = cases = claims = pages = changes = algos = boxes = moved = 0
    lessons = builder.lessons()
    extras = check_course()
    check_tools()
    for lesson in lessons:
        folder = ROOT / 'lessons' / lesson['id']
        s, c = check_programs(folder)
        scripts += s; cases += c
        claims += check_claims(folder)
        moved += check_layouts(lesson, folder)
        check_attributes(folder)
        p, c, a, b = check_deck(lesson, folder)
        algos += a; boxes += b
        pages += p; changes += c
    links = check_dist()
    stale = [lesson['id'] for lesson in builder.stale_pdfs()]
    assert not stale, f'PDF older than its deck, run python3 tools/build.py --pdf: {", ".join(stale)}'
    for pdf in sorted(builder.DIST.rglob('*.pdf')):
        found = builder.local_paths(pdf.read_bytes())
        assert not found, f'Absolute path in {pdf.relative_to(builder.DIST).as_posix()}: {found[0]}'
        check_pdf_links(pdf)
    docs = check_docs()
    check_readme()
    import promo
    promo.check()  # README.md and home/index.html are what home/content.json makes
    traced = sum(t for _, t, _ in TRACES)
    untraced = [(name, n, note) for name, _, skipped in TRACES for n, note in skipped]
    if '--traces' in sys.argv:
        for name, n, note in untraced:
            print(f'not traced: {name} page {n}: {note}')
    print(f'PASS: {len(lessons)} lesson(s){f" ({extras} extra)" if extras else ""}, {pages} pages, {scripts} scripts, {cases} output cases, {claims} slide claims, {changes} code changes, {algos} algorithm demos, {boxes} error-box lines, {traced} trace pages ({len(untraced)} not checkable, see --traces), {moved} pages on layouts, {links} index and starter links, {docs} document links.')


if __name__ == '__main__':
    main()
