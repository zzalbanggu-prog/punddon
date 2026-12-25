#!/usr/bin/env python3
"""국민연금 주식 보유 공시 원본 수집 (GitHub Actions에서 실행, 결과는 pension-data 브랜치에만 저장)
 - 기금운용본부 연간공시 게시판의 '국내주식/해외주식 종목별 투자 현황' 최근 3개 연도 PDF
 - 같은 게시판 분기 공시의 5% 이상 대량보유 보고내역 최근 4개 분기
 - 공공데이터포털 국내주식 CSV(대조용), 대량보유 보고내역 CSV
"""
import requests, os, re, json, time, html
YEARS = 3
OUT = 'out'; os.makedirs(OUT, exist_ok=True)
S = requests.Session()
S.headers['User-Agent'] = 'Mozilla/5.0 (compatible; punddon.com data updater; +https://punddon.com/contact)'
manifest = []
def req(m, u, **k):
    for i in range(3):
        try:
            r = S.request(m, u, timeout=90, **k); r.raise_for_status(); time.sleep(.7); return r
        except Exception as e:
            err = e; time.sleep(5)
    print('실패', u, repr(err)[:200]); return None
def save(name, data, **meta):
    open(f'{OUT}/{name}', 'wb').write(data)
    manifest.append(dict(file=name, bytes=len(data), **meta)); print('저장', name, len(data), meta)

# 1) 기금운용본부
N = 'https://fund.nps.or.kr'
found = {}
for p in range(1, 13):
    r = req('GET', f'{N}/impa/edwmpblnt/getOHEF0001M0.do?cat=YEA&pageIndex={p}')
    if not r: break
    for sn, title in re.findall(r"fnc_goBbsDetail\('(\d+)'\);\">([^<]*)", r.text):
        m = re.search(r'(국내|해외)주식 종목별 투자 ?현황\s*\((\d{4})년', title)
        if m: found.setdefault((m[1], int(m[2])), (sn, title.strip()))
    if all(sum(k[0] == d for k in found) >= YEARS for d in ('국내', '해외')): break
print('국민연금 목록', found)
for (dom, y), (sn, title) in sorted(found.items()):
    r = req('POST', f'{N}/impa/edwmpblnt/getOHEF0006M0.do', data={'tmpltdataSn': sn, 'cat': 'YEA', 'pageIndex': '1'})
    if not r: continue
    d = re.search(r'\d{4}/\d{2}/\d{2}', r.text[r.text.find('등록일'):])
    for fid, fsn in re.findall(r"fncAtchFileDownload\('([^']+)', *'(\d+)'\)", r.text):
        f = req('GET', f'{N}/fileDown.do?atchFileId={fid}&atchFileSn={fsn}')
        if f:
            ext = 'pdf' if f.content[:4] == b'%PDF' else 'xlsx' if f.content[:2] == b'PK' else 'bin'
            save(f'nps_{"kr" if dom=="국내" else "gl"}_{y}_{fsn}.{ext}', f.content, title=title, base=f'{y}-12-31', published=d[0].replace('/', '-') if d else None, post=sn)

# 1-2) 분기 공시: 5% 이상 대량보유 보고내역 최근 4개 분기 (포털보다 석 달쯤 빠르다)
big = []
for cat in ('QUA', 'NON', 'MON'):
    for p in range(1, 41):
        r = req('GET', f'{N}/impa/edwmpblnt/getOHEF0001M0.do?cat={cat}&pageIndex={p}')
        l = re.findall(r"fnc_goBbsDetail\('(\d+)'\);\">([^<]*)", r.text) if r else []
        big += [(cat, sn, t.strip()) for sn, t in l if '대량보유' in t]
        if not l or len(big) >= 4: break
    if big: break
print('대량보유 목록', big)
for i, (cat, sn, title) in enumerate(big[:4]):
    r = req('POST', f'{N}/impa/edwmpblnt/getOHEF0006M0.do', data={'tmpltdataSn': sn, 'cat': cat, 'pageIndex': '1'})
    if not r: continue
    d = re.search(r'\d{4}/\d{2}/\d{2}', r.text[r.text.find('등록일'):])
    for fid, fsn in re.findall(r"fncAtchFileDownload\('([^']+)', *'(\d+)'\)", r.text):
        f = req('GET', f'{N}/fileDown.do?atchFileId={fid}&atchFileSn={fsn}')
        if f:
            ext = 'pdf' if f.content[:4] == b'%PDF' else 'xlsx' if f.content[:2] == b'PK' else 'bin'
            save(f'nps_big_{i}_{fsn}.{ext}', f.content, title=title, published=d[0].replace('/', '-') if d else None, post=sn)

# 2) 공공데이터포털
D = 'https://www.data.go.kr'
for key, pk in [('nps', '3070507'), ('nps5pct', '15106890')]:
    r = req('GET', f'{D}/data/{pk}/fileData.do')
    if not r: continue
    dpk = re.search(r'name="publicDataDetailPk" value="([^"]+)"', r.text)[1]
    title = html.unescape(re.search(r'<title>([^|<]*)', r.text)[1]).strip()
    h = req('POST', f'{D}/tcs/dss/selectHistAndCsvData.do', data={'publicDataPk': pk, 'publicDataDetailPk': dpk})
    ht = h.text if h else ''
    if h: save(f'dg_{key}_hist.html', h.content, title='과거 목록')
    items = [(dpk, title)]
    for u, t in re.findall(r'data-public-pk="(uddi:[^"]+)"[^>]*>\s*([^<]+?)\s*<', ht):
        if u != dpk and u not in [i[0] for i in items]: items.append((u, html.unescape(t)))
    for i, (u, t) in enumerate(items[:4]):
        j = req('GET', f'{D}/tcs/dss/selectFileDataDownload.do', params={'publicDataPk': pk, 'publicDataDetailPk': u, 'publicDataTyCode': 'PR0051'})
        try: j = j.json()
        except Exception: print('응답 이상', key, t); continue
        if not j.get('status'): print('없음', key, t, str(j)[:200]); continue
        info = j.get('dataSetFileDetailInfo') or {}
        f = req('GET', f'{D}/cmm/cmm/fileDownload.do', params={'atchFileId': j['atchFileId'], 'fileDetailSn': j['fileDetailSn'], 'dataNm': info.get('dataNm', '')})
        if f and f.content: save(f'dg_{key}_{i}.csv', f.content, title=t, uddi=u, dataNm=info.get('dataNm'), registered=info.get('registDt') or info.get('frstRegistDt'), updated=info.get('updtDt'))

json.dump(dict(fetched=time.strftime('%Y-%m-%d'), files=manifest), open(f'{OUT}/manifest.json', 'w'), ensure_ascii=False, indent=1)
