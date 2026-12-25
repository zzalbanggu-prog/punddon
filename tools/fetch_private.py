#!/usr/bin/env python3
"""학교알리미 7-나-1 사립학교 교비회계 예·결산서(세부 과목): 전국 사립초. 공개 화면만 읽고 인증키는 쓰지 않는다."""
import os, re, json, time, html, urllib.request, urllib.parse
U='https://www.schoolinfo.go.kr/ei/pp/Pneipp_b40_s0p.do'
ids=json.load(open(os.path.join(os.path.dirname(__file__),'private_ids.json')))
os.makedirs('out',exist_ok=True); out={}; log=[]
def dec(b):
    try: return b.decode('utf-8')
    except UnicodeDecodeError: return b.decode('cp949','replace')
def tables(t):
    r={}
    for m in re.finditer(r'<table.*?</table>',t,re.S):
        c=re.search(r'<caption[^>]*>(.*?)</caption>',m[0],re.S)
        c=re.sub(r'<[^>]+>|\s+','',c[1]) if c else ''
        rows=[[re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x))).strip() for x in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>',tr,re.S)] for tr in re.findall(r'<tr.*?</tr>',m[0],re.S)]
        r.setdefault(c,[]).append([[x for x in q if x] for q in rows])
    return r
for n,(code,idf,nm) in enumerate(ids):
    o={}
    for y in ('2026','2025'):
        p=dict(GS_HANGMOK_CD='40',GS_HANGMOK_NO='7-나-1',GS_HANGMOK_NM='사립학교 교비회계 예·결산서',GS_BURYU_CD='JG200',JG_BURYU_CD='JG070',JG_HANGMOK_CD='28',JG_GUBUN='1',JG_YEAR2=y,HG_NM=nm,SHL_IDF_CD=idf,GS_TYPE='Y',JG_YEAR=y,SORT='BR',CHOSEN_JG_YEAR=y,PRE_JG_YEAR=y,LOAD_TYPE='single')
        for k in range(3):
            try:
                t=dec(urllib.request.urlopen(urllib.request.Request(U,urllib.parse.urlencode(p).encode(),{'User-Agent':'Mozilla/5.0 punddon.com school data','X-Requested-With':'XMLHttpRequest'}),timeout=60).read()); break
            except Exception as e: t=''; log.append([nm,y,repr(e)[:100]]); time.sleep(4)
        if n==0: open(f'out/sample{y}.html','w').write(t)
        o[y]=dict(basis=sorted(set(re.findall(r'(?:예산|결산)기준\s*:\s*20\d\d학년도',t))),t={k:v for k,v in tables(t).items() if '세입' in k})
        time.sleep(1.2)
    out[code]=dict(n=nm,**o)
json.dump(out,open('out/detail.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(log,open('out/log.json','w'),ensure_ascii=False); print(len(out),len(log))
