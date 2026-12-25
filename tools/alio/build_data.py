"""알리오 엑셀 → public/data/public-salary.json  사용: python3 -I tools/alio/build_data.py <엑셀 폴더>"""
import json, re, sys, warnings, openpyxl
from pathlib import Path
warnings.simplefilter('ignore')
SRC = Path(sys.argv[1]); PUB = Path(__file__).resolve().parents[2] / 'public'
YEARS = ['2021년', '2022년', '2023년', '2024년', '2025년']; PARTS = ['기본급', '고정수당', '실적수당', '급여성 복리후생비', '성과상여금', '기타']
def rows(f, sheet):
    r = list(openpyxl.load_workbook(SRC / f, data_only=True)[sheet].iter_rows(values_only=True)); h = r[1]
    return [dict(zip(h, x)) for x in r[2:] if x[0]]
val = lambda r: [int(r[y]) if r[y] else None for y in YEARS]   # 0·빈칸 = 미공시 (2026년 예산 열은 쓰지 않음)
def short(n):
    n = re.sub(r'^\((재|사|주|유)\)\s*|\((재|사|주|유)\)$|^재단법인\s+|^주식회사\s+|^사단법인\s+|주식회사$', '', n).strip()
    return n
O = {}
for r in rows('pay.xlsx', '1. 직원평균보수'):
    if r['구분'] != '정규직(일반정규직)': continue
    o = O.setdefault(r['기관명'], {'t': r['기관유형'], 'm': r['주무부처'], 'p': r['상위기관'], 'c': {}, 's': [None] * 5, 'sb': 0, 'h': None, 'y': None, 'n': None})
    k = r['항목']
    if k == '1인당 평균보수액': o['a'] = val(r)
    elif k in PARTS: o['c'][k] = int(r['2025년'] or 0)
    elif k == '평균근속연수(개월)': o['y'] = int(r['2025년'] or 0) or None
for r in rows('pay.xlsx', '2. 신입사원초임'):
    o = O[r['기관명']]
    if r['항목'] == '합계': o['s'] = val(r)
    elif r['항목'] == '성과상여금': o['sb'] = int(r['2025년'] or 0)
for r in rows('staff.xlsx', '1. 임직원 수'):
    if r['항목'] == '정규직-일반정규직-현원-계' and r['기관명'] in O: O[r['기관명']]['n'] = round(r['2025년'] or 0) or None
T = ['공기업', '준정부기관', '기타공공기관']
out = []
for n, o in O.items():
    t = next(i for i, x in enumerate(T) if o['t'].startswith(x)); sub = re.search(r'\((.*)\)', o['t'])
    out.append([short(n), t, sub[1] if sub else '', o['m'], short(o['p']) if o['p'] else '', o['a'], o['s'], [o['c'][k] for k in PARTS], o['sb'], o['y'], o['n']])
out.sort(key=lambda x: (-(x[5][4] or 0), x[0]))
assert len({x[0] for x in out}) == len(out) == 355
(PUB / 'data/public-salary.json').write_text(json.dumps({'base': '2025-12-31', 'got': '2026-12-25', 'unit': '천원', 'rows': out}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print(len(out), (PUB / 'data/public-salary.json').stat().st_size)
