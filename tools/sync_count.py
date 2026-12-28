#!/usr/bin/env python3
"""계산기 개수를 홈페이지 목록(#all)에서 세어 모든 표기에 써 넣는다.
사용: 계산기를 추가·삭제한 뒤  python3 tools/sync_count.py   (--check 는 다르면 실패만 알림)
"""
import re, sys, json
from pathlib import Path
PUB = Path(__file__).resolve().parent.parent / 'public'
rd = lambda f: (PUB / f).open(encoding='utf-8', newline='').read()
home = rd('index.html')
zone = home[home.index('id="all"'):home.index('id="blogH"')]
cards = re.findall(r'<a class="li" href="(/[a-z0-9-]+)".*?<b>(.*?)</b>', zone, re.S)
n = len(cards)
assert n and len({c[0] for c in cards}) == n, '목록이 비었거나 주소가 겹침'
calc = sum(t.strip().endswith('계산기') for _, t in cards)  # 순위·비교 페이지는 계산기 개수에서 뺀다
extra = n - calc
RULES = {
 'index.html': [r'(계산기 )\d+(개가 투자)', r'(등 )\d+(가지 돈 계산)', r'(돈 계산 (?:<span data-calc-count>)?)\d+((?:</span>)?가지)', r'(<b(?: data-calc-count-unit)?>)\d+(개</b><small>무료 계산기)'],
 'about.html': [r'(무료 계산기 )\d+(개 모음)', r'(등 )\d+(가지 돈 계산)', r'(지금 )\d+(개의 계산기)'],
 '404.html': [r'(분야별 계산기 )\d+(개)'],
}
bad = []
def save(f, old, new):
    if old != new:
        bad.append(f)
        if '--check' not in sys.argv:
            (PUB / f).open('w', encoding='utf-8', newline='').write(new)
for f, rules in RULES.items():
    old = s = rd(f)
    for r in rules:
        s, k = re.subn(r, lambda m: m.group(1) + str(calc) + m.group(2), s)
        assert k, f'{f}: 표기를 못 찾음 {r}'
    # 분야 제목 옆 숫자도 그 분야 카드 수로
    s = re.sub(r'(<section class="gp"><h3>[^<]*<span>)\d+(</span></h3>)(.*?)(</section>)',
               lambda m: m.group(1) + str(m.group(3).count('class="li"')) + m.group(2) + m.group(3) + m.group(4), s, flags=re.S)
    if f == 'about.html':
        s, k = re.subn(r'(순위·비교 자료 )\d+(개를)', lambda m: m.group(1) + str(extra) + m.group(2), s)
        assert k == 1
    if f == 'index.html':  # 구조화 데이터 목록도 카드와 똑같이
        items = [{'@type': 'ListItem', 'position': i + 1, 'name': t.replace('&amp;', '&'), 'url': 'https://punddon.com' + u} for i, (u, t) in enumerate(cards)]
        s, k = re.subn(r'"numberOfItems": \d+, "itemListElement": \[.*?\}\]', lambda m: f'"numberOfItems": {n}, "itemListElement": ' + json.dumps(items, ensure_ascii=False), s, flags=re.S)
        assert k == 1
    save(f, old, s)
print(f'계산기 {calc}개 + 순위·비교 {extra}개 ·', ('다름: ' if '--check' in sys.argv else '고침: ') + ', '.join(bad) if bad else '모두 일치')
sys.exit(1 if bad and '--check' in sys.argv else 0)
