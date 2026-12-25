#!/usr/bin/env python3
"""미국 SEC 13F 보유내역 수집 — 한국투자공사(KIC)·국민연금(NPS). 최근 12개 분기 + 정정본 표시."""
import requests, json, os, re, time
import xml.etree.ElementTree as ET
OUT = 'out'; os.makedirs(OUT, exist_ok=True)
S = requests.Session(); S.headers['User-Agent'] = 'punddon.com data updater (+https://punddon.com/contact)'
def get(u):
    for i in range(3):
        r = S.get(u, timeout=60); time.sleep(.3)
        if r.ok: return r
        print(r.status_code, u); time.sleep(3)
def find(name):
    r = get('https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&type=13F-HR&owner=include&count=40&output=atom&company=' + name.replace(' ', '+'))
    if not r: return []
    t = r.text
    return re.findall(r'<cik>(\d+)</cik>', t, re.I) + re.findall(r'CIK=(\d{10})', t)
for key, name, must in [('kic', 'korea investment corp', 'korea investment'), ('nps13f', 'national pension service', 'national pension service')]:
    for cik in dict.fromkeys(find(name)):
        r = get(f'https://data.sec.gov/submissions/CIK{int(cik):010d}.json')
        if not r: continue
        j = r.json(); print(cik, j['name'], j.get('addresses', {}).get('business', {}).get('city'))
        if must in j['name'].lower(): break
    else: print('제출자 못 찾음', key); continue
    f = j['filings']['recent']; res = []
    for form, acc, rep, dt in zip(f['form'], f['accessionNumber'], f['reportDate'], f['filingDate']):
        if not form.startswith('13F-HR') or rep < '2023-12-31': continue
        base = f'https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace("-", "")}'
        idx = get(base + '/index.json')
        xmls = [i['name'] for i in idx.json()['directory']['item'] if i['name'].lower().endswith('.xml') and i['name'] != 'primary_doc.xml'] if idx else []
        rows = []; cover = {}
        p = get(base + '/primary_doc.xml')
        if p:
            for k in ('tableValueTotal', 'tableEntryTotal', 'amendmentType'):
                m = re.search(rf'<(?:\w+:)?{k}>([^<]*)', p.text); cover[k] = m[1] if m else None
        for x in xmls:
            root = ET.fromstring(get(f'{base}/{x}').content)
            for it in root.iter():
                if it.tag.split('}')[-1] == 'infoTable':
                    d = {c.tag.split('}')[-1]: (c.text or '').strip() for c in it.iter()}
                    rows.append([d['nameOfIssuer'], d['titleOfClass'], d['cusip'], int(float(d['value'])), int(float(d['sshPrnamt'])), d.get('putCall', '')])
        print(key, form, rep, dt, len(rows), cover)
        res.append(dict(form=form, base=rep, published=dt, accession=acc, cik=cik, cover=cover, rows=rows))
    json.dump(dict(name=j['name'], filings=res), open(f'{OUT}/{key}.json', 'w'), ensure_ascii=False)
