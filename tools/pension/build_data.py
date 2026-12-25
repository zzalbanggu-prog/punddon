#!/usr/bin/env python3
"""원본(pension-data 브랜치) → public/data/pension/*.json
사용: python3 tools/pension/build_data.py <원본 폴더>
행 형식 [순위, 표시명, 영문명, 평가액, 비중%, 지분율% 또는 보유주식수(KIC·13F), 비공개면 null]
"""
import sys, re, csv, json, subprocess, io
from pathlib import Path
from names import ko
RAW = Path(sys.argv[1]); OUT = Path(__file__).resolve().parents[2] / 'public/data/pension'; OUT.mkdir(parents=True, exist_ok=True)
man = {f['file']: f for f in json.loads((RAW / 'manifest.json').read_text())['files']}
index = {}
def put(key, market, base, pub, unit, third, rows, src, srcurl, note=''):
    name = f'{key}-{market}-{base[:7] if third == "shares" else base[:4]}.json'
    d = dict(agency=key, market=market, base=base, published=pub, unit=unit, third=third, n=len(rows), total=sum(r[3] for r in rows), source=src, url=srcurl, note=note, rows=rows)
    (OUT / name).write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    index.setdefault(key, {}).setdefault(market, []).append({k: d[k] for k in ('base', 'published', 'unit', 'third', 'n', 'total', 'source', 'url', 'note')} | {'file': name})
    print(name, len(rows), d['total'])
def rd(f):
    b = (RAW / f).read_bytes()
    try: t = b.decode('utf-8-sig')
    except UnicodeDecodeError: t = b.decode('cp949')
    return [[c.strip() for c in r] for r in csv.reader(io.StringIO(t)) if any(r)]
num = lambda s: float(s.replace(',', ''))
# 국민연금 PDF
for f, m in sorted(man.items(), reverse=True):
    g = re.match(r'nps_(kr|gl)_(\d{4})_\d+\.pdf', f)
    if not g: continue
    t = subprocess.run(['pdftotext', '-layout', str(RAW / f), '-'], capture_output=True, text=True, check=True).stdout
    rows = []
    for l in t.split('\n'):
        q = re.match(r'^\s*(\d+)\s+(.+?)\s+([\d,]+(?:\.\d+)?)\s+([\d.]+)%\s+([\d.]+)%\s*$', l)
        if q:
            n = q[2].strip(); k = ko(n) if g[1] == 'gl' else ''
            rows.append([int(q[1]), k or n, n if k else '', round(num(q[3])), float(q[4]), float(q[5])])
    assert [r[0] for r in rows] == list(range(1, len(rows) + 1)), f'{f}: 순번이 빠짐'
    if g[1] == 'kr':  # 공공데이터포털 CSV와 전 종목 대조
        for c in man:
            if c.startswith('dg_nps_') and c.endswith('.csv') and g[2] + '1231' in man[c]['title']:
                a = {(r[1], r[3], r[4], r[5]) for r in rows}; b = {(r[1], round(num(r[2])), num(r[3]), num(r[4])) for r in rd(c)[1:]}
                print('  포털 CSV 대조', f, '불일치', len(a ^ b)); assert len(a ^ b) == 0, list(a ^ b)[:5]
    put('nps', g[1], m['base'], m['published'], '억원', 'own', rows, f'국민연금기금운용본부 「{m["title"]}」', 'https://fund.nps.or.kr/impa/edwmpblnt/getOHEF0001M0.do?cat=YEA')
# 공무원연금·사학연금 (공공데이터포털)
FIX = {'하이닉스': 'SK하이닉스'}
def dg(key, pk, org, years, notes):
    for f, m in man.items():
        g = re.match(rf'dg_{key}_\d+\.csv', f); y = re.search(r'_(\d{4})1231', m['title'] or '')
        if not g or not y or int(y[1]) not in years: continue
        r0, *rs = rd(f); hv = next(i for i, h in enumerate(r0) if '평가' in h and '억' in h); hw = next(i for i, h in enumerate(r0) if '비중' in h or '투자비율' in h)
        ho = next((i for i, h in enumerate(r0) if h.startswith('지분율')), None)
        rows = [[int(r[0]), FIX.get(re.sub(r'\(거\)$', '', r[1]), re.sub(r'\(거\)$', '', r[1])), '', round(num(r[hv])), num(r[hw]), num(r[ho]) if ho else None] for r in rs]
        # 같은 이름으로 파일을 갈아 끼운 경우 등록일이 기준일보다 앞서므로 수정일을 공개일로 쓴다
        reg, up = m['registered'][:10], m['updated'][:10]; base = f'{y[1]}-12-31'
        put(key, 'kr', base, reg if reg > base else up, '억원', 'own', rows, f'공공데이터포털 「{org}_국내 주식 투자 정보」', f'https://www.data.go.kr/data/{pk}/fileData.do', notes.get(int(y[1]), ''))
dg('geps', '15049692', '공무원연금공단', (2023, 2024, 2025), {
    2025: '평가액 상위 10개만 공개됐고 국내 주식 ETF는 빠져 있습니다. 2025년 자료에는 지분율이 없습니다.', 2024: '평가액 상위 5개만 공개됐고 국내 주식 ETF는 빠져 있습니다.',
    2023: '평가액 상위 5개만 공개됐습니다. 이 해 비중(삼성전자 31.94%)은 다른 해와 계산 기준이 달라 보여 그대로 비교하지 않는 게 좋습니다.'})
dg('tp', '15045826', '사립학교교직원연금공단', (2022, 2024, 2025), {
    2025: '국내주식 직접운용 상위 5개만 공개됐습니다. 지분율은 공개되지 않았고, 비중은 평가액과 비율이 맞지 않는 칸이 있지만 공시 원문 그대로 옮겼습니다.', 2024: '국내주식 직접운용 상위 5개만 공개됐습니다. 지분율은 공개되지 않았습니다.', 2022: '국내주식 상위 5개만 공개됐습니다. 2023년 말 파일은 공공데이터포털에 없어 2022년 말 자료를 대신 싣습니다.'})
# 13F (KIC: 화면용, 국민연금 13F: 2단계 비교용)
ETF = {('ISHARES TR', 'CORE S&P500 ETF'): '아이셰어즈 S&P500 ETF(IVV)', ('VANGUARD INDEX FDS', 'S&P 500 ETF SHS'): '뱅가드 S&P500 ETF(VOO)'}
def nm(r):
    if (r[0], r[1].upper()) in ETF: return ETF[r[0], r[1].upper()], f'{r[0]} · {r[1]}'
    k = ko(r[0]); fund = re.search(r'ISHARES|VANGUARD|SPDR|INVESCO|ETF|FRANKLIN TEMP|TRUST|FDS|FUND', r[0].upper()) and r[1].upper() not in ('COM', 'SHS')
    cl = re.search(r'\bCL(?:ASS)? ([ABC])\b', r[1].upper())
    if k.startswith(('구글', '버크셔')) and cl and '주' not in k[-2:]: k += f' {cl[1]}주'
    en = r[0] + (' · ' + r[1] if fund or not k and r[1].upper() not in ('COM', 'SHS', 'COM NEW', 'ORD') else '')
    return (k, en) if k else (en, '')
for key, src in (('kic', '한국투자공사(KIC)'), ('nps13f', '국민연금')):
    j = json.loads((RAW / f'{key}.json').read_text())
    for f in j['filings']:
        if f['form'] != '13F-HR': print('정정 공시 확인 필요', key, f['form'], f['base']); continue
        if not (f is j['filings'][0] or f['base'].endswith('12-31')): continue
        tot = sum(r[3] for r in f['rows']); assert abs(tot - int(f['cover']['tableValueTotal'])) < 1000, f['base']
        rows = [[i + 1, *nm(r), r[3], round(r[3] / tot * 100, 2), r[4]] for i, r in enumerate(sorted(f['rows'], key=lambda r: -r[3]))]
        put(key, 'gl', f['base'], f['published'], 'USD', 'shares', rows, f'미국 SEC 13F 보고서 ({src} 제출)', f'https://www.sec.gov/Archives/edgar/data/{int(f["cik"])}/{f["accession"].replace("-", "")}/{f["accession"]}-index.htm', '미국 증시 상장 주식·ETF만 담긴 신고입니다. 미국 외 나라 주식과 채권·대체투자는 빠져 있습니다.')
for k in index:
    for m in index[k]: index[k][m].sort(key=lambda x: x['base'], reverse=True)
(OUT / 'index.json').write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding='utf-8')
