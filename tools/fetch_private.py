#!/usr/bin/env python3
"""학교알리미 OpenAPI -> 전국 사립초 교비회계 세입(28)·교복 단가(73). 키는 환경변수로만 받고 출력하지 않는다."""
import json, os, io
from concurrent.futures import ThreadPoolExecutor
import fetch_schools as f
os.makedirs('out', exist_ok=True)
ST = f.ST
try:
    import openpyxl
    wb = openpyxl.load_workbook(io.BytesIO(f.get('https://www.schoolinfo.go.kr/download/OpenAPI_Output.xlsx')), data_only=True)
    json.dump({w.title: [[c for c in r if c is not None] for r in w.iter_rows(values_only=True) if any(r)] for w in wb if '교복' in w.title or '교비' in w.title or len(wb.sheetnames) < 5}, open('out/fields.json', 'w'), ensure_ascii=False, default=str)
    ST['sheetnames'] = wb.sheetnames
except Exception as e:
    ST['fields'] = type(e).__name__
cs = f.codes()
jobs = []
for g, v in cs.items():
    b = dict(sidoCode=v[0], sggCode=g)
    jobs.append(('basic', dict(b, apiType='0')))
    for y in (2026, 2025, 2024):
        jobs.append((f'bud{y}', dict(b, apiType='28', pbanYr=y, depthNo='10', depthNo2='1')))
        jobs.append((f'set{y}', dict(b, apiType='28', pbanYr=y, depthNo='20', depthNo2='3')))
    for y in (2026, 2025):
        jobs.append((f'uni{y}', dict(b, apiType='73', pbanYr=y)))
with ThreadPoolExecutor(3) as ex:
    res = list(ex.map(lambda j: f.call(**j[1]), jobs))
R = {}
for (k, _), rows in zip(jobs, res):
    R.setdefault(k, []).extend(rows)
priv = {r['SCHUL_CODE'] for k, v in R.items() if k[:3] in ('bud', 'set') for r in v} | {r['SCHUL_CODE'] for r in R.get('basic', []) if '사립' in json.dumps(r, ensure_ascii=False) and r.get('FOND_SC_CODE') == '사립'}
ST['rows'] = {k: len(v) for k, v in R.items()}
ST['private'] = len(priv)
ST['nerr'] = len(ST['errors']); ST['errors'] = ST['errors'][:20]
json.dump({k: [r for r in v if r.get('SCHUL_CODE') in priv] for k, v in R.items()}, open('out/private.json', 'w'), ensure_ascii=False)
json.dump(ST, open('out/status.json', 'w'), ensure_ascii=False, indent=1, default=str)
print({k: ST.get(k) for k in ('rows', 'private', 'nerr')})
