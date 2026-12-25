#!/usr/bin/env python3
"""원본(pension-data 브랜치) → public/data/pension/*.json
사용: python3 tools/pension/build_data.py <원본 폴더>
행 형식 [순위, 표시명, 영문명, 평가액, 비중%, 지분율% 또는 보유주식수(13F)]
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
            n = re.sub(r'\s+', ' ', q[2]).strip(); k = ko(n) if g[1] == 'gl' else ''
            rows.append([int(q[1]), k or n, n if k else '', round(num(q[3])), float(q[4]), float(q[5])])
    assert [r[0] for r in rows] == list(range(1, len(rows) + 1)), f'{f}: 순번이 빠짐'
    if g[1] == 'kr':  # 공공데이터포털 CSV와 전 종목 대조
        for c in man:
            if c.startswith('dg_nps_') and c.endswith('.csv') and g[2] + '1231' in man[c]['title']:
                a = {(r[1], r[3], r[4], r[5]) for r in rows}; b = {(re.sub(r'\s+', ' ', r[1]), round(num(r[2])), num(r[3]), num(r[4])) for r in rd(c)[1:]}
                print('  포털 CSV 대조', f, '불일치', len(a ^ b)); assert len(a ^ b) == 0, list(a ^ b)[:5]
    put('nps', g[1], m['base'], m['published'], '억원', 'own', rows, f'국민연금기금운용본부 「{m["title"]}」', 'https://fund.nps.or.kr/impa/edwmpblnt/getOHEF0001M0.do?cat=YEA', '' if g[1] == 'kr' else '평가액 10억 원 미만 종목은 공시에서 생략됐습니다. 지분율이 앞 해보다 갑자기 크게 낮게 적힌 종목(예: 2025년 말 부킹홀딩스 0.03%)이 있어 지분율은 참고만 하세요.')
# 미국 SEC 13F — 분기마다 나오는 국민연금 미국 상장 주식
ETF = {('ISHARES TR', 'CORE S&P500 ETF'): '아이셰어즈 S&P500 ETF(IVV)', ('VANGUARD INDEX FDS', 'S&P 500 ETF SHS'): '뱅가드 S&P500 ETF(VOO)'}
def nm(r):
    if (r[0], r[1].upper()) in ETF: return ETF[r[0], r[1].upper()], f'{r[0]} · {r[1]}'
    k = ko(r[0]); fund = re.search(r'ISHARES|VANGUARD|SPDR|INVESCO|ETF|FRANKLIN TEMP|TRUST|FDS|FUND', r[0].upper()) and r[1].upper() not in ('COM', 'SHS')
    cl = re.search(r'\bCL(?:ASS)? ([ABC])\b', r[1].upper())
    if k.startswith(('구글', '버크셔')) and cl and '주' not in k[-2:]: k += f' {cl[1]}주'
    en = r[0] + (' · ' + r[1] if fund or not k and r[1].upper() not in ('COM', 'SHS', 'COM NEW', 'ORD') else '')
    return (k, en) if k else (en, '')
for key, src in (('nps13f', '국민연금'),):
    j = json.loads((RAW / f'{key}.json').read_text())
    for f in j['filings']:
        if f['form'] != '13F-HR': print('정정 공시 확인 필요', key, f['form'], f['base']); continue
        if f is not j['filings'][0]: continue
        tot = sum(r[3] for r in f['rows']); assert abs(tot - int(f['cover']['tableValueTotal'])) < 1000, f['base']
        rows = [[i + 1, *nm(r), r[3], round(r[3] / tot * 100, 2), r[4]] for i, r in enumerate(sorted(f['rows'], key=lambda r: -r[3]))]
        put(key, 'gl', f['base'], f['published'], 'USD', 'shares', rows, f'미국 SEC 13F 보고서 ({src} 제출)', f'https://www.sec.gov/Archives/edgar/data/{int(f["cik"])}/{f["accession"].replace("-", "")}/{f["accession"]}-index.htm', '미국 증시 상장 주식·ETF만 담긴 신고입니다. 미국 외 나라 주식과 채권·대체투자는 빠져 있습니다.')
# 연도 비교: 이름이 바뀐 종목은 최신 이름으로 잇고, 같은 이름이 여러 줄인 해외 종목은 뺀다
ALIAS = dict(l.split('=') for l in '''삼성엔지니어링=삼성E&A
현대미포조선=HD현대미포
효성첨단소재=HS효성첨단소재
레고켐바이오=리가켐바이오
아프리카TV=SOOP
HSD엔진=한화엔진
롯데정보통신=롯데이노베이트
LS전선아시아=LS에코에너지
STX중공업=HD현대마린엔진
한국콜마홀딩스=콜마홀딩스
코오롱플라스틱=코오롱ENP
세종공업=SJG세종
일성신약=일성아이에스
금호석유=금호석유화학
금호석유우=금호석유화학우
휠라홀딩스=미스토홀딩스
현대엘리베이=현대엘리베이터
한화인더스트리얼솔루션즈=한화비전
아모레G=아모레퍼시픽홀딩스
아모레G우=아모레퍼시픽홀딩스우
DGB금융지주=iM금융지주
나스미디어=KT나스미디어
윈스=윈스테크넷
예스코홀딩스=INVENI
DB금융투자=DB증권
GENERAL ELECTRIC CO=GENERAL ELECTRIC
TE CONNECTIVITY LTD=TE CONNECTIVITY PLC'''.split('\n'))
MINV = {'kr': 1000, 'gl': 5000}; change = {}
for m in ('kr', 'gl'):
    fs = {int(x['base'][:4]): json.loads((OUT / x['file']).read_text()) for x in index['nps'][m]}
    ys = sorted(fs); hist = {}; disp = {}
    for y in ys:
        cnt = {}
        for r in fs[y]['rows']: cnt[r[2] or r[1]] = cnt.get(r[2] or r[1], 0) + 1
        for r in fs[y]['rows']:
            k = r[2] or r[1]
            if cnt[k] > 1: continue
            k = ALIAS.get(k, k); hist.setdefault(k, {})[y] = r[3:6]; disp[k] = [r[1] if not r[2] else r[1], r[2]] if k == (r[2] or r[1]) else disp.get(k, [k, ''])
    (OUT / f'nps-hist-{m}.json').write_text(json.dumps(dict(years=ys, old={a: b for a, b in ALIAS.items() if a in {(r[2] or r[1]) for y in ys for r in fs[y]['rows']}}, rows={k: [v.get(y) for y in ys] for k, v in hist.items()}), ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    for a in ys[:-1]:
        b = ys[-1]; both = [(k, v[a], v[b]) for k, v in hist.items() if a in v and b in v and max(v[a][0], v[b][0]) >= MINV[m]]
        for metric, i in (('w', 1), ('o', 2))[:2 if m == 'kr' else 1]:  # 해외 지분율은 분할 시점 차이로 왜곡된 값이 있어 비교하지 않는다
            rows = [[*disp[k], x[i], z[i], round(z[i] - x[i], 2)] for k, x, z in both]
            up = sorted((r for r in rows if r[4] > 0), key=lambda r: (-r[4], -r[3]))[:20]; dn = sorted((r for r in rows if r[4] < 0), key=lambda r: (r[4], -r[2]))[:20]
            change[f'{m}-{a}-{metric}'] = dict(a=a, b=b, n=len(both), min=MINV[m], up=up, down=dn)
(OUT / 'nps-change.json').write_text(json.dumps(change, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
for k in index:
    for m in index[k]: index[k][m].sort(key=lambda x: x['base'], reverse=True)
(OUT / 'index.json').write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding='utf-8')
# 5% 이상 대량보유 보고(분기 공시 PDF) → 올해 지분 방향, 지난 전략 검증
def nz(s):
    s = re.sub(r'\(주\)?|㈜|주식회사|\(유\)', '', s)
    for a, b in (x.split('=') for x in '에이치디=HD 에이치에스=HS 에이치엘=HL 씨제이=CJ 엘에스=LS 엘지=LG 에스케이=SK 지에스=GS 케이티=KT 케이씨씨=KCC 디비=DB 디엘=DL 비지에프=BGF 엔에이치=NH 비엔케이=BNK 에이치엠엠=HMM 엘엑스=LX 오씨아이=OCI'.split()): s = s.replace(a, b)
    return re.sub(r'[\s.&·,()-]', '', s).lower()
CODE = dict(x.split('=') for x in '''047810=한국항공우주 001450=현대해상 001820=삼화콘덴서 005300=롯데칠성 007340=DN오토모티브 030190=NICE평가정보 035420=NAVER 036570=엔씨소프트 074600=원익QnC 079550=LIG넥스원 085620=미래에셋생명 088350=한화생명 120110=코오롱인더 141080=리가켐바이오 171090=선익시스템 195940=HK이노엔 294870=HDC현대산업개발 395400=SK리츠 015760=한국전력 022100=포스코DX 053690=한미글로벌 181710=NHN 218410=RFHIC 450080=에코프로머티 105560=KB금융 006060=화승인더 025540=한국단자 095340=ISC 240810=원익IPS 361610=SK아이이테크놀로지 035900=JYP~Ent. 052690=한전기술'''.replace('\n', ' ').split())
HK = json.loads((OUT / 'nps-hist-kr.json').read_text()); HR = HK['rows']; idx = {nz(k): k for k in HR}
big = {}; srcs = []; miss = {}
for f, m in sorted(man.items()):
    if not re.match(r'nps_big_\d_\d+\.pdf', f): continue
    t = subprocess.run(['pdftotext', '-layout', str(RAW / f), '-'], capture_output=True, text=True, check=True).stdout; nos = []
    for l in t.split('\n'):
        if not re.search(r'\d{4}-\d\d-\d\d', l): continue
        q = re.match(r'\s*(\d+)\s+([0-9A-Z]{6})\s+(.+?)\s+(\d{4}-\d\d-\d\d)\s+([\d.]+)\s*$', l); assert q, f'{f}: 못 읽은 줄 {l}'
        nos.append(int(q[1])); k = CODE.get(q[2], '').replace('~', ' ') or idx.get(nz(q[3]))
        if k in HR: big.setdefault(k, []).append([q[4], float(q[5]), q[2]])
        else: miss[q[2]] = q[3]
    assert nos == list(range(1, len(nos) + 1)), f'{f}: 순번이 빠짐'
    srcs.append(dict(title=m['title'], published=m['published'], n=len(nos)))
print('대량보유', [(s['title'], s['n']) for s in srcs], '연결', len(big), '연말 공시에 없는 회사', miss)
cs = {}
for k, v in big.items():
    assert len({x[2] for x in v}) == 1, k; assert cs.setdefault(v[0][2], k) == k, (k, v[0][2])
Y = HK['years'][-1]; ok = {k: v for k, v in HR.items() if all(v) and min(x[2] for x in v) >= 1 and v[1][0] >= 500}
def med(ks): x = sorted(((HR[k][2][0] / HR[k][2][2]) / (HR[k][1][0] / HR[k][1][2]) - 1) * 100 for k in ks); n = len(x); return [n, round((x[(n - 1) // 2] + x[n // 2]) / 2, 1)]
g = {k: round(v[1][2] - v[0][2], 2) for k, v in ok.items()}
test = dict(all=med(ok), up=med(k for k in g if g[k] >= .5), flat=med(k for k in g if abs(g[k]) < .5), down=med(k for k in g if g[k] <= -.5))
gone = sorted(k for k, v in big.items() if max(v)[1] == 0)  # 합병 등으로 0%가 된 종목은 추리기에서 제외
(OUT / 'nps-big.json').write_text(json.dumps(dict(year=Y + 1, sources=srcs, last=max(x[0] for v in big.values() for x in v), test=test, gone=gone, rows={k: [x[:2] for x in sorted(v)] for k, v in big.items()}), ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print('검증', test, '제외', gone)
