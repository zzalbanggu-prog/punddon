"""데이터 리포트(/report, 글 6편) 생성기.  사용: python3 tools/report/build.py
본문 숫자는 전부 public/data 와 사이트에 실린 판매량·배기량·판매가에서 계산한다. 데이터가 바뀌면 다시 돌리고, assert 가 걸리면 문장을 고친다."""
import json, re, html
from pathlib import Path
PUB = Path(__file__).resolve().parents[2] / 'public'
rd = lambda f: (PUB / f).read_text(encoding='utf-8')
DATE, KDATE = '2026-12-27', '2026년 12월 27일'
base = rd('public-salary.html')
PDH = ''.join(re.findall(r'<style>(?:\.pdh\{|\.pdh-logo \.lp).*?</style>', base, re.S)); assert PDH.count('<style>') == 2
HEAD = re.search(r'<div class="pdh" role="banner">.*?</nav></div></div>', base, re.S)[0]
if '/report"' not in HEAD: HEAD = HEAD.replace('<a href="/about">소개</a>', '<a href="/report">리포트</a><a href="/about">소개</a>')
CSS = '''<style>:root{color-scheme:light;--ink:#141a26;--mute:#5d6677;--line:#dfe5f0;--blue:#2F63B8;--blue2:#e8f0fe}*{box-sizing:border-box;min-width:0}body{margin:0;background:#fff;color:var(--ink);font:17px/1.8 "Pretendard Variable",Pretendard,"Noto Sans KR",system-ui,sans-serif;overflow-x:clip;padding-bottom:76px;word-break:keep-all;overflow-wrap:break-word}.rp{max-width:760px;margin:0 auto;padding:28px 18px 20px}.crumb{font-size:14px;color:var(--mute);margin:0 0 10px}.crumb a{color:var(--blue);text-decoration:none;font-weight:700}h1{font-size:clamp(27px,5vw,38px);line-height:1.25;letter-spacing:-1.2px;margin:0 0 10px;text-wrap:balance}.by{font-size:14px;color:var(--mute);margin:0 0 22px}h2{font-size:22px;line-height:1.35;letter-spacing:-.7px;margin:38px 0 10px}p{margin:0 0 14px}.key{border:2px solid var(--blue);border-radius:16px;padding:18px 20px;margin:0 0 24px}.key b.t{display:block;color:var(--blue);font-size:15px;margin-bottom:6px}.key ol{margin:0;padding-left:20px}.key li{margin:0 0 6px;line-height:1.6}.key li:last-child{margin:0}table{width:100%;border-collapse:collapse;margin:14px 0 6px;font-size:clamp(13.5px,4vw,15px);line-height:1.45;font-variant-numeric:tabular-nums}th{font-size:13px;color:var(--mute);font-weight:600;text-align:right;border-bottom:2px solid var(--ink);padding:8px 0 8px 8px;vertical-align:bottom}td{text-align:right;border-top:1px solid var(--line);padding:10px 0 10px 8px}th:first-child,td:first-child{text-align:left;padding-left:0}td:first-child{font-weight:700}td small{display:block;font-weight:400;color:var(--mute);font-size:13px}td.hi{color:var(--blue);font-weight:800;white-space:nowrap}.cap{font-size:14px;color:var(--mute);line-height:1.6;margin:0 0 20px}.bars{margin:16px 0 6px}.bars div{display:grid;grid-template-columns:minmax(0,7.4em) minmax(0,1fr) 5.4em;gap:10px;align-items:center;font-size:15px;line-height:1.35;margin-bottom:9px}.bars i{display:block;height:20px;border-radius:5px;background:#9db8e2}.bars .hi i{background:var(--blue)}.bars b{text-align:right;font-variant-numeric:tabular-nums}.go{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:56px;margin:22px 0;padding:14px 18px;border-radius:14px;background:var(--blue);color:#fff;text-decoration:none;font-weight:800;line-height:1.4}.go:hover{background:#26509A}.go small{display:block;font-weight:500;font-size:14px}.go em{font-style:normal;font-size:20px}.src{border-top:2px solid var(--ink);margin-top:36px;padding-top:14px;font-size:15px;line-height:1.65}.src h2{font-size:18px;margin:0 0 8px}.src ul{margin:0 0 10px;padding-left:18px}.src p{color:var(--mute);font-size:14px}.more a,.lst a{display:block;border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin-bottom:12px;color:var(--ink);text-decoration:none;line-height:1.5}.more a:hover,.lst a:hover{border-color:var(--blue)}.more small,.lst small{display:block;color:var(--mute);font-size:14px}.lst b{display:block;font-size:19px;letter-spacing:-.5px;line-height:1.4;margin:2px 0 6px}.lst .n{color:var(--blue);font-weight:800;font-size:14px}.lst p{margin:0;font-size:16px;line-height:1.65}.rp p a{color:var(--blue);font-weight:700}a:focus-visible{outline:3px solid #8fb0e6;outline-offset:2px}footer{color:var(--mute);font-size:13px;text-align:center;padding:28px 16px 40px;line-height:1.7}footer a{color:var(--blue)}.pg-fl{margin-bottom:10px;font-size:14px}.pg-fl a{text-decoration:none;font-weight:500}.dock{position:fixed;left:0;right:0;bottom:0;z-index:9;display:flex;justify-content:center;padding:10px 16px calc(10px + env(safe-area-inset-bottom));background:var(--blue)}.dock a{display:flex;align-items:center;justify-content:space-between;gap:12px;width:100%;max-width:640px;min-height:44px;color:#fff;text-decoration:none;font-size:15px}.dock b{flex:none;background:#fff;color:var(--blue);border-radius:99px;padding:8px 16px;font-size:14px;white-space:nowrap}.dock .dx{flex:none;display:grid;place-items:center;width:44px;height:44px;margin-left:4px;border:0;border-radius:50%;background:transparent;color:#fff;cursor:pointer}.dock .dx svg{width:20px;height:20px}.dk-off .dock{display:none}</style>'''
FOOT = '''<footer><nav class="pg-fl"><a href="/report">리포트</a> · <a href="/about">사이트 소개</a> · <a href="/privacy">개인정보처리방침</a> · <a href="/contact">문의하기</a></nav>%s<br>© 푼돈투자자의 돈계산기 · <a href="https://blog.naver.com/punddon" target="_blank" rel="noopener">blog.naver.com/punddon</a></footer> <div class="dock"><a href="https://blog.naver.com/punddon" target="_blank" rel="noopener"><span>푼돈으로 모으는 이야기가 궁금하다면</span><b>블로그 보기 →</b></a></div> <script src="/dock.js?v=3" defer></script><script src="/pwa.js" defer></script></body></html>'''
def page(path, title, desc, body, foot, h1):
    assert len(desc) <= 100, (path, len(desc)); assert len(title) <= 60, title
    url = 'https://punddon.com/' + path; og = f'https://punddon.com/og/{path.replace("/", "-")}.png'
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage' if path == 'report' else 'Article', 'headline': h1, 'name': h1, 'description': desc, 'url': url, 'mainEntityOfPage': url, 'image': og, 'inLanguage': 'ko',
          'datePublished': DATE, 'dateModified': DATE, 'author': {'@type': 'Person', 'name': '푼돈투자자', 'url': 'https://punddon.com/about'}, 'publisher': {'@type': 'Organization', 'name': '푼돈투자자의 돈계산기', 'url': 'https://punddon.com/'}}
    s = f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="google-adsense-account" content="ca-pub-5882472607745462"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}"><meta property="og:type" content="{'website' if path == 'report' else 'article'}"><meta property="og:site_name" content="푼돈투자자의 돈계산기"><meta property="og:locale" content="ko_KR"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{og}"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/manifest.json"><meta name="theme-color" content="#2F63B8"><link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">{CSS}{PDH}<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><script src="/ga.js?v=2" async></script></head><body> {HEAD} <main class="rp">{body}</main> {FOOT % foot}'''
    (PUB / (path + '.html')).parent.mkdir(exist_ok=True); (PUB / (path + '.html')).write_text(s, encoding='utf-8')
    art = re.sub(r'<table.*?</table>|<section class="src".*|<p class="(?:crumb|by|cap)">.*?</p>|<a class="go".*?</a>|<div class="bars".*?</div></div>', '', body, flags=re.S)
    print(path, '본문', len(re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', '', art))).strip()), '자 · 표 포함', len(re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', body.split('<section class="src"')[0]))).strip()))
go = lambda u, a, b: f'<a class="go" href="{u}"><span>{a}<small>{b}</small></span><em>→</em></a>'
key = lambda *x: '<div class="key"><b class="t">핵심 요약</b><ol>' + ''.join(f'<li>{i}</li>' for i in x) + '</ol></div>'
def table(h, rows, hi=None): return '<table><thead><tr>' + ''.join(f'<th>{x}</th>' for x in h) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td{" class=hi" if i == hi else ""}>{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows) + '</tbody></table>'
def bars(rows, fmt, hi): m = max(v for _, v in rows); return '<div class="bars">' + ''.join(f'<div{" class=hi" if i in hi else ""}><span>{n}</span><i style="width:{v / m * 100:.1f}%"></i><b>{fmt(v)}</b></div>' for i, (n, v) in enumerate(rows)) + '</div>'
top = lambda h1: f'<p class="crumb"><a href="/report">데이터 리포트</a></p><h1>{h1}</h1><p class="by">푼돈투자자 · {KDATE}</p>'
L = {}
ART = {'nps': ('report/nps-3yr-changes', '국민연금 비중 3년 변화, 늘어난 종목과 더 산 종목은 달랐다'), 'pay': ('report/public-salary-gap', '공공기관 평균연봉과 초봉, 순위가 이렇게 뒤집힙니다'), 'car': ('report/car-sales-tax-cost', '많이 팔린 차 11종, 5년 세금은 얼마나 차이 날까'),
 'six': ('report/grade6-transfer', '초등학생 많은 동네와 6학년이 전학 오는 동네는 달랐다'), 'one': ('report/first-grade-change', '초등 1학년 15% 줄어든 2년, 거꾸로 늘어난 동네 7곳'), 'rise': ('report/public-salary-growth', '공공기관 연봉 4년 변화, 물가를 이긴 공기업은 30곳 중 4곳')}
more = lambda k: '<h2>다른 리포트</h2><div class="more">' + ''.join(f'<a href="/{p}"><b>{t}</b></a>' for x, (p, t) in ART.items() if x != k) + '</div>'
src = lambda li, note: f'<section class="src"><h2>데이터 출처와 기준일</h2><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul><p>{note}</p></section>'

# ── 1. 국민연금 ─────────────────────────────────────────
H = json.loads(rd('data/pension/nps-hist-kr.json'))['rows']; G = json.loads(rd('data/pension/nps-hist-gl.json'))['rows']
T = {y: json.loads(rd(f'data/pension/nps-kr-{y}.json')) for y in (2023, 2024, 2025)}
Q = {n: (v[0], v[1], v[2]) for n, v in H.items() if v[0] and v[2] and max(v[0][0], v[2][0]) >= 1000 and None not in (v[0][2], v[2][2])}
own = lambda n: round(Q[n][2][2] - Q[n][0][2], 2); wt = lambda n: round(Q[n][2][1] - Q[n][0][1], 2)
up = [n for n in Q if wt(n) > 0]; dn = [n for n in Q if wt(n) < 0]
upo = sum(own(n) >= .5 for n in up); upn = len(up) - upo; dno = sum(own(n) >= .5 for n in dn)
assert (len(Q), len(up), len(dn), upo, dno) == (206, 73, 128, 44, 45)
p2 = lambda v: f'{v:.2f}%'; sg = lambda v: f'{v:+.2f}'.replace('-', '−'); jo = lambda v: f'{v / 10000:.1f}조'
SH = {'한화에어로스페이스': '한화에어로<wbr>스페이스', 'HD현대일렉트릭': 'HD현대<wbr>일렉트릭', 'LG에너지솔루션': 'LG에너지<wbr>솔루션', 'POSCO홀딩스': 'POSCO<wbr>홀딩스', 'HD현대중공업': 'HD현대<wbr>중공업'}
def nr(n): a, _, d = Q[n]; return [SH.get(n, n), f'{p2(a[1])} → {p2(d[1])}', f'{p2(a[2])} → {p2(d[2])}', sg(own(n))]
two = {y: round(T[y]['rows'][0][4] + T[y]['rows'][1][4], 2) for y in T}
assert all(T[y]['rows'][0][1] == '삼성전자' and T[y]['rows'][1][1] == 'SK하이닉스' for y in T)
hy, ss, lc, po, le, he, lig, hc = (Q[x] for x in ['SK하이닉스', '삼성전자', 'LG화학', 'POSCO홀딩스', 'LG에너지솔루션', 'HD현대일렉트릭', 'LIG넥스원', 'HD현대중공업'])
nv, ap = G['NVIDIA CORP'], G['APPLE INC']; cj, sdi = Q['CJ제일제당'], Q['삼성SDI']
assert own('SK하이닉스') < 0 and own('삼성전자') > 0 > wt('삼성전자') and T[2025]['total'] / T[2023]['total'] > ss[2][0] / ss[0][0]
B = top(ART['nps'][1]) + key(
  f'SK하이닉스 비중은 2년 만에 {p2(hy[0][1])}에서 {p2(hy[2][1])}로 뛰었지만, 지분율은 {p2(hy[0][2])}에서 {p2(hy[2][2])}로 오히려 조금 줄었습니다.',
  f'비중이 늘어난 {len(up)}개 종목 가운데 지분율까지 0.5%p 이상 오른 곳은 {upo}개뿐입니다.',
  f'반대로 비중이 줄어든 {len(dn)}개 중 {dno}개는 지분율이 0.5%p 이상 올랐습니다. LG화학과 POSCO홀딩스가 그렇습니다.') + f'''
<p>비중만 보면 국민연금이 SK하이닉스를 잔뜩 사들인 것 같습니다. 그런데 공시에 같이 적힌 지분율을 옆에 놓으면 얘기가 달라집니다. 2023년 말과 2025년 말 공시에 모두 있고 평가액이 한 번이라도 1,000억원을 넘은 국내 주식 {len(Q)}개를 비교했습니다.</p>
<h2>비중 1등 상승 종목은 더 산 종목이 아니었습니다</h2>
<p>비중은 국민연금 국내 주식 전체에서 그 종목이 차지하는 몫입니다. 주가가 오르면 가만히 있어도 커집니다. 지분율은 그 회사 주식 중 국민연금이 가진 몫이라 주가의 영향을 받지 않습니다. SK하이닉스 평가액은 {jo(hy[0][0])}원에서 {jo(hy[2][0])}원으로 {hy[2][0] / hy[0][0]:.1f}배가 됐는데 지분율은 제자리였으니, 늘어난 몫은 거의 다 주가가 만든 셈입니다.</p>
''' + table(['비중이 늘어난 종목', '비중', '지분율', '지분율 변화'], [nr(n) for n in ['SK하이닉스', 'SK스퀘어', 'HD현대중공업', '한화에어로스페이스', 'HD현대일렉트릭']], 3) + f'''<p class="cap">2023년 말 → 2025년 말. 지분율 변화 단위는 %p.</p>
<p>HD현대일렉트릭은 더 극적입니다. 비중은 세 배 넘게 커졌는데 지분율은 {p2(he[0][2])}에서 {p2(he[2][2])}로 내려왔습니다. LIG넥스원도 비중은 조금 늘었지만 지분율은 {p2(lig[0][2])}에서 {p2(lig[2][2])}가 됐습니다. 많이 오른 종목을 덜어 내면서도 비중은 남은 모양입니다. 둘 다 오른 쪽은 HD현대중공업과 SK스퀘어입니다.</p>
''' + go('/nps-stocks', '내가 가진 종목은 어느 쪽일까', '국민연금 보유 종목에서 비중과 지분율 3년치 찾아보기') + f'''
<h2>비중이 줄었는데 지분은 늘어난 종목</h2>
<p>반대편이 더 흥미롭습니다. 주가가 부진해 비중은 쪼그라들었지만, 회사에 대한 지분율은 올라간 종목들입니다.</p>
''' + table(['비중이 줄어든 종목', '비중', '지분율', '지분율 변화'], [nr(n) for n in ['삼성전자', 'LG에너지솔루션', 'POSCO홀딩스', 'LG화학', '삼성SDI']], 3) + f'''<p class="cap">2023년 말 → 2025년 말. 지분율 변화 단위는 %p.</p>
<p>LG화학 비중은 반 토막이 났지만 지분율은 {p2(lc[0][2])}에서 {p2(lc[2][2])}로 올랐고, POSCO홀딩스도 {p2(po[0][2])}에서 {p2(po[2][2])}가 됐습니다. 같은 배터리 관련주라도 삼성SDI는 비중과 지분율이 함께 내려갔습니다. CJ제일제당은 {p2(cj[0][2])}였던 지분율이 {p2(cj[2][2])}까지 빠져서, 줄인 폭이 가장 큰 축에 듭니다.</p>
<p>삼성전자는 평가액이 {jo(ss[0][0])}원에서 {jo(ss[2][0])}원으로 늘고도 비중은 {abs(wt('삼성전자')):.2f}%p 줄었습니다. 국내 주식 전체가 {jo(T[2023]['total'])}원에서 {jo(T[2025]['total'])}원으로 더 빨리 불어났기 때문입니다.</p>
<h2>두 종목이 국내 주식의 3분의 1을 넘었습니다</h2>
''' + bars([(f'{y}년 말', two[y]) for y in T], p2, {2}) + f'''<p class="cap">국민연금 국내 주식에서 삼성전자와 SK하이닉스를 합친 비중.</p>
<p>2024년에 {p2(two[2024])}까지 내려갔던 두 종목 합계가 1년 만에 {p2(two[2025])}로 뛰었습니다. 종목 수는 {T[2025]['n']:,}개나 되지만 성적은 사실상 반도체 두 종목에 달려 있습니다. 해외 주식도 비슷한데, 엔비디아 비중이 {p2(nv[0][1])}에서 {p2(nv[2][1])}로 커지는 동안 애플은 {p2(ap[0][1])}에서 {p2(ap[2][1])}로 내려와 1위를 내줬습니다.</p>
<h2>따라 사기 전에 볼 것</h2>
<p>"국민연금 비중 확대 종목"이라는 제목을 보면 지분율부터 확인하는 게 낫습니다. 비중만 늘었다면 이미 오른 종목이라는 뜻에 가깝습니다. 게다가 이 자료는 2025년 말 상태를 2026년 8월에야 공개한 것이라 지금 보유량과 다를 수 있습니다. 지분율도 유상증자나 분할, 합병, 자사주 소각이 있으면 사고팔지 않아도 달라집니다.</p>
''' + go('/nps-stocks', '국민연금 전 종목 순위 보기', '2026년에 지분을 늘리고 줄인 종목까지') + more('nps') + src([f'국민연금기금운용본부 「국내주식·해외주식 종목별 투자 현황」 2023·2024·2025년 말 (공개일 2024-08-09, 2025-08-13, 2026-08-11)', '비교 대상: 두 시점에 모두 있고 평가액이 한 번이라도 1,000억원 이상인 국내 주식 206개', '자료 기준일: 2025년 12월 31일'], '공시 숫자를 옮겨 계산한 참고 자료이며 특정 종목을 사거나 팔라는 뜻이 아닙니다.')
page(ART['nps'][0], '국민연금 비중 확대 종목 분석 | 3년 공시로 본 비중과 지분율 차이', f'SK하이닉스 비중은 {p2(hy[2][1])}로 뛰었지만 지분율은 그대로였습니다. 국민연금 3년 공시로 206개 종목을 비교했습니다.', B, '공시 자료를 옮겨 정리한 참고용 글이며 투자 권유가 아닙니다. 투자 판단과 책임은 본인에게 있습니다.', ART['nps'][1])

# ── 2. 공공기관 ─────────────────────────────────────────
R = json.loads(rd('data/public-salary.json'))['rows']; assert len(R) == 355
D = {r[0]: dict(t=r[1], a=r[5][4], s=r[6][4], sb=r[8], y=r[9], bon=r[7][4]) for r in R}
S = {n: d for n, d in D.items() if d['s']}; rk = lambda v, L: 1 + sum(x > v for x in L)
AA = [d['a'] or 0 for d in D.values()]; SS = [d['s'] for d in S.values()]; XX = [d['s'] - d['sb'] for d in S.values()]
ra = lambda n: rk(D[n]['a'], AA); rs = lambda n: rk(D[n]['s'], SS); rx = lambda n: rk(D[n]['s'] - D[n]['sb'], XX)
man = lambda v: f'{int(v / 10 + .5):,}만'; P = {n: d for n, d in S.items() if d['t'] == 0}; assert len(P) == 30 and len(S) == 353
pa = lambda n: rk(D[n]['a'], [d['a'] for d in P.values()]); ps = lambda n: rk(D[n]['s'], [d['s'] for d in P.values()])
NET = {'한국수력원자력': (696, 317), '한국부동산원': (609, 364), '대한무역투자진흥공사': (701, 277), '한국석유공사': (627, 285), '서울대학교병원': (547, 376)}  # /public-salary 상세 보기의 월 실수령 추정(평균연봉, 초봉)
nb = sum(d['sb'] > 0 for d in S.values()); both = len({n for n in S if ra(n) <= 50} & {n for n in S if rs(n) <= 50})
kh, kr_, kt, sn, hj, ko, ru, ad = '한국수력원자력', '한국부동산원', '대한무역투자진흥공사', '서울대학교병원', '주택도시보증공사', '한국석유공사', '한국연구재단', '국방과학연구소'
assert (pa(kh), ps(kh), pa(kr_), ps(kr_), rs(ru), rx(ru), nb, both) == (1, 13, 14, 1, 5, 324, 146, 31)
B = top(ART['pay'][1]) + key(
  f'공기업 평균연봉 1위 한국수력원자력은 초봉으로 줄을 세우면 30곳 중 {ps(kh)}위, 평균연봉 {pa(kr_)}위 한국부동산원은 초봉 1위입니다.',
  f'KOTRA(대한무역투자진흥공사)는 평균연봉 전체 {ra(kt)}위인데 초봉은 {rs(kt)}위입니다. 평균이 초봉의 {D[kt]["a"] / D[kt]["s"]:.1f}배입니다.',
  f'초봉 {rs(ru)}위 한국연구재단은 초임에 들어간 성과상여금을 빼면 {rx(ru)}위로 내려갑니다. 초봉 순위도 그대로 믿기 어렵습니다.') + f'''
<p>공공기관 연봉은 평균연봉 순위로 볼 때가 많습니다. 하지만 신입이 받는 돈은 초봉이라, 지원할 곳을 고를 때는 다른 표가 필요합니다. 알리오에 공시된 355곳의 2025년 결산 자료에서 두 순위를 나란히 세워 봤습니다. 평균연봉 상위 50곳 가운데 초봉도 50위 안에 든 곳은 {both}곳이었습니다.</p>
<h2>순위가 크게 뒤집힌 곳들</h2>
''' + table(['기관', '평균연봉', '초봉', '배율'], [[n if n != kt else 'KOTRA', f'{man(D[n]["a"])}<small>{ra(n)}위</small>', f'{man(D[n]["s"])}<small>{rs(n)}위</small>', f'{D[n]["a"] / D[n]["s"]:.2f}배'] for n in [kt, '인천항만공사', ko, kh, kr_, hj, sn]]) + f'''<p class="cap">2025년 결산, 일반정규직 기준. 순위는 평균연봉 355곳, 초봉은 공시한 353곳 중.</p>
<p>위쪽 네 곳은 평균만 보고 지원하면 첫 월급에 놀랄 수 있는 곳입니다. 아래쪽 세 곳은 반대입니다. 주택도시보증공사는 평균연봉이 공기업 30곳 중 {pa(hj)}위지만 초봉은 {ps(hj)}위이고, 서울대학교병원은 전체 {ra(sn)}위와 {rs(sn)}위로 차이가 더 벌어집니다.</p>
<h2>한수원과 부동산원, 신입은 월 47만원 차이</h2>
<p>공기업 두 곳만 떼어 보면 숫자가 더 또렷합니다. 평균연봉은 한국수력원자력이 {man(D[kh]["a"] - D[kr_]["a"])}원 많은데 초봉은 한국부동산원이 {man(D[kr_]["s"] - D[kh]["s"])}원 많습니다. 세후 월급으로 바꾸면 신입은 부동산원 약 {NET[kr_][1]}만원, 한수원 약 {NET[kh][1]}만원입니다.</p>
''' + table(['세후 월급 추정', '신입 초봉', '평균연봉', '차이'], [[n if n != kt else 'KOTRA', f'{NET[n][1]}만', f'{NET[n][0]}만', f'{NET[n][0] - NET[n][1]}만'] for n in [sn, kr_, kh, ko, kt]], 3) + f'''<p class="cap">연봉 ÷ 12에서 4대 보험과 소득세를 뺀 추정치. 부양가족 없는 1인, 비과세 0원 기준.</p>
<p>평균이 높은 이유 중 하나는 근속입니다. 한수원 평균 근속은 {D[kh]["y"] / 12:.1f}년, 부동산원은 {D[kr_]["y"] / 12:.1f}년입니다. 게다가 한수원 평균연봉에는 성과상여금 {man(D[kh]["bon"])}원이 들어 있습니다. 평균연봉은 지금 다니는 사람들의 이력이지 내 입사 조건이 아닌 셈입니다.</p>
''' + go('/public-salary', '가고 싶은 기관 초봉 찾아보기', '355곳 5년 추이와 세후 월급, 두 곳 비교까지') + f'''
<h2>초봉 순위에도 함정이 있습니다</h2>
<p>초봉을 공시한 353곳 중 {nb}곳은 첫해 받을 성과상여금을 초봉에 넣었고, 나머지는 넣지 않았습니다. 넣는 기관이 유리하게 보일 수밖에 없습니다. 그래서 상여금을 빼고 다시 줄을 세웠습니다.</p>
''' + table(['기관', '공시 초봉', '상여금 뺀 초봉', '순위 변화'], [[n, man(D[n]['s']), man(D[n]['s'] - D[n]['sb']), f'{rs(n)}위 → {rx(n)}위'] for n in [ru, ad, '한국산업은행', '한국투자공사', '중소기업은행', sn, '한국가스공사']], 3) + f'''<p class="cap">2025년 초임, 353곳 중 순위.</p>
<p>한국연구재단은 초봉 {man(D[ru]["s"])}원 가운데 {man(D[ru]["sb"])}원, 비율로 {D[ru]["sb"] / D[ru]["s"] * 100:.0f}%가 성과상여금이었습니다. 상여금을 빼도 자리를 지킨 곳은 서울대학교병원과 중소기업은행, 새로 올라온 곳은 한국가스공사입니다. 다만 상여금을 빼고 공시한 기관이라고 상여금이 없다는 뜻은 아닙니다. 공시 방식이 다를 뿐이라, 최종 지원 전에는 채용공고를 꼭 확인해야 합니다.</p>
<h2>지원자라면 이 순서로 보세요</h2>
<p>초봉을 먼저 보고, 거기에 상여금이 얼마나 섞였는지 확인하고, 마지막에 평균연봉과 근속을 보는 순서를 권합니다. 배율이 큰 기관은 오래 다닐수록 유리할 가능성이 있지만, 그만큼 처음 몇 년은 빠듯할 수 있습니다.</p>
''' + go('/public-salary', '공공기관 355곳 순위 전체 보기', '신입초봉순으로 바꿔 보세요') + more('pay') + src(['알리오(ALIO) 통계 다운로드 「직원 평균보수」·「임직원수」 2025년 결산 (2026년 12월 25일 내려받음)', '세후 월급: 2026년 근로자 부담 보험료율과 근로소득 간이세액표로 계산한 /public-salary 추정치', '자료 기준일: 2025년 12월 31일'], '일반정규직 기준이며 무기계약직과 임원은 빠져 있습니다. 순위는 천원 단위로 매기고 금액은 만원으로 반올림했습니다.')
page(ART['pay'][0], '공기업 초봉 순위의 반전 | 평균연봉 1위 한수원, 초봉은 13위', '평균연봉 1위 한수원은 초봉 13위, 부동산원은 초봉 1위. 알리오 355곳 공시로 평균연봉과 신입초봉, 세후 월급 순위를 비교했습니다.', B, '알리오 공시를 옮겨 정리한 참고용 글입니다. 지원·이직 전에는 기관 채용공고와 공시 원문을 확인하세요.', ART['pay'][1])

# ── 3. 자동차 ──────────────────────────────────────────
cs = re.sub(r'<[^>]+>', ' ', rd('car-sales-ranking.html')); ev = re.sub(r'<[^>]+>', ' ', rd('ev-price.html'))
CAR = [('모델Y', 90497, None, '전기차'), ('쏘렌토', 88596, 2497, '2.5 터보'), ('그랜저', 73132, 2497, '2.5'), ('스포티지', 61187, 1598, '1.6 터보'), ('카니발', 57350, 3470, '3.5'), ('아반떼', 53253, 1999, '2.0'), ('셀토스', 51277, 1598, '1.6 터보'), ('쏘나타', 51078, 1999, '2.0'), ('레이', 48571, 998, '1.0'), ('싼타페', 38371, 2497, '2.5 터보'), ('투싼', 34656, 1598, '1.6 터보')]
for n, q, c, _ in CAR: assert f'{q:,}' in cs, n
tax = lambda c: 130000 if c is None else c * (80 if c <= 1000 else 140 if c <= 1600 else 200) * 1.3
yr5 = lambda c: 650000 if c is None else tax(c) * (1 + 1 + .95 + .9 + .85)   # 상반기 등록, 차령 1~5년
acq = lambda p, e=0: max(p * 10000 / 1.1 * .07 - e, 0); m1 = lambda v: f'{v / 10000:.1f}만'; m0 = lambda v: f'{round(v / 10000):,}만'
EV3, MY = 4415, 4999; assert '4,415만원' in ev and '4,999만원' in ev
big = lambda c: yr5(c); assert yr5(998) < yr5(None) < yr5(1598) and tax(1999) > tax(1598)
same = [('전기차', acq(EV3, 1400000) + yr5(None)), ('1.6 (1,598cc)', acq(EV3) + yr5(1598)), ('2.5 (2,497cc)', acq(EV3) + yr5(2497)), ('3.5 (3,470cc)', acq(EV3) + yr5(3470))]
B = top(ART['car'][1]) + key(
  f'2026년에 많이 팔린 차 11종의 5년 자동차세는 레이 {m0(yr5(998))}원부터 카니발 3.5 {m0(yr5(3470))}원까지, {yr5(3470) / yr5(998):.1f}배 차이가 납니다.',
  f'세금이 가장 싼 차는 전기차가 아니라 경차입니다. 레이는 1년 {m1(tax(998))}원, 모델Y는 13만원입니다.',
  f'같은 쏘렌토라도 2.5 터보와 1.6 하이브리드는 5년 자동차세가 {m0(yr5(2497) - yr5(1598))}원 벌어집니다.') + f'''
<p>차를 고를 때 연비는 꼼꼼히 보면서 자동차세는 대충 넘기기 쉽습니다. 그래서 2026년 1~11월 판매량 상위 차종을 세금 기준으로 다시 줄 세웠습니다. 수입 1위 테슬라 모델Y와 국산 상위 10종, 모두 11종입니다.</p>
<h2>판매 순위와 세금 순위는 따로 놉니다</h2>
''' + table(['차종', '판매 대수', '1년 세금', '5년 세금'], [[f'{n}<small>{t}</small>', f'{q:,}', m1(tax(c)), m0(yr5(c))] for n, q, c, t in CAR], 3) + f'''<p class="cap">지방교육세 30% 포함. 상반기에 등록한 새 차를 5년 타는 경우로, 3년째부터 5%씩 줄어드는 경감을 넣었고 연납 할인은 뺐습니다.</p>
<p>의외인 건 아반떼입니다. 2.0 가솔린(1,999cc)은 1년에 {m1(tax(1999))}원인데, 덩치가 더 큰 스포티지와 투싼 1.6 터보는 {m1(tax(1598))}원입니다. 준중형 세단이 SUV보다 세금을 {tax(1999) / tax(1598):.1f}배 내는 셈입니다. 자동차세는 차값도 크기도 보지 않고 배기량만 따지기 때문입니다.</p>
<p>기준은 1,600cc입니다. 1,600cc까지는 cc당 140원인데 넘는 순간 배기량 전체에 200원이 붙습니다. 1,598cc와 1,999cc는 배기량이 25% 다를 뿐인데 세금은 79% 차이가 납니다.</p>
<h2>같은 차도 엔진에 따라 다릅니다</h2>
<p>쏘렌토와 그랜저는 2,497cc 가솔린과 1,598cc 하이브리드가 함께 팔립니다. 5년이면 {m0(yr5(2497))}원과 {m0(yr5(1598))}원입니다. 카니발은 3.5 가솔린 {m0(yr5(3470))}원, 1.6 하이브리드 {m0(yr5(1598))}원으로 차이가 {m0(yr5(3470) - yr5(1598))}원까지 커집니다. 기름값을 빼고 세금만 따져도 이 정도입니다. 반면 쏘나타 하이브리드는 1,999cc라 가솔린 2.0과 자동차세가 똑같습니다. 하이브리드라고 무조건 싼 게 아닙니다.</p>
''' + go('/car-tax', '내 차 자동차세 계산해 보기', '배기량과 등록한 해만 넣으면 1월 연납 할인까지') + f'''
<h2>차값이 같다면 취득세까지 얼마나 벌어질까</h2>
<p>살 때 내는 취득세까지 합쳐 봤습니다. 차값에 따라 달라지니 조건을 똑같이 맞췄습니다. 기아 EV3 에어 롱레인지 판매가 4,415만원을 기준으로, 엔진만 다른 차를 같은 값에 산다고 본 금액입니다.</p>
''' + bars(same, lambda v: m0(v) + '원', {0}) + f'''<p class="cap">취득세 + 5년 자동차세. 2026년 안에 등록, 다자녀 감면 없음.</p>
<p>전기차는 {m0(same[0][1])}원, 2.5 엔진은 {m0(same[2][1])}원입니다. 차이 {m0(same[2][1] - same[0][1])}원 중 140만원은 전기차 취득세 감면에서, 나머지는 자동차세에서 나옵니다. 4,999만원인 모델Y로 계산해도 취득세 {m1(acq(MY, 1400000))}원에 5년 자동차세 65만원을 더해 {m0(acq(MY, 1400000) + 650000)}원입니다.</p>
<p>다만 이 감면은 2026년 말까지입니다. 2027년 한도를 90만원으로 줄이는 개정안이 2026년 12월 21일 국회 행정안전위원회를 통과했고 본회의가 남아 있습니다. 그대로 확정되면 전기차 쪽 합계가 50만원 늘어납니다.</p>
<h2>이 표로 알 수 없는 것</h2>
<p>기름값과 충전비, 보험료, 정비비는 넣지 않았습니다. 사람마다 크게 다르고 이 사이트에 근거 자료가 없어서입니다. 그러니 이 표는 전체 유지비가 아니라 누구나 똑같이 내는 세금만 비교한 결과로 봐 주세요. 표의 엔진도 차종별 대표 사양이라, 실제로 가장 많이 팔린 사양과 다를 수 있습니다.</p>
''' + go('/car-sales-ranking', '2026년 자동차 판매량 순위 보기', '국산 30종, 수입 10종 누적과 11월 순위') + more('car') + src(['판매량: 국산은 제조사 내수 판매, 모델Y는 한국수입자동차협회(KAIDA) 등록 대수. 2026년 1~11월', '배기량: 제조사 제원표. 판매가: 제조사 가격표 세제혜택 후 기본가 (2026년 12월)', '세율: 지방세법 제12조·제127조, 전기차 취득세 감면은 지방세특례제한법 제66조', '자료 기준일: 2026년 12월'], '국산은 판매, 수입은 등록 대수라 집계 방식이 다릅니다. 첫해 자동차세는 등록한 날부터 계산해 실제로는 조금 적게 나옵니다.')
page(ART['car'][0], '많이 팔린 차 자동차세 비교 | 쏘렌토·그랜저·모델Y 5년 세금', f'2026년 판매 상위 11종의 5년 자동차세는 레이 {m0(yr5(998))}원, 카니발 3.5 {m0(yr5(3470))}원. 취득세까지 합쳐 비교했습니다.', B, '세금은 2026년 12월 기준 계산값입니다. 실제 세액은 위택스나 차량등록사업소에서 확인하세요.', ART['car'][1])

# ── 4·5·6 공통 (2026-12-31 추가) ───────────────────────────
DATE, KDATE = '2026-12-31', '2026년 12월 31일'
import statistics as _st
SD = json.loads(rd('data/elementary-schools.json')); RG = SD['regions']; SC = SD['schools']; assert len(SC) == 6274
z = lambda v: v or 0
A = {r: dict(stu=0, g1=0, g1a=0, g6=0, net=[0] * 6, sc=[]) for r in RG}
for i, n, now, cl, y25, y24, inn, out, st25 in SC:
    a = A[RG[i]]; a['stu'] += sum(map(z, now)); a['g1'] += z(now[0]); a['g1a'] += z(y24); a['g6'] += z(st25[5]) if st25 else 0
    d = [z(inn[g]) - z(out[g]) for g in range(6)] if inn and out else [0] * 6
    for g in range(6): a['net'][g] += d[g]
    a['sc'].append((n, d[5], y24, z(now[0])))
SHORT = {'서울특별시': '서울', '경기도': '경기', '인천광역시': '인천', '대구광역시': '대구', '부산광역시': '부산', '경상남도': '경남', '전남광주통합특별시': '전남', '세종특별자치시': '세종'}
def nm(r): p = r.split(' ', 1); return ' '.join([SHORT.get(p[0], p[0])] + p[1:])
sgn = lambda v: f'{v:+,}'.replace('-', '−') if v else '0'; pc = lambda v: f'{v * 100:+.1f}%'.replace('-', '−')
BY = sorted(A, key=lambda r: -A[r]['stu']); B6 = sorted(A, key=lambda r: -A[r]['net'][5]); r6 = {r: i + 1 for i, r in enumerate(B6)}
n6 = lambda r: A[r]['net'][5]; al = lambda r: sum(A[r]['net'])
gd, gn, ss_, yc, bd, gm, nyj, gp_, sh, sj = '서울특별시 강동구', '서울특별시 강남구', '대구광역시 수성구', '서울특별시 양천구', '경기도 성남시 분당구', '경기도 광명시', '경기도 남양주시', '경기도 김포시', '경기도 시흥시', '세종특별자치시'
ELE = '학교알리미 OpenAPI(교육부·한국교육학술정보원) 2024·2025·2026년 공시. 2026년 12월 24일 수집'

# ── 4. 6학년 전입 ───────────────────────────────────────
top30 = BY[:30]; neg = sum(n6(r) < 0 for r in top30); gsc = sorted(A[gd]['sc'], key=lambda x: -x[1]); ysc = sorted(A[yc]['sc'], key=lambda x: -x[1]); ssc = max(A[ss_]['sc'], key=lambda x: x[1])
assert (neg, n6(sj), al(bd), n6(bd), B6[:4]) == (15, 0, 422, -24, [gd, gn, ss_, yc]) and [x[0] for x in gsc[:2]] == ['서울둔촌초등학교', '서울위례초등학교'] and gsc[0][2] is None and gsc[1][2] is None and ssc[0] == '대구경동초등학교'
assert BY[0] == nyj and {nyj, gp_, sh} <= set(BY[:5]) and all(n6(r) < 0 for r in (nyj, gp_, sh)); two6 = gsc[0][1] + gsc[1][1]
B = top(ART['six'][1]) + key(
  f'초등학생이 가장 많은 남양주시({A[nyj]["stu"]:,}명)는 6학년이 {abs(n6(nyj))}명 빠져나갔습니다. 학생 수 상위 30개 지역 가운데 {neg}곳이 그랬습니다.',
  f'6학년 순유입 1위는 서울 강동구 {sgn(n6(gd))}명, 2위 강남구 {sgn(n6(gn))}명, 3위 대구 수성구 {sgn(n6(ss_))}명입니다.',
  f'강동구는 두 학교가 {two6}명으로 {two6 / n6(gd) * 100:.0f}%를 차지했습니다. 같은 순유입이라도 속사정이 다릅니다.') + f'''
<p>아이 키우기 좋은 동네를 찾을 때 초등학생 수를 먼저 봅니다. 학생이 많으면 또래도 많고 학교도 오래갈 것 같으니까요. 그런데 중학교 배정을 앞둔 6학년이 어디로 옮겼는지를 겹쳐 보니 두 지도가 꽤 달랐습니다. 전국 {len(A)}개 시·군·구의 2025학년도 전입에서 전출을 뺀 숫자입니다.</p>
<h2>학생 많은 동네 다섯 곳 중 세 곳이 마이너스</h2>
''' + table(['지역', '전교생 합계', '6학년 순유입', '순유입 순위'], [[nm(r), f'{A[r]["stu"]:,}명', sgn(n6(r)), f'{r6[r]}위'] for r in BY[:6]], 2) + f'''<p class="cap">전교생은 2026년 5월 공시, 순유입은 2025학년도(2025년 3월~2026년 2월) 전입 − 전출. 순위는 {len(A)}개 지역 중.</p>
<p>남양주, 김포, 시흥은 초등학생 수로 전국 다섯 손가락 안에 드는데도 6학년은 나간 아이가 더 많았습니다. 세종은 {A[sj]["stu"]:,}명이나 되는 학생 가운데 6학년 전입과 전출이 똑같아서 딱 0이 나왔습니다.</p>
<h2>6학년이 들어온 동네는 몇 곳에 몰렸습니다</h2>
''' + bars([(nm(r), n6(r)) for r in B6[:7]], lambda v: f'+{v}명', {0}) + f'''<p class="cap">6학년 순유입 상위 7곳. 2025학년도.</p>
<p>6학년이 늘어난 지역은 {sum(n6(r) > 0 for r in A)}곳뿐이고 {sum(n6(r) < 0 for r in A)}곳은 줄었습니다. 강남구와 양천구는 학년이 올라갈수록 순유입이 커집니다. 강남구는 1학년 {A[gn]["net"][0]}명, 3학년 {A[gn]["net"][2]}명, 6학년 {A[gn]["net"][5]}명이었습니다. 고학년이 될수록 찾아오는 동네라는 뜻으로 읽힙니다.</p>
''' + go('/school-ranking', '우리 동네 6학년은 들어왔을까, 나갔을까', '전국 6,274개 초등학교를 이름으로 찾아보기') + f'''
<h2>강동구 1위에는 이유가 따로 있습니다</h2>
<p>강동구 6학년 순유입 {n6(gd)}명 중 {gsc[0][1]}명은 서울둔촌초, {gsc[1][1]}명은 서울위례초입니다. 두 학교는 둔촌주공 재건축으로 휴교했다가 2025년 3월에 다시 문을 열었습니다. 1만 2천 세대 단지에 입주한 아이들이 한꺼번에 옮겨 온 몫이 크다고 봐야 합니다.</p>
<p>양천구는 반대입니다. 가장 많은 학교가 {ysc[0][1]}명이고 다섯 번째도 {ysc[4][1]}명이라 여러 학교에 고르게 퍼져 있습니다. 수성구는 그 중간쯤인데, 대구경동초 한 곳이 {ssc[1]}명으로 {ssc[1] / n6(ss_) * 100:.0f}%였습니다.</p>
<h2>전체는 늘었는데 6학년만 빠진 동네</h2>
<p>성남시 분당구는 초등학생 전체로 {al(bd)}명이 순유입됐지만 6학년은 {abs(n6(bd))}명이 빠졌습니다. 광명시도 전체 {al(gm)}명 중 6학년은 {n6(gm)}명뿐이었습니다. 저학년 가족이 들어오는 동네와 졸업을 앞두고 옮겨 오는 동네가 같지 않다는 얘기입니다.</p>
<h2>숫자를 볼 때 조심할 점</h2>
<p>이 자료에는 이사한 이유가 없습니다. 직장이나 전세 만기, 재건축 때문에 옮긴 경우도 모두 섞여 있습니다. 순유입이 많다고 더 좋은 학교라는 뜻도 아닙니다. 그래서 집을 고르는 중이라면 한 해 숫자만 믿지 말고, 관심 있는 학교가 어느 쪽인지 따로 확인해 보시길 권합니다.</p>
''' + go('/school-ranking', '초등학교 순위에서 6학년 순유입 보기', '시·군·구를 고르고 정렬만 바꾸면 됩니다') + more('six') + src([ELE, '전입·전출: 2025학년도 기록 (2026년 5월 공시)', '서울둔촌초·서울위례초 재개교: 강동구 보도자료(2025년 2월 25일), 단지 세대수는 서울시교육청 사업 자료', '자료 기준일: 2026년 5월 공시'], '원본 숫자는 바꾸지 않고 시·군·구별로 더해 순위와 비율만 계산했습니다. 학교의 질을 평가한 자료가 아닙니다.')
page(ART['six'][0], '초등 6학년 전학 많은 동네 순위 | 강동구·강남구·수성구', f'초등학생이 가장 많은 남양주는 6학년이 빠져나갔습니다. 전국 {len(A)}개 시·군·구의 6학년 전입과 전출을 비교했습니다.', B, '숫자는 학교알리미 공시 기준이며 학교의 질을 평가한 글이 아닙니다.', ART['six'][1])

# ── 5. 1학년 ────────────────────────────────────────────
ch = lambda r: A[r]['g1'] / A[r]['g1a'] - 1; W = [r for r in A if A[r]['g1a'] >= 500]; UP = sorted([r for r in W if ch(r) > 0], key=lambda r: -ch(r)); DN = sorted(W, key=ch)
newg = {r: [x for x in A[r]['sc'] if x[2] is None and x[3] > 0] for r in UP}; wnew = [r for r in UP if newg[r]]
T1 = sum(a['g1'] for a in A.values()); T6 = sum(z(s[2][5]) for s in SC); s10 = sum(z(s[2][0]) <= 10 for s in SC); s0 = sum(z(s[2][0]) == 0 for s in SC)
g1s = sorted((z(s[2][0]) for s in SC), reverse=True); c = half = 0
for half, v in enumerate(g1s, 1):
    c += v
    if c >= T1 / 2: break
P24 = 347398; assert '347,398' in rd('school-ranking.html') and T1 == 294753
hy_, pd_, gs_ = '경기도 화성시 효행구', '경기도 수원시 팔달구', '경기도 수원시 권선구'; djg, dsg = '대구광역시 중구', '대구광역시 서구'
print('1학년 증가', [(r, newg[r]) for r in UP], DN[:5], half, s10, s0)
assert sum(x[3] > z(x[2]) for x in A[djg]['sc']) == 7 and len(A[djg]['sc']) == 10 and len(UP) == 7 and set(UP) - set(wnew) == {djg, dsg} and UP[0] == hy_
nb1 = sum(x[3] for x in newg[gd]); up1 = A[gd]['g1'] - A[gd]['g1a']
B = top(ART['one'][1]) + key(
  f'전국 초등 1학년은 2024년 {P24:,}명에서 2026년 {T1:,}명으로 2년 만에 {abs(T1 / P24 - 1) * 100:.1f}% 줄었습니다.',
  f'1학년이 500명 이상이던 {len(W)}개 지역 중 늘어난 곳은 {len(UP)}곳입니다. 그중 {len(wnew)}곳에는 최근 2년 사이 문을 열거나 다시 연 학교가 있었습니다.',
  f'같은 수원시 안에서도 팔달구는 {pc(ch(pd_))}, 권선구는 {pc(ch(gs_))}였습니다.') + f'''
<p>초등학교 1학년은 동네의 몇 년 뒤를 미리 보여 줍니다. 지금 1학년이 줄면 그 줄어든 숫자가 한 해씩 위로 올라가기 때문입니다. 전국 초등학교 6,274곳의 1학년 수를 2024년과 비교했더니, 거의 모든 동네가 줄어드는 와중에 거꾸로 늘어난 곳이 있었습니다.</p>
<h2>늘어난 동네 일곱 곳</h2>
''' + table(['지역', '2024년', '2026년', '변화'], [[nm(r), f'{A[r]["g1a"]:,}명', f'{A[r]["g1"]:,}명', pc(ch(r))] for r in UP], 3) + f'''<p class="cap">2024년 1학년이 500명 이상인 {len(W)}개 시·군·구 중. 2024년 숫자는 2026년에도 있는 학교만 더했습니다.</p>
<p>공통점은 학교 문이 새로 열렸다는 점입니다. {len(UP)}곳 중 {len(wnew)}곳에 2024년 공시에는 없던 학교가 2026년에 보입니다. 강동구가 대표적입니다. 재건축으로 휴교했던 서울둔촌초와 서울위례초가 2025년 3월 다시 문을 열어 1학년이 168명, 164명입니다. 둘을 합치면 {nb1}명인데 강동구 전체 1학년은 {up1}명 늘었습니다. 두 학교를 빼고 보면 강동구도 1학년이 줄었습니다.</p>
<h2>새 학교 없이 늘어난 곳은 대구에 있었습니다</h2>
<p>대구 중구와 서구는 새로 생긴 학교 없이 1학년이 늘었습니다. 중구는 {A[djg]["g1a"]}명에서 {A[djg]["g1"]}명으로 {pc(ch(djg))}, 서구는 {A[dsg]["g1a"]}명에서 {A[dsg]["g1"]}명으로 {pc(ch(dsg))}입니다. 중구는 10개 학교 중 7곳에서 1학년이 늘어 한두 학교에 몰리지도 않았습니다. 다만 이 자료만으로는 이유까지 알 수 없으니, 관심이 있다면 최근 입주한 아파트를 같이 찾아보는 게 좋겠습니다.</p>
''' + go('/school-ranking', '우리 동네 1학년은 늘었을까', '학교 이름만 넣으면 2024년과 비교해 보여 드려요') + f'''
<h2>가장 많이 줄어든 동네</h2>
''' + bars([(nm(r), -ch(r)) for r in DN[:5]] + [('전국', 1 - T1 / P24)], lambda v: f'−{v * 100:.1f}%', {5}) + f'''<p class="cap">1학년 감소율, 2024년 → 2026년.</p>
<p>감소율이 큰 다섯 곳은 모두 부산과 경남입니다. 통영은 2년 만에 1학년 셋 중 하나가 사라졌습니다. 수원처럼 한 도시 안에서 갈리기도 합니다. 팔달구는 2025년 3월 개교한 매교초의 1학년이 205명이나 돼서 늘었고, 바로 옆 권선구는 {A[gs_]["g1a"]:,}명에서 {A[gs_]["g1"]:,}명이 됐습니다.</p>
<h2>1학년 절반이 학교 여섯 곳 중 한 곳에</h2>
<p>1학년이 10명 이하인 학교는 {s10:,}곳으로 전체의 {s10 / len(SC) * 100:.0f}%이고, 한 명도 없는 곳이 {s0}곳입니다. 반대로 1학년이 많은 순서로 {half:,}곳만 모아도 전국 1학년의 절반이 됩니다. 학교 수로는 {half / len(SC) * 100:.0f}%입니다.</p>
<p>앞으로는 더 줄어듭니다. 2026년 6학년은 {T6:,}명인데 1학년은 {T1:,}명이라, 6학년이 졸업하고 이만한 1학년이 들어오면 전국 초등학생이 한 번에 {round((T6 - T1) / 10000)}만명 줄어듭니다.</p>
<h2>집을 볼 때는 이렇게 써 보세요</h2>
<p>1학년이 줄었다고 바로 나쁜 신호로 볼 필요는 없습니다. 전국이 15% 줄었으니 10% 감소면 오히려 잘 버틴 편입니다. 늘어난 동네라면 새 학교 덕분인지, 있던 학교까지 고르게 늘었는지를 나눠 보세요. 뒤쪽이라면 젊은 가족이 꾸준히 들어온다고 볼 근거가 조금 더 생깁니다.</p>
''' + go('/school-ranking', '전국 초등학교 1학년 증감 보기', '시·군·구별로 전교생, 학급당 학생 수까지') + more('one') + src([ELE, '서울둔촌초·서울위례초 재개교: 강동구 보도자료(2025년 2월 25일). 매교초 개교: 경기도교육청 신설학교 자료', '1학년 수: 2024년·2026년 공시. 전국 합계에는 그사이 문을 닫은 학교의 2024년 학생도 들어 있습니다', '자료 기준일: 2026년 5월 공시'], '1학년이 없는 학교에는 분교나 휴교 중인 곳이 섞여 있을 수 있습니다. 새 학교는 2024년 공시에 없고 2026년 공시에 있는 학교로 셌고, 다시 문을 연 학교도 들어갑니다.')
page(ART['one'][0], '초등학교 1학년 늘어난 동네 7곳 | 전국은 2년 새 15% 감소', f'초등 1학년이 전국에서 15.2% 줄어든 2년 동안 늘어난 지역은 {len(W)}곳 중 {len(UP)}곳. 새 학교 효과까지 나눠 봤습니다.', B, '숫자는 학교알리미 공시 기준이며 학교의 질을 평가한 글이 아닙니다.', ART['one'][1])

# ── 6. 공공기관 연봉 2021→2025 ──────────────────────────
Y = [r for r in R if all(r[5])]; YS = [r for r in R if all(r[6])]; ga = lambda r: r[5][4] / r[5][0] - 1; gs = lambda r: r[6][4] / r[6][0] - 1; F = {r[0]: r for r in R}
CPI = 116.6 / 102.5 - 1   # 소비자물가지수 2021년 102.5, 2025년 116.6 (2020=100), e-나라지표
ma, ms = _st.median(map(ga, Y)), _st.median(map(gs, YS)); PB = sorted([r for r in Y if r[1] == 0], key=lambda r: -ga(r)); beat = [r for r in Y if ga(r) > CPI]; pbeat = [r for r in PB if ga(r) > CPI]
lh, gas, wt_, kab = (F[x] for x in ['한국토지주택공사', '한국가스공사', '한국수자원공사', '한국부동산원']); m_ = lambda v: f'{int(v / 10 + .5):,}만'
o1 = [sum(r[5][i] >= 100000 for r in Y) for i in (0, 4)]; s4 = [sum(r[6][i] >= 40000 for r in YS) for i in (0, 4)]; mb = sum(gs(r) > ga(r) for r in Y if all(r[6])); nbt = sum(all(r[6]) for r in Y)
print('연봉', len(Y), len(YS), ma, ms, CPI, len(beat), [r[0] for r in pbeat], len(PB), o1, s4, mb, nbt)
assert PB[0] is lh and PB[1] is gas and PB[-1] is wt_ and PB[-2] is kab and len(PB) == 30 and len(pbeat) == 4
B = top(ART['rise'][1]) + key(
  f'공공기관 {len(Y)}곳의 평균연봉은 2021년에서 2025년 사이 {ma * 100:.1f}% 올랐습니다(가운데값). 같은 기간 소비자물가는 {CPI * 100:.1f}% 올랐습니다.',
  f'물가보다 많이 오른 곳은 {len(beat)}곳으로 {len(beat) / len(Y) * 100:.0f}%입니다. 공기업은 30곳 중 {len(pbeat)}곳뿐입니다.',
  f'공기업 중에서는 LH가 {ga(lh) * 100:.1f}%로 가장 많이 올랐고, 한국수자원공사는 {abs(ga(wt_)) * 100:.1f}% 줄었습니다.') + f'''
<p>공공기관 연봉은 다 비슷하게 오른다고 생각하기 쉽습니다. 정부가 인건비 인상률을 정해 주니까요. 그런데 알리오에 공시된 2021년과 2025년 평균연봉을 나란히 놓으면 공기업 안에서도 20% 넘게 차이가 납니다. 두 해 숫자가 모두 있는 {len(Y)}곳을 비교했습니다.</p>
<h2>공기업 30곳, LH와 수자원공사가 양 끝</h2>
''' + table(['공기업', '2021년', '2025년', '변화'], [[n.replace('한국토지주택공사', 'LH<small>한국토지주택공사</small>'), m_(F[n][5][0]), m_(F[n][5][4]), pc(ga(F[n]))] for n in [r[0] for r in PB[:4]] + [r[0] for r in PB[-4:]]], 3) + f'''<p class="cap">일반정규직 1인 평균보수. 위 네 곳은 상승률 상위, 아래 네 곳은 하위.</p>
<p>위쪽 네 곳만 물가 상승률 {CPI * 100:.1f}%를 넘겼습니다. 나머지 26곳은 통장에 찍히는 돈이 늘었어도 살 수 있는 양으로 따지면 제자리이거나 줄어든 셈입니다. 자리가 뒤바뀐 곳도 있습니다. 2021년에는 부동산원이 {m_(kab[5][0])}원, 가스공사가 {m_(gas[5][0])}원으로 부동산원이 높았는데, 지금은 가스공사가 {m_(gas[5][4] - kab[5][4])}원 많습니다.</p>
<h2>평균은 한 해에 확 바뀌기도 합니다</h2>
<p>가스공사는 2024년 {m_(gas[5][3])}원에서 2025년 {m_(gas[5][4])}원으로 1년 만에 {(gas[5][4] / gas[5][3] - 1) * 100:.1f}% 뛰었습니다. 바로 전해에는 오히려 줄었던 곳입니다. 평균연봉에는 해마다 달라지는 성과상여금이 들어 있습니다. 가스공사의 2025년 평균에도 {m_(gas[7][4])}원이 섞여 있습니다. 그래서 한 해 상승률만 보고 처우가 좋아졌다고 판단하기는 이릅니다.</p>
''' + go('/public-salary', '관심 있는 기관의 5년 연봉 보기', '이름을 누르면 해마다 어떻게 바뀌었는지 나와요') + f'''
<h2>신입 초봉은 다른 길로 갔습니다</h2>
<p>초봉은 {len(YS)}곳의 가운데값으로 {ms * 100:.1f}% 올라 평균연봉과 비슷했습니다. 하지만 기관별로 보면 딴판입니다. 한국부동산원은 평균연봉이 {ga(kab) * 100:.1f}% 오르는 동안 초봉은 {gs(kab) * 100:.1f}% 올랐습니다.</p>
''' + table(['공기업', '평균연봉', '초봉', '2025년 초봉'], [[n if n != '한국토지주택공사' else 'LH', pc(ga(F[n])), pc(gs(F[n])), m_(F[n][6][4])] for n in ['한국토지주택공사', '한국가스기술공사', '한국전력기술', '한국부동산원', '한국공항공사', '한국수력원자력', '한국수자원공사']], 2) + f'''<p class="cap">2021년 → 2025년 변화.</p>
<p>가스기술공사와 한국전력기술도 초봉이 평균보다 두 배 넘게 빨리 올랐습니다. 한수원은 반대로 평균이 {ga(F["한국수력원자력"]) * 100:.1f}% 오를 때 초봉은 {gs(F["한국수력원자력"]) * 100:.1f}%에 그쳤습니다. 둘 다 있는 {nbt}곳 중 초봉이 더 많이 오른 곳은 {mb}곳으로 거의 절반이었습니다.</p>
<h2>평균 1억 기관은 {o1[0]}곳에서 {o1[1]}곳으로</h2>
<p>평균연봉이 1억원을 넘는 기관은 2021년 {o1[0]}곳에서 2025년 {o1[1]}곳이 됐습니다. 초봉 4,000만원 이상인 곳도 {s4[0]}곳에서 {s4[1]}곳으로 늘었습니다. 숫자만 보면 크게 좋아진 것 같지만, 2021년의 1억원은 물가로 따지면 2025년의 1억 {round(CPI * 10000 / 10) * 10:,}만원쯤입니다. 1억이라는 간판의 무게도 그만큼 가벼워졌습니다.</p>
<h2>지원할 곳을 고른다면</h2>
<p>지금 연봉이 비슷한 두 곳에서 고민이라면 5년 흐름을 같이 보세요. 평균이 들쭉날쭉한 곳은 성과상여금의 영향이 클 수 있고, 초봉이 꾸준히 오른 곳은 신입에게 조금씩 더 쓰고 있다고 볼 수 있습니다. 평균연봉은 직원들의 근속이 바뀌어도 움직인다는 점도 함께 기억해 두면 좋겠습니다.</p>
''' + go('/public-salary', '두 기관 연봉 나란히 비교하기', '355곳에서 골라 평균연봉, 초봉, 세후 월급까지') + more('rise') + src(['알리오(ALIO) 통계 「직원 평균보수」 2021~2025년 결산 (2026년 12월 25일 내려받음)', '소비자물가지수(2020년=100): 2021년 102.5, 2025년 116.6. 국가데이터처, e-나라지표', '자료 기준일: 2025년 12월 31일'], '일반정규직 기준이며 무기계약직과 임원은 빠져 있습니다. 가운데값은 상승률 순서로 줄 세웠을 때 한가운데 있는 값입니다.')
page(ART['rise'][0], '공공기관 연봉 인상률 비교 | 2021~2025년 LH 21%, 수자원공사 감소', f'공공기관 {len(Y)}곳의 연봉은 4년 사이 {ma * 100:.1f}%, 물가는 {CPI * 100:.1f}% 올랐습니다. 물가를 이긴 공기업은 30곳 중 {len(pbeat)}곳입니다.', B, '알리오 공시를 옮겨 정리한 참고용 글입니다. 지원·이직 전에는 기관 채용공고와 공시 원문을 확인하세요.', ART['rise'][1])


OLD = '2026년 12월 27일'
# ── 목록 ───────────────────────────────────────────────
card = lambda k, tag, t, d=KDATE: f'<a href="/{ART[k][0]}"><span class="n">{tag}</span><b>{ART[k][1]}</b><p>{t}</p><small>{d}</small></a>'
B = f'''<h1>데이터 리포트</h1><p class="by">푼돈투자자 · 최종 업데이트 {KDATE}</p>
<p>계산기와 순위 페이지를 만들다 보면 표만 봐서는 안 보이는 게 있습니다. 비중이 늘었는데 정작 더 산 건 아니라거나, 연봉 1위 기관의 초봉이 13위라거나 하는 것들입니다. 그런 대목만 골라 글로 정리합니다.</p>
<div class="lst">''' + card('one', '전국 초등학교 6,274곳', f'1학년이 늘어난 지역은 {len(W)}곳 중 {len(UP)}곳. 새 학교 덕분인지, 있던 학교까지 늘었는지 나눠 봤습니다.') + card('six', '2025학년도 전입·전출', f'초등학생이 가장 많은 남양주는 6학년이 빠져나갔습니다. 6학년이 모인 강동구와 양천구도 속사정은 달랐습니다.') + card('rise', '알리오 5년 공시', f'공공기관 {len(Y)}곳의 2021년과 2025년 연봉을 물가와 비교했습니다. LH는 21% 오르고 수자원공사는 줄었습니다.') + card('nps', '국민연금 공시', f'비중이 늘어난 {len(up)}개 종목 중 지분율까지 뚜렷하게 오른 곳은 {upo}개였습니다. 국내 주식 {len(Q)}개의 3년치 공시를 비교했습니다.', OLD) + card('pay', '알리오 355곳', '평균연봉 순위와 초봉 순위를 나란히 세우고, 초봉에 섞인 성과상여금까지 빼 봤습니다.', OLD) + card('car', '2026년 판매 상위 11종', f'레이 {m0(yr5(998))}원, 카니발 {m0(yr5(3470))}원. 배기량이 만든 5년 세금 차이를 판매 순위와 겹쳐 봤습니다.', OLD) + '''</div>
<h2>이렇게 씁니다</h2>
<p>모든 숫자는 이 사이트의 순위 페이지와 계산기에 실린 자료에서 가져오거나 그 자료로 계산합니다. 자료에 없는 값은 추정해서 채우지 않고 없다고 적습니다. 글마다 원자료의 출처와 기준일을 달아 두었으니, 표에 나온 종목이나 기관은 연결된 페이지에서 직접 찾아보실 수 있습니다.</p>
<p>틀린 숫자를 발견하시면 <a href="/contact">문의하기</a>로 알려 주세요. 확인하고 고치겠습니다.</p>'''
page('report', '데이터 리포트 | 초등학교·공공기관 연봉·국민연금·자동차 세금 분석', '초등학생 이동, 공공기관 연봉, 국민연금 보유 종목, 자동차 세금을 공시와 판매 자료로 직접 비교한 분석 글 모음입니다.', B, '공시와 판매 자료를 옮겨 정리한 참고용 글입니다.', '데이터 리포트')
