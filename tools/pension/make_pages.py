#!/usr/bin/env python3
"""public/data/pension/*.json → 국민연금 주식 보유 순위 페이지(nps-stocks.html). 머리·꼬리·공통 스타일은 car-sales-ranking.html 것을 그대로 쓴다.
사용: python3 tools/pension/make_pages.py [갱신일 YYYY-MM-DD]"""
import json, re, sys, html, datetime
from pathlib import Path
PUB = Path(__file__).resolve().parents[2] / 'public'
DAY = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
IDX = json.loads((PUB / 'data/pension/index.json').read_text(encoding='utf-8'))
T = (PUB / 'car-sales-ranking.html').open(encoding='utf-8', newline='').read()
SHOW = 50
e = html.escape
kd = lambda d: f'{d[:4]}년 {int(d[5:7])}월' + (f' {int(d[8:10])}일' if len(d) > 7 else '')
based = lambda d: f'{d[:4]}년 말' if d.endswith('12-31') else f'{d[:4]}년 {int(d[5:7])}월 말'
eul = lambda w: w + ('을' if (ord(w[-1]) - 0xAC00) % 28 else '를')
load = lambda s: json.loads((PUB / 'data/pension' / s['file']).read_text(encoding='utf-8'))
def money(v, unit):
    if unit == 'USD': return f'{v/1e8:,.0f}억 달러'
    return f'{v/1e4:,.1f}조 원' if v >= 1e4 else f'{v:,}억 원'
def cells(r, s):
    v = (f'{r[3]/1e6:,.0f}' if r[3] >= 1e6 else '1 미만') if s['unit'] == 'USD' else (f'{r[3]:,}' if r[3] else '1 미만')
    t = (f'{r[5]/1e4:,.1f}' if s['third'] == 'shares' else f'{r[5]:.2f}%') if r[5] is not None else '미공개'
    n = f'<button type="button" class="nm" data-k="{e(r[2] or r[1])}">{e(r[1])}</button>' if s['third'] == 'own' else f'<b>{e(r[1])}</b>'
    return f'<tr><td class="num">{r[0]}</td><td>{n}' + (f'<small>{e(r[2])}</small>' if r[2] else '') + f'</td><td class="num">{v}</td><td class="num">{r[4]:.2f}%</td><td class="num">{t}</td></tr>'
delay = lambda s: f'{based(s["base"])} 기준 보유 내역이며 {kd(s["published"][:7])} 공개된 자료입니다. 현재 보유 현황과 다를 수 있습니다.'
CH = json.loads((PUB / 'data/pension/nps-change.json').read_text(encoding='utf-8'))
def panel(m, sets, on):
    s = sets[0]; d = load(s); r = d['rows']; top = sum(x[3] for x in r[:10]) / d['total'] * 100
    yrs = ''.join(f'<button type="button" data-f="{x["file"]}" aria-pressed="{str(i == 0).lower()}">{based(x["base"])}{" (미국 상장)" if x["unit"] == "USD" else ""}</button>' for i, x in enumerate(sets))
    return f'''<div class="pn" id="{m}"{"" if on else " hidden"}><div class="yr" role="group" aria-label="기준 시점 고르기">{yrs}</div><p class="dly" data-s="d">{delay(s)}</p><div class="sum"><div><span>공개된 종목</span><b data-s="n">{s["n"]:,}개</b></div><div><span>평가액 합계</span><b data-s="t">{money(d["total"], s["unit"])}</b></div><div><span>상위 10개 비중</span><b data-s="c">{top:.1f}%</b></div></div><input class="hs" type="search" aria-label="종목 이름 찾기" placeholder="종목 이름 찾기 (예: {"엔비디아" if m == "gl" else "삼성전자"})" autocomplete="off"><p class="tip">종목 이름을 누르면 3년 변화를 볼 수 있어요.</p><table class="ht"><thead><tr><th>순위</th><th>종목명</th><th>평가액<br>(억원)</th><th>비중</th><th>지분율</th></tr></thead><tbody>{"".join(cells(x, s) for x in r[:SHOW])}</tbody></table><p class="nf" hidden>찾는 종목이 이 자료에는 없어요.</p><button type="button" class="mr">100개 더 보기</button><div class="src" data-s="o">{src(s)}</div></div>'''
def src(s): return f'기준일 {kd(s["base"])} · 공개일 {kd(s["published"])}<br>출처: <a href="{e(s["url"])}" target="_blank" rel="noopener">{e(s["source"])}</a>' + (f'<br>{e(s["note"])}' if s['note'] else '')
def ctable(c, w):
    sg = lambda v: f'<b class="{"up" if v > 0 else "dn"}">{v:+.2f}</b>'
    return f'<table class="ct"><thead><tr><th>종목명</th><th data-y="a">{c["a"]}년 말</th><th data-y="b">{c["b"]}년 말</th><th>변화(%p)</th></tr></thead><tbody data-c="{w}">' + ''.join(f'<tr><td><b>{e(r[0])}</b>' + (f'<small>{e(r[1])}</small>' if r[1] else '') + f'</td><td class="num">{r[2]:.2f}%</td><td class="num">{r[3]:.2f}%</td><td class="num">{sg(r[4])}</td></tr>' for r in c[w]) + '</tbody></table>'
def L(m): return load(IDX['nps'][m][0])
nk, ng = L('kr'), L('gl')
allk = [load(x) for x in IDX['nps']['kr']]; oldest = allk[-1]
H = json.loads((PUB / 'data/pension/nps-hist-kr.json').read_text(encoding='utf-8')); canon = lambda n: H['old'].get(n, n)
Y0, Y1 = H['years'][0], H['years'][-1]; h = lambda n: (H['rows'][n][0], H['rows'][n][-1])
top30 = set.intersection(*[{canon(r[1]) for r in d['rows'][:30]} for d in allk]); keep = [r[1] for r in nk['rows'] if canon(r[1]) in top30]
names = lambda d, n: ', '.join(r[1] for r in d['rows'][:n])
top10 = lambda d: sum(r[3] for r in d['rows'][:10]) / d['total'] * 100
w0, o0 = CH[f'kr-{Y0}-w'], CH[f'kr-{Y0}-o']; lst = lambda rs, n: ', '.join(f'{r[0]}({r[4]:+.2f}%p)' for r in rs[:n])
u13 = next(x for x in IDX['nps13f']['gl']); d13 = load(u13)
sh, hx = h('삼성전자'), h('SK하이닉스')
AG = [('nps-stocks', '국민연금')]
P = {'nps-stocks': dict(k='nps', h1='국민연금 주식 보유 순위', tag=f'국내 {nk["n"]:,}개·해외 {ng["n"]:,}개 종목',
 title=f'국민연금 주식 보유 순위 | {based(nk["base"])} 국내·해외 전 종목과 비중 변화',
 desc=f'국민연금 주식 보유 순위. {based(nk["base"])} 국내 1위 {nk["rows"][0][1]} {nk["rows"][0][3]/1e4:.1f}조 원, 해외 1위 {ng["rows"][0][1]} {ng["rows"][0][3]/1e4:.1f}조 원. 3년간 늘린 종목과 줄인 종목도 볼 수 있어요.',
 lead=f'{based(nk["base"])} 국민연금이 가장 많이 가진 국내 주식은 {nk["rows"][0][1]}({nk["rows"][0][3]/1e4:.1f}조 원), 해외 주식은 {ng["rows"][0][1]}({ng["rows"][0][3]/1e4:.1f}조 원)입니다. 전 종목을 이름으로 찾고, 3년 동안 무엇을 늘리고 줄였는지 볼 수 있어요.',
 g=[('', f'<p>국민연금은 해마다 연말 기준으로 국내·해외 주식 종목별 투자 현황을 공개합니다. {based(nk["base"])} 국내 주식은 {nk["n"]:,}개 종목에 {nk["total"]/1e4:.1f}조 원이고, 상위 10개가 {top10(nk):.1f}%를 차지합니다. 순서대로 {names(nk, 10)}입니다.</p><p>해외 주식은 {ng["n"]:,}개 종목에 {ng["total"]/1e4:.1f}조 원입니다. 상위 10개는 {names(ng, 10)}이고, 합쳐서 {top10(ng):.1f}%입니다.</p>'),
    (f'{Y0}년 말과 {Y1}년 말, 무엇이 달라졌나', f'<p>국내에서 비중이 가장 많이 늘어난 종목은 {lst(w0["up"], 5)} 순입니다. 반대로 {lst(w0["down"], 5)}은 비중이 줄었어요.</p><p>지분율로 보면 순서가 달라집니다. {lst(o0["up"], 5)}의 지분율이 많이 올랐고, {lst(o0["down"], 5)}은 내려갔습니다.</p>'),
    ('비중과 지분율은 뜻이 달라요', f'<p>비중은 국민연금 국내(해외) 주식 돈 가운데 그 종목이 차지하는 몫이라, 사지 않아도 주가가 오르면 커집니다. 지분율은 그 회사 주식 가운데 국민연금이 가진 몫이라 실제로 사고판 흔적에 더 가까워요.</p><p>SK하이닉스가 좋은 예입니다. 비중은 {Y0}년 말 {hx[0][1]:.2f}%에서 {Y1}년 말 {hx[1][1]:.2f}%로 뛰었지만, 지분율은 {hx[0][2]:.2f}%에서 {hx[1][2]:.2f}%로 거의 그대로예요. 더 산 것이 아니라 주가가 오른 영향이 컸다는 뜻입니다. 삼성전자는 거꾸로 비중이 {sh[0][1]:.2f}%에서 {sh[1][1]:.2f}%로 줄었는데 지분율은 {sh[0][2]:.2f}%에서 {sh[1][2]:.2f}%로 올랐습니다.</p>'),
    ('개인투자자가 이 자료를 쓰는 법', f'''<p class="warn"><b>실시간 매수 신호로 쓰면 안 됩니다.</b> 연말 보유 내역이 다음 해 8월에야 공개되기 때문에, 지금은 이미 팔았을 수도 있습니다. 아래 내용은 공시를 읽는 방법을 설명한 것이며 특정 종목의 매수·매도 권유가 아닙니다.</p>
<p><b>1. 우량주 후보를 추릴 때</b><br>한 해 순위보다 여러 해 계속 위에 있는지를 보세요. {Y0}·{Y0+1}·{Y1}년 말에 모두 국내 상위 30위 안에 든 종목은 {len(keep)}개입니다. {", ".join(keep)}이에요. 다만 국민연금은 시장 전체를 따라 큰 회사를 많이 담을 수밖에 없어서, 순위가 높다는 건 "회사가 크다"는 뜻에 가깝고 "앞으로 오른다"는 뜻은 아닙니다.</p>
<p><b>2. 비중이 늘어난 종목을 볼 때</b><br>비중과 지분율을 같이 보세요. 비중만 늘었으면 주가가 오른 것이고, 지분율까지 늘었으면 실제로 더 담았을 가능성이 큽니다. 유상증자, 자사주 소각, 분할·합병으로도 지분율이 움직이니 그 해 공시도 함께 확인해야 해요.</p>
<p><b>3. 배당과 안정성으로 좁힐 때</b><br>이 표에는 배당이나 실적 정보가 없습니다. 추린 후보마다 ① 최근 5년 동안 배당을 줄이거나 거른 적이 있는지 ② 번 돈에 비해 배당을 무리하게 주지 않는지(배당성향) ③ 빚이 급하게 늘지 않았는지(부채비율) ④ 영업이익이 꾸준한지를 금융감독원 전자공시(DART) 사업보고서에서 확인해 보세요. 받을 배당금은 <a href="/dividend">배당주 계산기</a>로, 여러 종목의 비율은 <a href="/rebalancing">리밸런싱 계산기</a>로 이어서 계산할 수 있어요.</p>'''),
    ('왜 이렇게 늦게 나오나요?', f'<p>종목별 내역은 연말 기준으로 정리해 다음 해 3분기에 공개합니다. {based(nk["base"])} 자료는 {kd(nk["published"])}에 기금운용본부 홈페이지에 올라왔으니 7개월 넘게 지난 숫자입니다.</p><p>미국에 상장된 주식만은 더 빨리 볼 수 있어요. 국민연금이 분기마다 미국 증권거래위원회에 13F 보고서를 내기 때문입니다. 해외 주식 탭에서 "{based(u13["base"])} (미국 상장)"을 누르면 {u13["n"]}개 종목, {d13["total"]/1e8:,.0f}억 달러의 내역이 나옵니다.</p>')],
 faq=[('국민연금이 가장 많이 가진 주식은 무엇인가요?', f'{based(nk["base"])} 기준 국내는 {nk["rows"][0][1]} {nk["rows"][0][3]:,}억 원, 해외는 {ng["rows"][0][1]} {ng["rows"][0][3]:,}억 원입니다.'),
  ('국민연금이 비중을 가장 많이 늘린 종목은?', f'{Y0}년 말과 {Y1}년 말을 비교하면 국내에서는 {w0["up"][0][0]}가 {w0["up"][0][2]:.2f}%에서 {w0["up"][0][3]:.2f}%로 가장 많이 늘었습니다. 평가액 1,000억 원 이상 종목 가운데 지분율이 가장 많이 오른 곳은 {o0["up"][0][0]}({o0["up"][0][2]:.2f}%→{o0["up"][0][3]:.2f}%)입니다.'),
  ('국민연금 보유 종목은 언제 새로 나오나요?', '종목별 전체 내역은 1년에 한 번, 다음 해 3분기에 나옵니다. 최근 3년은 모두 8월 중순까지 공개됐어요. 미국 상장 주식은 분기가 끝나고 45일 안에 나옵니다.'),
  ('해외 주식에 같은 회사가 두 번 나오는 이유는?', '알파벳 A주와 C주, 대만에 상장된 TSMC와 미국에 상장된 TSMC ADR처럼 종류가 다른 주식은 공시에서 따로 적기 때문입니다.'),
  ('국민연금을 따라 사도 되나요?', '권하지 않습니다. 공개 시점에는 이미 여러 달이 지나 있고, 국민연금은 수십 년을 보고 자산을 나눠 담기 때문에 개인과 목적이 달라요. 이 페이지는 공시를 보기 좋게 정리한 참고 자료이며 매수 권유가 아닙니다.')])}

CSS = '''<style>h1{word-break:keep-all}.ag{display:flex;flex-wrap:wrap;gap:6px;margin:14px 0 0}.ag a{padding:8px 14px;border:1.5px solid var(--line);border-radius:99px;color:var(--ink)!important;text-decoration:none;font-size:14px;font-weight:700}.ag a[aria-current]{border-color:var(--blue);color:var(--blue)!important;background:var(--blue2)}.yr{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 12px}.yr[hidden]{display:none}.yr button{font:inherit;font-size:14px;padding:7px 12px;min-height:40px;border-radius:10px;border:1.5px solid var(--line);background:#fff;color:var(--ink);cursor:pointer}.yr button[aria-pressed=true]{border-color:var(--blue);color:var(--blue);font-weight:700}.dly{margin:0 0 12px;padding:12px 14px;border-radius:12px;background:var(--blue2);color:#26509A;font-size:14.5px;line-height:1.6;word-break:keep-all}.hs{width:100%;height:50px;margin-top:12px;border:1.5px solid var(--line);border-radius:12px;padding:0 14px;font:inherit;font-size:16px;color:inherit;background:#fff}.hs:focus{outline:0;border-color:var(--blue)}.ht{font-size:15px;table-layout:fixed}.ht th{font-size:12.5px;color:var(--mute);font-weight:500;text-align:right;line-height:1.35;vertical-align:bottom}.ht td{text-align:right;vertical-align:top}.ht td:first-child,.ht th:first-child{width:42px;text-align:left;color:var(--mute)}.ht td:nth-child(2),.ht th:nth-child(2){text-align:left;overflow-wrap:anywhere;padding-right:6px}.ht b{word-break:keep-all}.ht small{display:block;color:var(--mute);font-size:12px;line-height:1.35}.ht th:nth-child(3){width:88px}.ht th:nth-child(4){width:70px}.ht th:nth-child(5){width:78px}.nm{font:inherit;font-weight:700;color:inherit;background:none;border:0;padding:0;text-align:left;cursor:pointer;word-break:keep-all;text-decoration:underline;text-decoration-color:#bcd3fb;text-underline-offset:4px}.tip{margin:8px 0 0;color:var(--mute);font-size:13px}.ht tr.dt td{padding:0 0 12px;border-top:0;color:inherit;width:auto}.dt div{background:#f5f8fd;border-radius:12px;padding:10px 12px}.dt p{margin:0;font-size:13.5px;color:var(--mute);line-height:1.6;text-align:left}.dt table{margin:0;font-size:13.5px;table-layout:auto}.dt th,.dt td:first-child,.dt th:first-child{width:auto!important}.dt td:nth-child(2),.dt th:nth-child(2){text-align:right!important;padding-right:0!important}.dt tr td{padding:6px 0!important;border-top:1px solid var(--line)!important}.ct{font-size:15px;table-layout:fixed;margin-top:8px}.ct th{font-size:12.5px;color:var(--mute);font-weight:500;text-align:right}.ct td{text-align:right;vertical-align:top}.ct td:first-child,.ct th:first-child{text-align:left;overflow-wrap:anywhere;padding-right:6px}.ct b{word-break:keep-all}.ct small{display:block;color:var(--mute);font-size:12px;line-height:1.35}.ct th:nth-child(2),.ct th:nth-child(3){width:76px}.ct th:nth-child(4){width:76px}.up{color:#d6303a}.dn{color:var(--blue)}#ch h3{font-size:18px;margin:22px 0 0}.pg-guide .warn{padding:14px 16px;border-radius:12px;background:#fff4f4;border:1.5px solid #f0b6b8;color:#8f1d23}.mr{width:100%;min-height:48px;margin-top:14px;border:1.5px solid var(--blue);border-radius:12px;background:#fff;color:var(--blue);font:inherit;font-weight:700;cursor:pointer}.nf{text-align:center;color:var(--mute)}.src a{color:var(--blue)}@media(max-width:375px){.sum b{font-size:14.5px!important;letter-spacing:-.8px}}@media(max-width:520px){.sum{grid-template-columns:.85fr 1.1fr 1fr;gap:6px}.sum div{padding:9px 8px}.sum b{font-size:16px;white-space:nowrap}.sum span{font-size:12px;white-space:nowrap}.ht,.ct{font-size:14px}.ct th:nth-child(2),.ct th:nth-child(3){width:66px}.ct th:nth-child(4){width:64px}.tabs{gap:6px}.tabs button{padding:10px 13px;font-size:14.5px}.ht td:first-child,.ht th:first-child{width:30px}.ht th:nth-child(3){width:62px}.ht th:nth-child(4){width:64px}.ht th:nth-child(5){width:60px}}</style>'''
IC = '<i><svg viewBox="0 0 24 24"><path d="M4 19h16M7 15v-3M11 15V8M15 15v-5M19 15V6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></i>'
def J(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False).replace('</', '<\\/') + '</script>'
def one(pat, rep, s, n=1):
    s2, k = re.subn(pat, lambda m: rep, s, flags=re.S); assert k >= 1, pat; return s2
def J(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False).replace('</', '<\\/') + '</script>'
def one(pat, rep, s, n=1):
    s2, k = re.subn(pat, lambda m: rep, s, flags=re.S); assert k >= 1, pat; return s2
for slug, p in P.items():
    url = f'https://punddon.com/{slug}'; ti, de = e(p['title']), e(p['desc']); sets = IDX[p['k']]
    kr, gl = sets['kr'], sets['gl'] + [u13]; first = 'kr'
    head, rest = T.split('<body>', 1)
    head = one(r'<title>.*?</title>', f'<title>{ti}</title>', head)
    for a in ('name="description"', 'property="og:description"'): head = one(rf'<meta {a} content="[^"]*">', f'<meta {a} content="{de}">', head)
    head = one(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{ti}">', head)
    faq = J({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in p['faq']]})
    d0 = load((kr or gl)[0]); lst = J({'@context': 'https://schema.org', '@type': 'ItemList', 'name': f'{p["h1"]} ({based(d0["base"])})', 'itemListOrder': 'https://schema.org/ItemListOrderDescending', 'numberOfItems': min(30, d0['n']), 'itemListElement': [{'@type': 'ListItem', 'position': r[0], 'name': f'{r[1]} ' + (f'{r[3]/1e8:.1f}억 달러' if d0['unit'] == 'USD' else f'{r[3]:,}억 원')} for r in d0['rows'][:30]]})
    ld = re.findall(r'<script type="application/ld\+json">.*?</script>', head, re.S); assert len(ld) == 3
    g = json.loads(re.search(r'>(.*)<', ld[2], re.S)[1]); w = next(x for x in g['@graph'] if x['@type'] == 'WebPage')
    w.update({'@id': url + '#page', 'url': url, 'name': p['title'], 'description': p['desc'], 'dateModified': DAY}); w['primaryImageOfPage']['url'] = f'https://punddon.com/og/{slug}.png'
    w['breadcrumb']['itemListElement'][1].update({'name': p['h1'], 'item': url})
    head = head.replace(ld[0], faq).replace(ld[1], lst).replace(ld[2], J(g))
    head = head.replace('</head>', CSS + '</head>')
    top = rest[:rest.index('<div class="band"')]; fav = re.search(r'<div class="pd-meta">.*?</div>', rest, re.S)[0]
    nav = rest[rest.index('<nav aria-label="다른 계산기"'):rest.index('</nav>', rest.index('<nav aria-label="다른 계산기"')) + 6]
    tail = rest[rest.rindex('</script>', 0, rest.index('<script src="/pd.js')) + 9:]
    dock = re.search(r'<div class="dock">.*?</div>', rest, re.S)[0]; foot = re.search(r'<footer>.*?</footer>', rest, re.S)[0]
    dock = one(r'<span>.*?</span>', '<span>푼돈으로 모으는 이야기가 궁금하다면</span>', dock)
    foot = one(r'</nav>.*?<br>©', '</nav>공시 자료를 옮겨 정리한 참고용 페이지이며 투자 권유가 아닙니다. 투자 판단과 책임은 본인에게 있습니다.<br>©', foot)
    ag = ''
    tabs = ''.join(f'<button type="button" data-t="{m}" aria-pressed="{str(m == first).lower()}">{n}</button>' for m, n in (('kr', '국내 주식'), ('gl', '해외 주식'), ('ch', '비중 변화')))
    chp = f'''<div class="pn" id="ch" hidden><div class="yr" role="group" data-g="m" aria-label="국내·해외"><button type="button" data-v="kr" aria-pressed="true">국내</button><button type="button" data-v="gl" aria-pressed="false">해외</button></div><div class="yr" role="group" data-g="a" aria-label="비교 기간">{"".join(f'<button type="button" data-v="{y}" aria-pressed="{str(y == Y0).lower()}">{y}→{Y1}년 말</button>' for y in H["years"][:-1])}</div><div class="yr" role="group" data-g="w" aria-label="비교 기준"><button type="button" data-v="w" aria-pressed="true">비중</button><button type="button" data-v="o" aria-pressed="false">지분율</button></div><p class="dly" data-s="cd">비중은 주가가 오르기만 해도 늘어납니다. 실제로 더 샀는지는 지분율로 바꿔서 확인해 보세요.</p><h3>늘어난 종목 20</h3>{ctable(w0, "up")}<h3>줄어든 종목 20</h3>{ctable(w0, "down")}<div class="src"><span data-s="cn">두 시점에 모두 있고 어느 한쪽이라도 평가액 {w0["min"]:,}억 원 이상인 {w0["n"]}개 종목을 비교했습니다.</span><br>새로 상장했거나 사라진 종목은 빠져 있고, 회사 이름이 바뀐 종목은 이어서 계산했습니다. 증자·분할·합병으로도 숫자가 달라질 수 있어요.<br>출처: <a href="https://fund.nps.or.kr/impa/edwmpblnt/getOHEF0001M0.do?cat=YEA" target="_blank" rel="noopener">국민연금기금운용본부 연간공시</a> (공개일 {", ".join(x["published"] for x in reversed(kr))})</div></div>'''
    body = f'''<div class="band" style="padding-bottom:8px"> <h1>{e(p["h1"])}</h1>{fav} <p class="lead">{e(p["lead"])}</p> <span class="dday">{e(p["tag"])}</span>{ag} </div> <div class="band" style="padding-top:16px"> <div class="card"> <div class="tabs" id="tabs" role="group" aria-label="국내·해외 고르기">{tabs}</div>{panel("kr", kr, True)}{panel("gl", gl, False)}{chp}</div> </div>'''
    secs = ''.join((f'<h3>{e(h)}</h3>' if h else '') + t for h, t in p['g'])
    guide = f'''<section class="pg-guide" id="guide"><div><h2>{e(p["h1"])} 정리</h2><p class="pg-up">최종 업데이트 {kd(DAY)} · 푼돈투자자의 돈계산기</p> {secs}<h3>자주 묻는 질문</h3>{"".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in p["faq"])}</div></section>'''
    li = ''.join(f'<li><a href="{e(s["url"])}" target="_blank" rel="noopener">{e(s["source"])}</a> — 기준일 {s["base"]}, 공개일 {s["published"]}</li>' for s in kr + gl)
    svg = re.search(r'<h2 id="pd-src-h">(<svg.*?</svg>)', rest, re.S)[1]; svg2 = re.search(r'<h2 id="pd-rel-h">(<svg.*?</svg>)', rest, re.S)[1]
    source = f'''<section class="pd-src" id="pd-src" aria-labelledby="pd-src-h"><div><h2 id="pd-src-h">{svg}근거와 기준일</h2><dl><dt>근거·출처</dt><dd><ul>{li}</ul></dd><dt>최종 업데이트</dt><dd>{kd(DAY)}</dd></dl><p>평가액·비중·지분율은 공시 원문 숫자를 그대로 옮겼습니다. 미국 상장 자료의 비중은 신고된 평가액 합계로 나눠 계산했고, 해외 종목의 한글 이름은 보기 쉽게 붙였어요. 새 공시가 나오면 표와 이 기준일을 함께 고칩니다.</p></div></section>'''
    rel = [('dividend', '배당주 계산기', '종목과 금액을 넣어 받을 배당금 계산'), ('rebalancing', '리밸런싱 계산기', '목표 비율에 맞춰 얼마를 사고팔지'), ('overseas-stock-tax', '해외주식 양도세 계산기', '판 이익에서 낼 세금 미리 보기')]
    related = f'<section class="pd-rel" aria-labelledby="pd-rel-h"><h2 id="pd-rel-h">{svg2}이것도 같이 보세요</h2><div>' + ''.join(f'<a href="/{s}">{IC}<span><b>{n}</b><small>{t}</small></span><em>›</em></a>' for s, n, t in rel) + '</div></section>'
    out = head + '<body>' + top + body + ' ' + guide + ' ' + source + related + nav + ' ' + foot + ' ' + dock + ' <script src="/stocks.js?v=2" defer></script>' + tail
    out = out.replace('https://punddon.com/car-sales-ranking', url).replace('https://punddon.com/og/car-sales-ranking.png', f'https://punddon.com/og/{slug}.png')
    assert 'car-sales-ranking' not in re.sub(r'<nav aria-label="다른 계산기".*?</nav>', '', out, flags=re.S), slug
    (PUB / f'{slug}.html').open('w', encoding='utf-8', newline='').write(out); print(slug, len(out), p['title'], len(p['desc']))
