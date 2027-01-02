"""Refresh the commit dates on the portfolio page.

For every card in index.html: first and last own commit and the number of own commits,
read from the local clone in D:/Projects/<repo> (after `git fetch`, all branches on GitHub; local
branches do not count, a backup of a rewritten history would count every commit twice; author "Ralf" only, because Schicksalsschmiede is a fork). Also updates the stat tiles in the header
(number of weeks rounded up with the time span, sum of commits, number of projects, active lines of code) and the
"as of" date in the footer.

Active lines of code: non-blank lines that `git blame` gives to author "Ralf" in the code files of each repo's default
branch as it is now. So the fork's original code does not count, nor deleted or rewritten lines. Left out on purpose:
copies of other libraries and of BlindSwitchClient (counted once, in its own repo) and plain data (SKIP).

Run:  python tools/update_dates.py
"""
import collections
import concurrent.futures
import datetime
import io
import os
import re
import subprocess
import sys

PROJECTS = 'D:/Projects/'
# card title -> repo folder
REPOS = {
    'Leos Adventure': 'Leos Adventure',  # clone folder with a space
    'CouchFight': 'CouchFight',
    'Sandbox War': 'SandboxWar',
    'TinkerClick': 'TinkerClick',
    'RunThemAll': 'RunThemAll',
    'BAR Unit Comparer': 'BARUnitComparer',
    'BAR Level Editor': 'BARLevelEditor',
    'Schicksalsschmiede': 'RealmsOfArkaniaMod',  # clone folder keeps the old repo name
    'BlindSwitch': 'Blindswitch',
    'BlindSwitchClient': 'BlindSwitchClient',
    'PrivateBox': 'PrivateBox',
}
# files that count as code, by language
CODE = {'.js': 'JavaScript', '.mjs': 'JavaScript', '.ts': 'TypeScript', '.lua': 'Lua', '.c': 'C', '.h': 'C',
        '.cpp': 'C++', '.py': 'Python', '.go': 'Go', '.abt': 'DSA Script', '.html': 'HTML', '.css': 'CSS',
        '.ps1': 'PowerShell', '.bat': 'Batch', '.cmd': 'Batch', '.sh': 'Shell', '.asm': 'Assembly'}
# not counted: other people's libraries, the copies of BlindSwitchClient in the games, plain data
SKIP = re.compile(r'(^|/)(vendor|third_party|node_modules|test-data)/|^LevelEditor/levels/'
                  r'|(^|/)blindswitchClient(/|\.js$)|^site/js/blindswitch/', re.I)
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()


def day(d, year=True):
    return f'{MONTHS[d.month - 1]} {d.day}' + (f', {d.year}' if year else '')


def span(a, b):
    if a == b:
        return day(a)
    return f'{day(a, a.year != b.year)} – {day(b)}'


def own_commits(repo):
    path = PROJECTS + repo
    subprocess.run(['git', '-C', path, 'fetch', '-q', 'origin'], check=False)
    out = subprocess.run(['git', '-C', path, 'log', '--remotes=origin', '--author=Ralf', '--format=%ad', '--date=short'],
                         capture_output=True, text=True, check=True).stdout.split()
    return sorted(datetime.date.fromisoformat(x) for x in out)


def git(path, *args):
    return subprocess.run(['git', '-C', path, *args], capture_output=True, text=True,
                          encoding='utf-8', errors='replace').stdout


def own_lines(repo):
    """Non-blank lines of code by Ralf in the default branch as it is now, per language (see the module docstring)."""
    path = PROJECTS + repo
    git(path, 'remote', 'set-head', 'origin', '-a')         # the default branch may have changed on GitHub
    ref = git(path, 'rev-parse', '--abbrev-ref', 'origin/HEAD').strip()
    now = set(git(path, 'ls-tree', '-r', '--name-only', ref).splitlines())
    touched = set(git(path, 'log', '--author=Ralf', '--format=', '--name-only', ref).splitlines())
    files = [f for f in now & touched if os.path.splitext(f)[1].lower() in CODE and not SKIP.search(f)]

    def count(f):
        n, author = 0, ''
        for line in git(path, 'blame', '--line-porcelain', ref, '--', f).splitlines():
            if line.startswith('author '):
                author = line[7:]
            elif line.startswith('\t') and 'Ralf' in author and line[1:].strip():
                n += 1
        return n

    langs = collections.Counter()
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        for f, n in zip(files, pool.map(count, files)):
            langs[CODE[os.path.splitext(f)[1].lower()]] += n
    return langs


def main():
    page = 'index.html'
    s = io.open(page, encoding='utf-8').read()
    cards = re.findall(r'    <article[^>]*>.*?</article>\n', s, re.S)
    firsts, lasts, total, langs = [], [], 0, collections.Counter()
    titles = [re.search(r'<h3>([^<]*)', card).group(1).strip() for card in cards]
    for title in titles:
        if title not in REPOS:
            sys.exit(f'No repo known for card "{title}": add it to REPOS in {__file__}')
    with concurrent.futures.ThreadPoolExecutor(3) as pool:  # a few repos at a time
        results = list(pool.map(lambda t: (own_commits(REPOS[t]), own_lines(REPOS[t])), titles))
    for card, title, (dates, own) in zip(cards, titles, results):
        firsts.append(dates[0]); lasts.append(dates[-1]); total += len(dates)
        langs += own; lines = sum(own.values())
        text = f'{span(dates[0], dates[-1])} · {len(dates)} commits · {lines:,} lines of code'
        new = re.sub(r'(<div class="dates"><svg.*?</svg>).*?</div>', lambda m: m.group(1) + text + '</div>', card, flags=re.S)
        s = s.replace(card, new, 1)
        print(f'{title:24} {text}')
    a, b = min(firsts), max(lasts)
    weeks = -(-((b - a).days + 1) // 7)  # started weeks, rounded up
    days = (b - a).days + 1
    live = sum('ralf1108.github.io' in card for card in cards)
    loc = sum(langs.values())
    stats = [(str(weeks), 'weeks', span(a, b), ''),
             (f'{total:,}', 'commits', f'about {round(total / days)} a day', ''),
             (str(len(cards)), 'projects', f'{live} of them run in the browser', ''),
             (f'{loc:,}', 'lines of code', 'own code, in use today · by language ›', ' class="loc"'),
             ('0', 'lines typed by hand', 'all written with Claude Code', ' class="zero"')]
    def tile(n, label, sub, c):
        inner = f'<b>{n}</b><span>{label}</span><small>{sub}</small>'
        if c == ' class="loc"':  # opens the popover with the languages (HTML popover, no script)
            inner = f'<button type="button" popovertarget="langs" aria-label="{n} {label}: show them by language">{inner}</button>'
        return f'      <li{c}>{inner}</li>\n'
    items = ''.join(tile(*t) for t in stats)
    s, found = re.subn(r'<ul class="stats">.*?</ul>', lambda m: '<ul class="stats">\n' + items + '    </ul>', s, flags=re.S)
    if found != 1:
        sys.exit('No <ul class="stats"> in the header')
    top = langs.most_common(1)[0][1]
    pct = lambda p: f'{p:.0f} %' if p >= .5 else '&lt;1 %'
    rows = ''.join(f'        <li><span>{lang}</span><i style="--w:{n / top * 100:.1f}%"></i><b>{n:,}</b>'
                   f'<small>{pct(n / loc * 100)}</small></li>\n' for lang, n in langs.most_common())
    s, found = re.subn(r'(<ul class="langlist">\n).*?(      </ul>)', lambda m: m.group(1) + rows + m.group(2), s, flags=re.S)
    if found != 1:
        sys.exit('No <ul class="langlist"> in the page')
    s = re.sub(r'as of \w+ \d+, \d+\.', f'as of {day(datetime.date.today())}.', s)
    io.open(page, 'w', encoding='utf-8', newline='\n').write(s)
    print(f'{"All":24} {span(a, b)} · {total:,} commits · {loc:,} lines of code')
    for lang, n in langs.most_common():
        print(f'  {lang:22} {n:8,}')


if __name__ == '__main__':
    main()
