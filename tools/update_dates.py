"""Refresh the commit dates on the portfolio page.

For every card in index.html: first and last own commit and the number of own commits,
read from the local clone in D:/Projects/<repo> (after `git fetch --all`, all branches,
author "Ralf" only, because Schicksalsschmiede is a fork). Also updates the stat tiles in the header
(number of weeks rounded up with the time span, sum of commits, number of projects) and the "as of" date in the footer.

Run:  python tools/update_dates.py
"""
import datetime
import io
import re
import subprocess
import sys

PROJECTS = 'D:/Projects/'
# card title -> repo folder
REPOS = {
    'CouchFight': 'CouchFight',
    'Sandbox War': 'SandboxWar',
    'TinkerClick': 'TinkerClick',
    'RunThemAll': 'RunThemAll',
    'BAR Unit Comparer': 'BARUnitComparer',
    'BAR Level Editor': 'BARLevelEditor',
    'Schicksalsschmiede': 'RealmsOfArkaniaMod',  # clone folder keeps the old repo name
    'BlindSwitch': 'Blindswitch',
    'BlindSwitchClient': 'BlindSwitchClient',
}
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()


def day(d, year=True):
    return f'{MONTHS[d.month - 1]} {d.day}' + (f', {d.year}' if year else '')


def span(a, b):
    if a == b:
        return day(a)
    return f'{day(a, a.year != b.year)} – {day(b)}'


def own_commits(repo):
    path = PROJECTS + repo
    subprocess.run(['git', '-C', path, 'fetch', '-q', '--all'], check=False)
    out = subprocess.run(['git', '-C', path, 'log', '--all', '--author=Ralf', '--format=%ad', '--date=short'],
                         capture_output=True, text=True, check=True).stdout.split()
    return sorted(datetime.date.fromisoformat(x) for x in out)


def main():
    page = 'index.html'
    s = io.open(page, encoding='utf-8').read()
    cards = re.findall(r'    <article[^>]*>.*?</article>\n', s, re.S)
    firsts, lasts, total = [], [], 0
    for card in cards:
        title = re.search(r'<h3>([^<]*)', card).group(1).strip()
        if title not in REPOS:
            sys.exit(f'No repo known for card "{title}": add it to REPOS in {__file__}')
        dates = own_commits(REPOS[title])
        firsts.append(dates[0]); lasts.append(dates[-1]); total += len(dates)
        text = f'{span(dates[0], dates[-1])} · {len(dates)} commits'
        new = re.sub(r'(<div class="dates"><svg.*?</svg>).*?</div>', lambda m: m.group(1) + text + '</div>', card, flags=re.S)
        s = s.replace(card, new, 1)
        print(f'{title:24} {text}')
    a, b = min(firsts), max(lasts)
    weeks = -(-((b - a).days + 1) // 7)  # started weeks, rounded up
    days = (b - a).days + 1
    live = sum('ralf1108.github.io' in card for card in cards)
    stats = [(str(weeks), 'weeks', span(a, b), ''),
             (f'{total:,}', 'commits', f'about {round(total / days)} a day', ''),
             (str(len(cards)), 'projects', f'{live} of them run in the browser', ''),
             ('0', 'lines typed by hand', 'all written with Claude Code', ' class="zero"')]
    items = ''.join(f'      <li{c}><b>{n}</b><span>{label}</span><small>{sub}</small></li>\n' for n, label, sub, c in stats)
    s, found = re.subn(r'<ul class="stats">.*?</ul>', lambda m: '<ul class="stats">\n' + items + '    </ul>', s, flags=re.S)
    if found != 1:
        sys.exit('No <ul class="stats"> in the header')
    s = re.sub(r'as of \w+ \d+, \d+\.', f'as of {day(datetime.date.today())}.', s)
    io.open(page, 'w', encoding='utf-8', newline='\n').write(s)
    print(f'{"All":24} {span(a, b)} · {total:,} commits')


if __name__ == '__main__':
    main()
