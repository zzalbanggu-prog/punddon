"""public-salary.html 만들기 + 사이트 목록 등록. 틀은 nps-stocks.html 을 쓴다.
사용: python3 tools/alio/make_page.py <javascript-obfuscator 실행 파일>"""
import html, json, re, subprocess, sys, hashlib, tempfile, os
from pathlib import Path
HERE = Path(__file__).resolve().parent; PUB = HERE.parents[1] / 'public'; sys.path.insert(0, str(HERE))
from net import net
DAY = '2026-12-25'; KD = '2026년 12월 25일'; SLUG = 'public-salary'; URL = f'https://punddon.com/{SLUG}'
e = lambda s: html.escape(s, quote=True)
rd = lambda f: (PUB / f).open(encoding='utf-8', newline='').read()
def wr(f, s): (PUB / f).open('w', encoding='utf-8', newline='').write(s)
def J(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False).replace('</', '<\\/') + '</script>'
def one(pat, rep, s):
    s2, k = re.subn(pat, lambda m: rep, s, flags=re.S); assert k >= 1, pat; return s2
raw = (PUB / 'data/public-salary.json').read_bytes(); R = json.loads(raw)['rows']; VER = hashlib.md5(raw).hexdigest()[:8]
T = ['공기업', '준정부기관', '기타공공기관']; man = lambda k: f'{int(k / 10 + .5):,}'
pay = sorted(R, key=lambda r: (-r[5][4], r[0])); st = sorted([r for r in R if r[6][4]], key=lambda r: (-r[6][4], r[0]))
g = lambda r: (r[5][4] / r[5][3] - 1) * 100 if r[5][4] and r[5][3] else None
pub = [r for r in pay if r[1] == 0]; pst = [r for r in st if r[1] == 0]; n = len(R)
by = {r[0]: r for r in R}; kep = by['한국전력공사']
TITLE = f'공기업 연봉 순위·공공기관 초봉 순위 | 2025년 결산 {n}곳 조회'
DESC = f'공기업 연봉 순위와 공공기관 초봉 순위를 2025년 결산 공시 {n}곳으로 조회하는 무료 페이지입니다. 5년 추이와 세후 월급까지 비교하세요.'
H1 = '공공기관·공기업 연봉 순위'; assert len(DESC) <= 100, len(DESC)
won = lambda k: f'{net(k * 1000) / 1e4:,.0f}'
FAQ = [
 ('공기업 중 연봉이 가장 높은 곳은 어디인가요?', f'2025년 결산 기준 공기업 {len(pub)}곳 가운데 {pub[0][0]}이 {man(pub[0][5][4])}만 원으로 가장 높고, {pub[1][0]}({man(pub[1][5][4])}만 원)와 {pub[2][0]}({man(pub[2][5][4])}만 원)이 뒤를 잇습니다. 전체 공공기관으로 넓히면 {pay[0][0]}({man(pay[0][5][4])}만 원)가 1위입니다.'),
 ('공공기관 신입 초봉이 가장 높은 곳은 어디인가요?', f'2025년 신입사원 초임은 {st[0][0]}이 {man(st[0][6][4])}만 원으로 가장 높고, {st[1][0]}({man(st[1][6][4])}만 원)과 {st[2][0]}({man(st[2][6][4])}만 원) 순입니다. 공기업만 보면 {pst[0][0]}({man(pst[0][6][4])}만 원)이 1위입니다. 초임에 성과상여금을 넣는 기관과 넣지 않는 기관이 섞여 있어 상세 보기에서 함께 확인하는 게 좋습니다.'),
 ('순위에 나온 평균연봉이 실제로 받는 월급과 다른 이유는?', f'평균연봉은 근속이 긴 직원까지 합친 1인당 평균이고 수당과 성과상여금이 들어 있습니다. 한국전력공사는 2025년 평균연봉 {man(kep[5][4])}만 원 가운데 성과상여금이 {man(kep[7][4])}만 원입니다. 성과상여금은 경영평가 결과에 따라 해마다 바뀌고 매달 나눠 받는 돈도 아니어서, 신입 지원자라면 초봉을 기준으로 보는 편이 맞습니다.')]
row = lambda i, r: f'<tr><td class="num">{i}</td><td><button type="button" class="nm" aria-expanded="false" data-k="{e(r[0])}">{e(r[0])}</button><small>{T[r[1]]}{" · 부설" if r[4] else ""}</small></td><td class="num on">{man(r[5][4])}</td><td class="num">{man(r[6][4]) if r[6][4] else "<span class=na>미공시</span>"}</td><td class="num">' + (lambda v: '<span class="na">미공시</span>' if v is None else '0.0%' if f'{abs(v):.1f}' == '0.0' else f'<b class="{"up" if v > 0 else "dn"}">{"+" if v > 0 else "-"}{abs(v):.1f}%</b>')(g(r)) + '</td></tr>'
rank = {}; prev = None
for i, r in enumerate(pay):
    rank[r[0]] = rank[pay[i - 1][0]] if i and pay[i - 1][5][4] == r[5][4] else i + 1
CSS = '''<style>.kbtn{display:grid;gap:8px;margin:0 0 10px}.kbtn button{font:inherit;font-size:14.5px;font-weight:700;letter-spacing:-.4px;min-height:44px;padding:8px 4px;border-radius:12px;border:1.5px solid var(--line);background:#fff;color:var(--ink);cursor:pointer;white-space:nowrap}.kbtn button[aria-pressed=true]{border-color:var(--blue);background:var(--blue);color:#fff}#ft{grid-template-columns:.8fr 1fr 1.3fr 1.45fr}#so{grid-template-columns:1fr 1fr 1.15fr}#so button[aria-pressed=true]{background:var(--blue2);color:#26509A}.na{color:var(--mute);font-size:12.5px;font-weight:400;letter-spacing:-.5px}.ht td.on{font-weight:800}.ht th:nth-child(3){width:86px}.ht th:nth-child(4){width:86px}.ht th:nth-child(5){width:78px}.dt h4{margin:16px 0 6px;font-size:14.5px;letter-spacing:-.3px}.dt .mt{color:var(--ink)}.dt .wn{margin-top:8px;padding:8px 10px;border-radius:8px;background:#fff7e0;color:#5f4700}.dt .fx{margin-top:8px;font-size:13px}.dt table td:nth-child(2){display:flex;align-items:center;gap:8px;justify-content:flex-end}.dt table th{padding:0 0 4px;border:0}.dt table th:first-child{width:46px!important}.dt table td:nth-child(3),.dt table th:nth-child(3){width:82px!important}.tr{flex:1;height:10px;border-radius:5px;background:#e3e9f4;overflow:hidden}.tr i{display:block;height:100%;background:var(--blue);border-radius:5px}.mxb{display:flex;height:16px;border-radius:8px;overflow:hidden;padding:0!important;gap:2px;background:#fff!important}.c0{background:#26509A}.c1{background:#7fa6e0}.c2{background:#ffc93c}.c3{background:#a9b3c4}.lg{list-style:none;margin:8px 0 0;padding:0;font-size:13.5px;text-align:left}.lg li{display:flex;align-items:center;gap:6px;padding:3px 0}.lg i{width:11px;height:11px;border-radius:3px;flex:none}.lg span{margin-left:auto;color:var(--mute)}.dt dl{margin:0;font-size:14px}.dt dl div{display:flex;justify-content:space-between;gap:10px;padding:6px 0;border-top:1px solid var(--line);border-radius:0;background:none}.dt dd{margin:0;font-weight:700}.ad{width:100%;min-height:44px;margin-top:12px;border:1.5px solid var(--blue);border-radius:12px;background:#fff;color:var(--blue);font:inherit;font-size:15px;font-weight:700;cursor:pointer}#cmp{scroll-margin-top:12px;margin-top:18px}#cmp h2{font-size:21px;letter-spacing:-.6px;margin:0 0 4px}.cg{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px;margin-top:12px}.ci{position:relative}.ci input{width:100%;height:48px;border:1.5px solid var(--line);border-radius:12px;padding:0 10px;font:inherit;font-size:16px;letter-spacing:-.4px;text-align:left;color:inherit;background:#fff}.ci .sg{position:absolute;z-index:5;top:52px;left:0;right:0;box-shadow:0 8px 24px rgba(20,45,100,.16)}.ci:last-child .sg{left:auto}.ci .sg{width:max(100%,250px)}.ci .sg button{font-size:14.5px;word-break:keep-all}.sy{margin:12px 0 0;font-weight:700;line-height:1.6;word-break:keep-all}#cmp table{table-layout:fixed;margin-top:10px;font-size:15px}#cmp th{font-size:14px;text-align:right;vertical-align:bottom;border-top:0;word-break:keep-all;overflow-wrap:anywhere;line-height:1.35;padding-left:6px}#cmp td{text-align:right;padding:9px 0}#cmp td:first-child,#cmp th:first-child{width:92px;text-align:left;color:var(--mute);font-size:13.5px;line-height:1.35}#cmp td.w{color:#26509A;font-weight:800}.gt{font-size:15px;table-layout:fixed}.gt th{font-size:13px;color:var(--mute);font-weight:500;text-align:right}.gt td{text-align:right}.gt td:first-child,.gt th:first-child{text-align:left}.gt.r td:first-child,.gt.r th:first-child{width:34px}.gt.r td:nth-child(2),.gt.r th:nth-child(2){text-align:left;word-break:keep-all}.gt.r th:last-child{width:96px}@media(max-width:520px){.kbtn{gap:6px}.kbtn button{font-size:13.5px;letter-spacing:-.7px;padding:8px 2px}.ht{font-size:14.5px}.ht td:first-child,.ht th:first-child{width:30px}.ht th:nth-child(3){width:58px}.ht th:nth-child(4){width:56px}.ht th:nth-child(5){width:58px}.dt div{padding:10px}#cmp td:first-child,#cmp th:first-child{width:80px}}</style>'''
Tm = rd('nps-stocks.html'); head, rest = Tm.split('<body>', 1)
head = one(r'<title>.*?</title>', f'<title>{e(TITLE)}</title>', head)
for a in ('name="description"', 'property="og:description"'): head = one(rf'<meta {a} content="[^"]*">', f'<meta {a} content="{e(DESC)}">', head)
head = one(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(TITLE)}">', head)
ld = re.findall(r'<script type="application/ld\+json">.*?</script>', head, re.S); assert len(ld) == 3
gr = json.loads(re.search(r'>(.*)<', ld[2], re.S)[1]); w = next(x for x in gr['@graph'] if x['@type'] == 'WebPage')
w.update({'@id': URL + '#page', 'url': URL, 'name': TITLE, 'description': DESC, 'dateModified': DAY}); w['primaryImageOfPage']['url'] = f'https://punddon.com/og/{SLUG}.png'
w['breadcrumb']['itemListElement'][1].update({'name': H1, 'item': URL})
gr['@graph'].append({'@type': 'WebApplication', 'name': '공기업 연봉 순위 조회', 'url': URL, 'applicationCategory': 'FinanceApplication', 'operatingSystem': 'All', 'inLanguage': 'ko', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'KRW'}})
faq = J({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]})
lst = J({'@context': 'https://schema.org', '@type': 'ItemList', 'name': '공공기관·공기업 평균연봉 순위 (2025년 결산)', 'itemListOrder': 'https://schema.org/ItemListOrderDescending', 'numberOfItems': 30, 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': f'{r[0]} {man(r[5][4])}만 원'} for i, r in enumerate(pay[:30])]})
head = head.replace(ld[0], faq).replace(ld[1], lst).replace(ld[2], J(gr)).replace('https://punddon.com/nps-stocks', URL).replace('/og/nps-stocks.png', f'/og/{SLUG}.png')
head = head.replace('</head>', CSS + '</head>')
top = rest[:rest.index('<div class="band"')]; fav = re.search(r'<div class="pd-meta">.*?</div>', rest, re.S)[0]
ni = rest.index('<nav aria-label="다른 계산기"'); nav = rest[ni:rest.index('</nav>', ni) + 6]
dock = re.search(r'<div class="dock">.*?</div>', rest, re.S)[0]; foot = re.search(r'<footer>.*?</footer>', rest, re.S)[0]
foot = one(r'</nav>.*?<br>©', '</nav>알리오 공시를 옮겨 정리한 참고용 페이지입니다. 지원·이직 전에는 기관 채용공고와 공시 원문을 확인하세요.<br>©', foot)
svg = re.search(r'<h2 id="pd-src-h">(<svg.*?</svg>)', rest, re.S)[1]; svg2 = re.search(r'<h2 id="pd-rel-h">(<svg.*?</svg>)', rest, re.S)[1]
tail = '<script src="/pd.js" defer></script><script src="/dock.js?v=1" defer></script><script src="/pwa.js" defer></script></body> </html>'
assert rest.rstrip().endswith(tail), rest[-300:]
btn = lambda a, L: ''.join(f'<button type="button" data-{a}="{v}" aria-pressed="{"true" if i == 0 else "false"}">{t}</button>' for i, (v, t) in enumerate(L))
body = f'''<div class="band" style="padding-bottom:8px"> <h1>{H1}</h1>{fav} <p class="lead">2025년 결산 기준 평균연봉 1위는 전체 공공기관에서 {pay[0][0]}({man(pay[0][5][4])}만 원), 공기업에서 {pub[0][0]}({man(pub[0][5][4])}만 원)입니다. 가고 싶은 기관을 찾아 초봉과 세후 월급까지 비교해 보세요.</p> <span class="dday">공공기관 {n}곳 (부설기관 {sum(bool(r[4]) for r in R)}곳 포함)</span><p class="bd"><span><b>알리오</b> 2025년 결산 공시 기준</span><span>일반정규직 · 무기계약직 미포함</span></p> </div> <div class="band" style="padding-top:16px"> <div class="card" id="ps"> <div class="kbtn" id="ft" role="group" aria-label="기관 유형">{btn('t', [(-1, '전체'), (0, '공기업'), (1, '준정부기관'), (2, '기타공공기관')])}</div><div class="kbtn" id="so" role="group" aria-label="정렬">{btn('s', [('a', '평균연봉순'), ('s', '신입초봉순'), ('g', '전년 대비 상승순')])}</div><input class="hs" type="search" aria-label="기관 이름 찾기" placeholder="기관 이름 찾기 (예: 한전, 코레일)" autocomplete="off"><p class="ln" aria-live="polite">전체 {n}곳 중 상위 50곳</p><p class="tip">이름을 누르면 5년 추이·성과급·세후 월급이 나와요.</p><table class="ht"><thead><tr><th>순위</th><th>기관명</th><th>평균연봉<br>(만원)</th><th>초봉<br>(만원)</th><th>연봉<br>전년 대비</th></tr></thead><tbody>{"".join(row(rank[r[0]], r) for r in pay[:50])}</tbody></table><p class="nf" hidden>찾는 기관이 없어요. 줄임말 대신 정식 이름으로 찾아보세요.</p><button type="button" class="mr">100곳 더 보기</button></div> <div class="card" id="cmp"><h2>두 기관 연봉 비교</h2><p class="tip">이름 칸을 눌러 기관을 바꿔 보세요.</p><div class="cg"><div class="ci"><input type="text" aria-label="첫 번째 기관" value="한국전력공사" autocomplete="off"><div class="sg" hidden></div></div><div class="ci"><input type="text" aria-label="두 번째 기관" value="한국수력원자력" autocomplete="off"><div class="sg" hidden></div></div></div><p class="sy" aria-live="polite"></p><table></table></div> </div>'''
OFF = [('전체', 73769, 71638, 40316), ('공기업', 89052, 85955, 43467), ('준정부기관', 76105, 73909, 41927), ('기타공공기관', 71493, 69478, 39580)]
bon = sum(r[8] > 0 for r in R); o100 = sum(r[5][4] >= 100000 for r in R)
both = len({r[0] for r in pub[:10]} & {r[0] for r in pst[:10]})
guide = f'''<section class="pg-guide" id="guide"><div><h2>공기업 연봉 순위와 공공기관 초봉 순위, 이렇게 보세요</h2><p class="pg-up">최종 업데이트 {KD} · 푼돈투자자의 돈계산기</p><h3>기관 유형별 평균연봉과 초봉</h3><p>2025년 전체 공공기관의 직원 평균보수는 7,376.9만 원, 신입사원 평균초임은 4,031.6만 원입니다. 공기업 평균연봉은 8,905.2만 원으로 전체보다 1,528.3만 원 높지만 초봉 차이는 315.1만 원에 그칩니다.</p><table class="gt"><thead><tr><th>유형</th><th>평균연봉<br>(만원)</th><th>초봉<br>(만원)</th><th>연봉<br>전년 대비</th></tr></thead><tbody>{"".join(f'<tr><td>{a}</td><td class="num">{man(b)}</td><td class="num">{man(d)}</td><td class="num">+{(b / c - 1) * 100:.1f}%</td></tr>' for a, b, c, d in OFF)}</tbody></table><p class="src">알리오 주요통계(2025년 12월 말 기준)에 나온 값입니다.</p><h3>공기업 신입 초봉 순위 10곳</h3><table class="gt r"><thead><tr><th>순위</th><th>기관명</th><th>초봉(만원)</th></tr></thead><tbody>{"".join(f'<tr><td class="num">{i + 1}</td><td>{e(r[0])}</td><td class="num">{man(r[6][4])}</td></tr>' for i, r in enumerate(pst[:10]))}</tbody></table><p>평균연봉 상위 10곳과 초봉 상위 10곳에 모두 들어가는 공기업은 {both}곳입니다. 평균연봉에는 근속 기간과 직급 구성이 섞여 있어서, 오래 다닌 직원이 많은 기관일수록 높게 나옵니다. 그래서 신입으로 지원한다면 평균연봉보다 초봉과 평균 근속을 먼저 보는 게 낫습니다.</p><h3>성과급은 해마다 달라집니다</h3><p>공시된 평균연봉에는 기본급, 수당, 성과상여금, 급여성 복리후생비가 모두 들어 있습니다. 한국전력공사의 평균연봉은 2023년 {man(kep[5][2])}만 원에서 2025년 {man(kep[5][4])}만 원으로 뛰었는데, 2025년 금액 중 성과상여금이 {man(kep[7][4])}만 원입니다. 경영평가 등급이 내려가면 다음 해 연봉도 줄 수 있으니 한 해 순위만 보지 말고 5년 추이를 같이 확인해 보세요.</p><p>초봉도 기준이 똑같지는 않습니다. {n}곳 중 {bon}곳은 초임에 성과상여금을 넣어 공시했습니다. 상세 보기에서 그 금액을 따로 적어 두었습니다.</p><h3>세후 월급은 이렇게 계산했어요</h3><p>연봉을 12로 나눈 월급에서 2026년 근로자 부담 보험료(국민연금 4.75%, 건강보험 3.595%, 장기요양은 건강보험료의 13.14%, 고용보험 0.9%)와 근로소득 간이세액표의 소득세, 지방소득세를 뺐습니다. 국민연금은 월 659만 원까지만 매깁니다. 전체 평균 초봉 4,031.6만 원이면 월 약 {won(40316)}만 원, 공기업 평균연봉 8,905.2만 원이면 월 약 {won(89052)}만 원입니다.</p><p>부양가족 없는 1인, 비과세 수당 0원으로 본 추정치입니다. 실제로는 성과급이 몇 번에 나뉘어 나오고 식대 같은 비과세 항목도 있어 매달 받는 금액이 다릅니다.</p><h3>볼 때 주의할 점</h3><p>일반정규직 기준이며 무기계약직과 임원은 들어 있지 않습니다. 공시가 없는 값은 추정하지 않고 "미공시"로 두었습니다. 대한석탄공사(전년 대비 {g(by["대한석탄공사"]):.1f}%)처럼 전년과 크게 달라진 기관은 급여표보다 인원이나 근무 기간 변화의 영향일 수 있어 상세 보기에 안내를 붙였습니다. 알리오에 있는 2026년 숫자는 결산이 아니라 예산이라 순위에 쓰지 않았습니다.</p><h3>자주 묻는 질문</h3>{"".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)}</div></section>'''
A = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
source = f'''<section class="pd-src" id="pd-src" aria-labelledby="pd-src-h"><div><h2 id="pd-src-h">{svg}근거와 기준일</h2><dl><dt>근거·출처</dt><dd><ul><li>{A('https://www.alio.go.kr/statistics/statisticsDownload.do', '알리오(ALIO) 통계 다운로드 「직원 평균보수」·「임직원수」')} — 2025년 결산, {KD} 내려받음</li><li>{A('https://www.alio.go.kr/statistics/employeeAvg.do', '알리오 주요통계 「직원 평균보수·신입사원 평균초임」')} — 2025년 12월 말 기준</li><li>{A('https://www.data.go.kr/data/15087793/fileData.do', '공공데이터포털 「재정경제부_공공기관 직원 평균보수 현황」')} — 이용허락범위 제한 없음</li><li>소득세법 시행령 별표 2 근로소득 간이세액표(2026년 2월 27일 개정), 2026년 4대보험 근로자 부담률</li></ul></dd><dt>최종 업데이트</dt><dd>{KD}</dd></dl><p>기관별 숫자는 천원 단위 공시를 만원으로 반올림했고, 순위는 천원 단위로 매겼습니다. 기관명에서 (주)·재단법인 같은 표기는 뺐습니다. 내려받은 파일로 평균을 다시 내면 평균연봉은 공식 통계와 0.03% 안에서 같고, 신입초봉 전체 평균은 약 11만 원(0.3%) 낮습니다. 알리오 파일은 공시가 정정되면 바뀝니다.</p></div></section>'''
IC = '<i><svg viewBox="0 0 24 24"><path d="M4 19h16M7 15v-3M11 15V8M15 15v-5M19 15V6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></i>'
rel = [('childcare-time', '공무원 육아시간 계산기', '하루 2시간의 값어치를 돈으로'), ('night-pay', '야간수당 계산기', '교대근무 야간·연장·휴일 가산'), ('pension-tax-credit', '연금저축·IRP 세액공제 계산기', '연말정산 때 돌려받을 금액')]
related = f'<section class="pd-rel" aria-labelledby="pd-rel-h"><h2 id="pd-rel-h">{svg2}이것도 같이 보세요</h2><div>' + ''.join(f'<a href="/{s}">{IC}<span><b>{a}</b><small>{t}</small></span><em>›</em></a>' for s, a, t in rel) + '</div></section>'
js = (HERE / 'page.js').read_text(encoding='utf-8').replace('__V__', VER).replace('window.__net=net;\n', '')
with tempfile.TemporaryDirectory() as d:
    (Path(d) / 'a.js').write_text(js, encoding='utf-8')
    subprocess.run([sys.argv[1], f'{d}/a.js', '--output', f'{d}/b.js', '--compact', 'true', '--string-array', 'true', '--string-array-encoding', 'base64', '--string-array-threshold', '1', '--seed', '1225'], check=True, stdout=subprocess.DEVNULL)
    ob = (Path(d) / 'b.js').read_text(encoding='utf-8'); assert '</script' not in ob
self_pill = re.search(r'<a href="/public-salary"[^>]*>.*?</a>', nav)
if self_pill: nav = nav.replace(self_pill[0], '')
if '/nps-stocks' not in nav: nav = nav.replace('<a href="/gift-tax"', re.search(r'<a href="/schd"[^>]*>', nav)[0].replace('/schd', '/nps-stocks') + '국민연금 보유 순위</a><a href="/gift-tax"', 1)
wr(f'{SLUG}.html', head + '<body>' + top + body + ' ' + guide + ' ' + source + related + nav + ' ' + foot + ' ' + dock + ' <script>' + ob + '</script> ' + tail)

# ---- 사이트 목록 등록 (두 번 돌려도 한 번만 들어감)
SM = '공공기관 355곳 평균연봉·초봉·세후 월급 비교'; SM = SM.replace('355', str(n))
ic = '<i><svg viewBox="0 0 24 24"><path d="M4 20h16M6 20V9l6-4 6 4v11M10 20v-4h4v4M9.5 11.5h.01M14.5 11.5h.01" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg></i>'
kw = '공공기관 공기업 연봉 순위 공기업 연봉 순위 공공기관 초봉 순위 공기업 초봉 신입 초임 알리오 평균보수 한전 코레일 한수원 준정부기관 취업 취준 실수령액 성과급'
n_p = 0
for f in sorted(PUB.rglob('*.html')):
    p = str(f.relative_to(PUB)); s = rd(p)
    if p == f'{SLUG}.html': continue
    o = s
    if p in ('index.html', '404.html', 'about.html'):
        if f'href="/{SLUG}"' not in s:
            m = re.search(r'<a class="li" href="/unemployment-benefit".*?</a>', s, re.S)
            dk = f' data-k="{kw}"' if 'data-k=' in m[0] else ''
            s = s.replace(m[0], m[0] + f'<a class="li" href="/{SLUG}"{dk}>{ic}<span><b>공기업·공공기관 연봉 순위</b><small>{SM}</small></span><em>›</em></a>', 1)
    elif 'aria-label="다른 계산기"' in s and f'href="/{SLUG}"' not in s:
        i = s.index('aria-label="다른 계산기"'); t = s[i:]
        m = re.search(r'<a ([^>]*)href="/(unemployment-benefit|night-pay)"([^>]*)>[^<]*</a>(?!<a [^>]*href="/unemployment-benefit")', t)
        assert m, p; s = s[:i] + t.replace(m[0], m[0] + f'<a {m[1]}href="/{SLUG}"{m[3]}>공공기관 연봉 순위</a>', 1)
    if s != o: wr(p, s); n_p += 1
for f in ('index.html', '404.html', 'about.html'):
    s = rd(f); s2 = s.replace('<h3>급여·실업급여<span>', '<h3>급여·연봉·실업급여<span>'); 
    if s2 != s: wr(f, s2)
s = rd('sitemap.xml')
if f'/{SLUG}<' not in s:
    m = re.search(r'<url><loc>https://punddon.com/unemployment-benefit</loc>.*?</url>', s)[0]; s = s.replace(m, m + '\n' + m.replace('unemployment-benefit', SLUG)); wr('sitemap.xml', s)
s = re.sub(rf'(<loc>https://punddon.com/(?:{SLUG}|about|)</loc><lastmod>)[\d-]+', rf'\g<1>{DAY}', rd('sitemap.xml')); wr('sitemap.xml', s)
s = rd('llms.txt')
if f'/{SLUG})' not in s:
    m = re.search(r'- \[실업급여 계산기\].*', s)[0]; s = s.replace(m, m + f'\n- [공공기관·공기업 연봉 순위]({URL}): 공공기관 {n}곳의 2025년 결산 평균연봉·신입초봉 순위, 5년 추이, 성과상여금 비중, 세후 월급 추정, 두 기관 비교 (자료 기준: 알리오 2025년 12월 말, {KD} 내려받음)'); wr('llms.txt', s)
s = rd('pd.js'); a = "'/nps-stocks':'국민연금 주식 보유 순위'"
if f"'/{SLUG}'" not in s: assert s.count(a) == 1; wr('pd.js', s.replace(a, a + f",'/{SLUG}':'공공기관·공기업 연봉 순위'"))
print('목록에 넣은 페이지', n_p, '| 설명', len(DESC), '자 | 제목', len(TITLE), '자 |', TITLE)
