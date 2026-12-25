#!/usr/bin/env python3
"""학교알리미 공개 페이지 구조 확인용. 인증키는 쓰지 않는다."""
import os, re, json, urllib.request, urllib.parse
B='https://www.schoolinfo.go.kr'
op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor()); op.addheaders=[('User-Agent','Mozilla/5.0 punddon.com school data')]
os.makedirs('out',exist_ok=True); log={}
def g(name,url,data=None):
    try:
        t=op.open(url,urllib.parse.urlencode(data).encode() if data else None,timeout=60).read()
        open('out/'+name,'wb').write(t); log[name]=len(t); return t.decode('utf-8','replace')
    except Exception as e: log[name]=repr(e)[:200]; return ''
a=g('l2.html',B+'/ng/go/pnnggo_a01_l2.do')
b=g('school.html',B+'/ei/ss/Pneiss_b01_s0.do?SHL_IDF_CD='+os.environ['IDF'])
n=0
for t in (a,b):
    for s in re.findall(r'<script[^>]+src="([^"]+)"',t):
        if 'jquery' in s.lower() or s.startswith('//') : continue
        n+=1; g(f'js{n}.js',urllib.parse.urljoin(B,s)); log[f'js{n}.js']=[log[f'js{n}.js'],s]
json.dump(log,open('out/log.json','w'),indent=1); print(log)
