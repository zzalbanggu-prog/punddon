#!/usr/bin/env python3
"""학교알리미 OpenAPI -> out/elementary-schools.json (시·군·구별 호출)
인증키는 환경변수 SCHOOLINFO_API_KEY 로만 받는다. 로그에 키나 요청 주소를 남기지 않는다.
초등(schulKndCode=02) 필드: 2026-12-24 학교알리미 API 제공목록에서 확인
  apiType 0  학교기본정보
  apiType 09 학년별·학급별 학생수  COL_C1~6 학급수, COL_S1~6 학생수, 7=특수학급, 8=순회학급, COL_C_SUM, COL_S_SUM
  apiType 10 전·출입  COL_2g1 전입, COL_2g2 전출, STDNT_SUM_2g 그 학년 전체학생수
"""
import io, json, os, re, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
URL = 'https://www.schoolinfo.go.kr/openApi.do'
YEARS = (2026, 2025, 2024)


def num(v):
    m = re.match(r'\s*(-?[\d,]+)', str(v if v is not None else ''))
    return int(m.group(1).replace(',', '')) if m else None


CODES = 'https://www.schoolinfo.go.kr/download/sido_sggCode.xlsx'
KEY = os.environ.get('SCHOOLINFO_API_KEY', '').strip()
ST = {'errors': []}


def clean(t):
    t = str(t)[:200]
    return t.replace(KEY, '***') if KEY else t


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 punddon.com school data'}), timeout=60).read()


def codes():
    import openpyxl
    out = {}
    wb = openpyxl.load_workbook(io.BytesIO(get(CODES)), data_only=True)
    ST['sheets'] = {w.title: [[clean(c) for c in r] for r in w.iter_rows(max_row=4, values_only=True)] for w in wb}
    for w in wb:
        for r in w.iter_rows(values_only=True):
            v = [re.sub(r'\.0$', '', str(c)).strip() for c in r if c is not None]
            g = next((x for x in v if re.fullmatch(r'\d{5}', x)), None) or next((x[:5] for x in v if re.fullmatch(r'\d{10}', x)), None)
            if g and not g.endswith('000'):
                sido = next((x for x in v if re.fullmatch(r'\d{2}', x)), g[:2])
                out[g] = (sido, [x for x in v if not x.isdigit()])
    return out


def call(**p):
    q = dict(p, apiKey=KEY, schulKndCode='02')
    err = ''
    for n in range(4):
        try:
            d = json.loads(get(URL + '?' + urllib.parse.urlencode(q)).decode('utf-8'))
            rows = next((v for v in d.values() if isinstance(v, list)), [])
            if rows:
                return rows
            msg = {k: clean(v) for k, v in d.items() if not isinstance(v, (list, dict))}
            if 'success' in str(msg.get('resultCode', '')).lower():
                return []
            err = json.dumps(msg, ensure_ascii=False)
            break
        except Exception as e:
            err = type(e).__name__
            time.sleep(2 ** n)
    ST['errors'].append([p, err])
    return []


def build(basic, cls, mov):
    out = {}
    for r in basic:
        out[r['SCHUL_CODE']] = dict(n=r.get('SCHUL_NM'), a=r.get('ADRCD_NM'), ac=r.get('ADRCD_CD'), b=r.get('BNHH_YN'))
    for y, rows in cls.items():
        for r in rows:
            o = out.setdefault(r['SCHUL_CODE'], dict(n=r.get('SCHUL_NM'), a=r.get('ADRCD_NM'), ac=r.get('ADRCD_CD')))
            if r.get('PBAN_EXCP_YN') == 'Y':
                continue
            o.setdefault('y', {})[y] = dict(s=[num(r.get(f'COL_S{g}')) for g in range(1, 9)], c=[num(r.get(f'COL_C{g}')) for g in range(1, 9)], S=num(r.get('COL_S_SUM')), C=num(r.get('COL_C_SUM')))
    for y, rows in mov.items():
        for r in rows:
            if r.get('PBAN_EXCP_YN') == 'Y' or r['SCHUL_CODE'] not in out:
                continue
            out[r['SCHUL_CODE']].setdefault('m', {})[y] = {k: [num(r.get(f)) for f in fs] for k, fs in dict(i=[f'COL_2{g}1' for g in range(1, 7)], o=[f'COL_2{g}2' for g in range(1, 7)], t=[f'STDNT_SUM_2{g}' for g in range(1, 7)]).items()}
    return out


def collect():
    if not KEY:
        raise RuntimeError('SCHOOLINFO_API_KEY 없음')
    cs = codes()
    ST['districts'] = len(cs)
    # 대구 수성구로 먼저 한 번만 시험
    for t, y in (('0', None), ('09', 2026), ('10', 2026)):
        rows = call(apiType=t, sidoCode='27', sggCode='27260', **({'pbanYr': y} if y else {}))
        ST['probe' + t] = [len(rows), sorted(rows[0]) if rows else None]
    if not ST['probe09'][0]:
        raise RuntimeError('시험 호출 결과 없음')
    jobs = [(t, y, g, v[0]) for g, v in cs.items() for t, y in [('0', None)] + [(t, y) for t in ('09', '10') for y in YEARS]]
    with ThreadPoolExecutor(3) as ex:
        res = list(ex.map(lambda j: call(apiType=j[0], sidoCode=j[3], sggCode=j[2], **({'pbanYr': j[1]} if j[1] else {})), jobs))
    B, C, M = [], {y: [] for y in YEARS}, {y: [] for y in YEARS}
    for (t, y, g, _), rows in zip(jobs, res):
        (B if t == '0' else (C if t == '09' else M)[y]).extend(rows)
    ST['rows'] = dict(basic=len(B), cls={y: len(C[y]) for y in YEARS}, mov={y: len(M[y]) for y in YEARS})
    ST['empty'] = [g for (t, y, g, _), r in zip(jobs, res) if t == '09' and y == YEARS[0] and not r]
    ST['calls'] = len(jobs)
    d = build(B, C, M)
    ST['schools'] = len(d)
    with open('out/elementary-schools.json', 'w') as f:
        json.dump(dict(src='학교알리미', years=YEARS, schools=d), f, ensure_ascii=False, separators=(',', ':'))


def main():
    os.makedirs('out', exist_ok=True)
    try:
        collect()
    except Exception as e:
        ST['fatal'] = type(e).__name__ + ' ' + clean(e)
    ST['nerr'] = len(ST['errors'])
    ST['errors'] = ST['errors'][:15]
    with open('out/status.json', 'w') as f:
        json.dump(ST, f, ensure_ascii=False, indent=1)
    print({k: ST.get(k) for k in ('districts', 'schools', 'nerr', 'fatal')})


if __name__ == '__main__':
    main()
