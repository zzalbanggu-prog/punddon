#!/usr/bin/env python3
"""public/data/pension/*.json → 기관별 보유 순위 페이지 4개. 머리·꼬리·공통 스타일은 car-sales-ranking.html 것을 그대로 쓴다.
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
    return f'<tr><td class="num">{r[0]}</td><td><b>{e(r[1])}</b>' + (f'<small>{e(r[2])}</small>' if r[2] else '') + f'</td><td class="num">{v}</td><td class="num">{r[4]:.2f}%</td><td class="num">{t}</td></tr>'
delay = lambda s: f'{based(s["base"])} 기준 보유 내역이며 {kd(s["published"][:7])} 공개된 자료입니다. 현재 보유 현황과 다를 수 있습니다.'
def panel(m, sets, on):
    if not sets: return ''
    s = sets[0]; d = load(s); r = d['rows']; top = sum(x[3] for x in r[:10]) / d['total'] * 100
    full = s['n'] > 20
    H = ('평가액<br>(백만$)', '비중', '주식 수<br>(만 주)') if s['unit'] == 'USD' else ('평가액<br>(억원)', '비중', '지분율')
    third = f'<div><span>{"상위 10개 비중" if full else "1위 종목 비중"}</span><b data-s="c">{top if full else r[0][4]:.1f}%</b></div>'
    yrs = ''.join(f'<button type="button" data-f="{x["file"]}" aria-pressed="{str(i == 0).lower()}">{based(x["base"])}</button>' for i, x in enumerate(sets))
    return f'''<div class="pn" id="{m}" data-full="{int(full)}"{"" if on else " hidden"}><div class="yr" role="group" aria-label="기준 시점 고르기">{yrs}</div><p class="dly" data-s="d">{delay(s)}</p><div class="sum"><div><span>공개된 종목</span><b data-s="n">{s["n"]:,}개</b></div><div><span>평가액 합계</span><b data-s="t">{money(d["total"], s["unit"])}</b></div>{third}</div>''' + ('<input class="hs" type="search" aria-label="종목 이름 찾기" placeholder="종목 이름 찾기 (예: ' + ('엔비디아' if m == 'gl' else '삼성전자') + ')" autocomplete="off">' if full else '') + f'''<table class="ht"><thead><tr><th>순위</th><th>종목명</th><th>{H[0]}</th><th>{H[1]}</th><th>{H[2]}</th></tr></thead><tbody>{"".join(cells(x, s) for x in r[:SHOW])}</tbody></table><p class="nf" hidden>찾는 종목이 이 자료에는 없어요.</p>''' + ('<button type="button" class="mr">100개 더 보기</button>' if full else '') + f'''<div class="src" data-s="o">{src(s)}</div></div>'''
def src(s): return f'기준일 {kd(s["base"])} · 공개일 {kd(s["published"])}<br>출처: <a href="{e(s["url"])}" target="_blank" rel="noopener">{e(s["source"])}</a>' + (f'<br>{e(s["note"])}' if s['note'] else '')
AG = [('nps-stocks', '국민연금'), ('geps-stocks', '공무원연금'), ('tp-stocks', '사학연금'), ('kic-stocks', 'KIC')]
def L(k, m='kr'): return load(IDX[k][m][0])
nk, ng, gk, tk, kg = L('nps'), L('nps', 'gl'), L('geps'), L('tp'), L('kic', 'gl')
names = lambda d, n: ', '.join(r[1] for r in d['rows'][:n])
top10 = lambda d: sum(r[3] for r in d['rows'][:10]) / d['total'] * 100
own10 = sorted((r for r in nk['rows'] if r[3] >= 1000), key=lambda r: -r[5])[:5]
MIL = ('군인연금은 왜 없나요?', '군인연금 홈페이지와 공공데이터포털에서 종목별 보유 내역을 찾지 못해 제외했습니다. 경찰·소방 공무원의 연금은 공무원연금에 들어 있어 따로 나누지 않았어요.')
BUY = ('이 순위를 보고 따라 사도 되나요?', '권하지 않습니다. 공개 시점에는 이미 여러 달이 지나 있어 그사이 팔았을 수도 있고, 연기금은 수십 년을 보고 자산을 나눠 담기 때문에 개인과 목적이 달라요. 이 페이지는 공시를 보기 좋게 정리한 참고 자료이며 매수 권유가 아닙니다.')
P = {}
P['nps-stocks'] = dict(k='nps', h1='국민연금 주식 보유 순위', tag=f'국내 {nk["n"]:,}개·해외 {ng["n"]:,}개 종목',
 title=f'국민연금 주식 보유 순위 | {based(nk["base"])} 국내 {nk["n"]:,}·해외 {ng["n"]:,}종목',
 desc=f'국민연금 주식 보유 순위. {based(nk["base"])} 국내 1위 {nk["rows"][0][1]} {nk["rows"][0][3]/1e4:.1f}조 원, 해외 1위 {ng["rows"][0][1]} {ng["rows"][0][3]/1e4:.1f}조 원입니다.',
 lead=f'{based(nk["base"])} 국민연금이 가장 많이 가진 국내 주식은 {nk["rows"][0][1]}({nk["rows"][0][3]/1e4:.1f}조 원), 해외 주식은 {ng["rows"][0][1]}({ng["rows"][0][3]/1e4:.1f}조 원)입니다. 공개된 모든 종목을 이름으로 찾아볼 수 있어요.',
 g=[('', f'<p>국민연금은 해마다 연말 기준으로 국내·해외 주식 종목별 투자 현황을 공개합니다. {based(nk["base"])} 국내 주식은 {nk["n"]:,}개 종목에 {nk["total"]/1e4:.1f}조 원이고, 상위 10개가 {top10(nk):.1f}%를 차지합니다. 순서대로 {names(nk, 10)}입니다.</p><p>해외 주식은 {ng["n"]:,}개 종목에 {ng["total"]/1e4:.1f}조 원입니다. 상위 10개는 {names(ng, 10)}이고, 합쳐서 {top10(ng):.1f}%입니다. 해외는 평가액 10억 원 미만 종목이 공시에서 빠져 있어요.</p>'),
    ('비중과 지분율은 다른 숫자예요', f'<p>비중은 국민연금 국내(해외) 주식 돈 가운데 그 종목이 차지하는 몫이고, 지분율은 그 회사 주식 가운데 국민연금이 가진 몫입니다. 삼성전자는 비중 {nk["rows"][0][4]}%, 지분율 {nk["rows"][0][5]}%예요. 평가액 1,000억 원이 넘는 국내 종목 중 지분율이 높은 곳은 {", ".join(f"{r[1]}({r[5]:.2f}%)" for r in own10)} 순입니다.</p>'),
    ('왜 이렇게 늦게 나오나요?', f'<p>종목별 내역은 연말 기준으로 정리해 다음 해 3분기에 공개합니다. {based(nk["base"])} 자료는 {kd(nk["published"])}에 기금운용본부 홈페이지에 올라왔으니 7개월 넘게 지난 숫자입니다. 그사이 사고판 내용은 이 표에 없어요.</p>')],
 faq=[('국민연금이 가장 많이 가진 주식은 무엇인가요?', f'{based(nk["base"])} 기준 국내는 {nk["rows"][0][1]} {nk["rows"][0][3]:,}억 원, 해외는 {ng["rows"][0][1]} {ng["rows"][0][3]:,}억 원입니다.'),
  ('국민연금 보유 종목은 언제 새로 나오나요?', f'종목별 전체 내역은 1년에 한 번, 다음 해 3분기에 나옵니다. 최근 3년은 모두 8월 중순까지 공개됐어요. 지분 5% 이상 종목의 변동은 분기마다 따로 공시됩니다.'),
  ('해외 주식에 같은 회사가 두 번 나오는 이유는?', '알파벳 A주와 C주, 대만에 상장된 TSMC와 미국에 상장된 TSMC ADR처럼 종류가 다른 주식은 공시에서 따로 적기 때문입니다.'), MIL, BUY])
P['geps-stocks'] = dict(k='geps', h1='공무원연금 주식 보유 순위', tag=f'국내 상위 {gk["n"]}개 종목',
 title=f'공무원연금 주식 보유 순위 | {based(gk["base"])} 국내 상위 {gk["n"]}종목',
 desc=f'공무원연금 주식 보유 순위. {based(gk["base"])} 1위 {gk["rows"][0][1]} {gk["rows"][0][3]:,}억 원, 2위 {gk["rows"][1][1]} {gk["rows"][1][3]:,}억 원입니다.',
 lead=f'{based(gk["base"])} 공무원연금이 가장 많이 가진 국내 주식은 {gk["rows"][0][1]} {gk["rows"][0][3]:,}억 원, 그다음은 {gk["rows"][1][1]} {gk["rows"][1][3]:,}억 원입니다. 공단이 공개하는 상위 종목을 연도별로 모았어요.',
 gl='<p class="dly">공무원연금의 해외 주식 종목별 공개 자료를 찾지 못했습니다. 그래서 해외 순위는 만들지 못했어요.</p><p>해외 주식에 투자하지 않는다는 뜻은 아닙니다. 공단 경영공시의 투자현황에는 해외 주식 규모가 따로 나오지만, 어떤 종목인지는 적혀 있지 않아요. 종목 자료가 공개되면 이 탭에 바로 넣겠습니다.</p><div class="src">참고: <a href="https://www.geps.or.kr/mgtNotice_financialAsset_financialCondition_investmentStatus" target="_blank" rel="noopener">공무원연금공단 경영공시 투자현황</a></div>',
 g=[('', f'<p>공무원연금공단은 국내 주식 가운데 평가액이 큰 종목만 1년에 한 번 공개합니다. 2024년 자료까지는 5개, 2025년 자료부터는 10개로 늘었어요. {based(gk["base"])} 10개 종목은 {names(gk, 10)}입니다.</p><p>{gk["rows"][0][1]} 비중이 {gk["rows"][0][4]}%, {gk["rows"][1][1]} 비중이 {gk["rows"][1][4]}%라 두 종목이 국내 주식의 {gk["rows"][0][4]+gk["rows"][1][4]:.1f}%를 차지합니다. 3위 {gk["rows"][2][1]}는 {gk["rows"][2][4]}%로 차이가 커요.</p>'),
    ('표에 없다고 안 가진 건 아니에요', '<p>상위 종목만 공개하는 자료라 11위 아래는 알 수 없습니다. 국내 주식 ETF도 공시에서 빠져 있어요. 그래서 "공무원연금이 이 종목을 갖고 있지 않다"는 판단에는 쓸 수 없습니다.</p>'),
    ('지분율이 비어 있는 이유', '<p>2023년과 2024년 자료에는 지분율이 있었지만, 2025년 자료에서는 시장비중으로 항목이 바뀌었습니다. 다른 숫자라 지분율 칸에 넣지 않고 미공개로 적었어요. 참고로 2024년 말 삼성전자 지분율은 0.05%였습니다.</p>')],
 faq=[('공무원연금이 가장 많이 가진 주식은?', f'{based(gk["base"])} 공개 자료 기준 {gk["rows"][0][1]} {gk["rows"][0][3]:,}억 원입니다. 2023년 말과 2024년 말에도 삼성전자가 1위였어요.'),
  ('공무원연금 보유 종목은 언제 공개되나요?', f'1년에 한 번 공공데이터포털에 올라옵니다. {based(gk["base"])} 자료는 {kd(gk["published"])}에 등록됐고, 포털에 적힌 다음 등록 예정일은 2027년 4월 28일입니다.'),
  ('경찰·소방 공무원 연금도 여기에 들어 있나요?', '네. 경찰과 소방 공무원은 공무원연금 가입자라 따로 나뉜 기금이 없습니다.'), (MIL[0], '군인연금 홈페이지와 공공데이터포털에서 종목별 보유 내역을 찾지 못해 제외했습니다.'), BUY])
P['tp-stocks'] = dict(k='tp', h1='사학연금 주식 보유 순위', tag=f'국내 직접운용 상위 {tk["n"]}개',
 title=f'사학연금 주식 보유 순위 | {based(tk["base"])} 국내 상위 {tk["n"]}종목',
 desc=f'사학연금 주식 보유 순위. {based(tk["base"])} 1위 {tk["rows"][0][1]} {tk["rows"][0][3]:,}억 원, 2위 {tk["rows"][1][1]} {tk["rows"][1][3]:,}억 원입니다.',
 lead=f'{based(tk["base"])} 사학연금이 직접 굴리는 국내 주식 1위는 {tk["rows"][0][1]} {tk["rows"][0][3]:,}억 원, 2위는 {tk["rows"][1][1]} {tk["rows"][1][3]:,}억 원입니다. 3~5위는 모두 코스피200 ETF예요.',
 gl='<p class="dly">사학연금의 해외 주식 종목별 공개 자료를 찾지 못했습니다. 그래서 해외 순위는 만들지 못했어요.</p><p>대신 지역별 비중은 나와 있습니다. 2025년 말 해외 주식은 북미 68.78%, 유럽 16.30%, 아시아퍼시픽 12.88%, 라틴아메리카 1.27%, 아프리카·중동 0.77%로 나뉩니다.</p><div class="src">기준일 2025년 12월 31일<br>출처: <a href="https://www.tp.or.kr/tp-kr/cntnts/i-459/web.do" target="_blank" rel="noopener">사학연금 「해외투자 세부 운용현황」</a></div>',
 g=[('', f'<p>사학연금(사립학교교직원연금공단)은 국내 주식 직접운용 상위 5개 종목을 1년에 한 번 공개합니다. {based(tk["base"])}에는 {names(tk, 5)} 순이었어요. 공단은 직접운용에서 지수를 따라가는 패시브 전략을 지향한다고 밝히고 있고, 그래서 상위 5개 중 3개가 코스피200 ETF입니다.</p><p>1년 전인 2024년 말에는 1위가 KODEX 200, 2위가 TIGER 200, 3위가 삼성전자였습니다. SK하이닉스는 그때 상위 5개에 없었어요.</p>'),
    ('비중 숫자는 조심해서 보세요', f'<p>{based(tk["base"])} 자료는 평가액과 비중이 서로 딱 맞지 않습니다. TIGER 200은 4,921억 원에 9.51%인데 KODEX 200은 4,955억 원에 13.05%로 적혀 있어요. 공시 원문이 그렇게 되어 있어 고치지 않고 옮겼으니, 순위는 평가액으로 보는 편이 안전합니다.</p>'),
    ('2023년 말 자료가 없어요', '<p>공공데이터포털 과거 목록에 2023년 말 파일이 없습니다. 비워 두는 대신 2022년 말 자료를 함께 실었습니다. 위탁운용사가 굴리는 몫과 6위 아래 종목도 공개되지 않습니다.</p>')],
 faq=[('사학연금이 가장 많이 가진 주식은?', f'{based(tk["base"])} 직접운용 기준 {tk["rows"][0][1]} {tk["rows"][0][3]:,}억 원입니다.'),
  ('사학연금 지분율은 왜 미공개인가요?', '2024년과 2025년 자료에는 지분율 항목이 없습니다. 홈페이지 공시도 국내 주식 지분율 5% 이상 종목만 대상으로 하는데, 해당 종목이 없다고 적혀 있어요.'),
  ('사학연금 보유 종목은 언제 새로 나오나요?', f'1년에 한 번입니다. {based(tk["base"])} 자료는 {kd(tk["published"])}에 등록됐고, 포털에 적힌 다음 등록 예정일은 2027년 7월 23일입니다.'), (MIL[0], '군인연금 홈페이지와 공공데이터포털에서 종목별 보유 내역을 찾지 못해 제외했습니다.'), BUY])
kpub = kg['published']
stk = [r for r in kg['rows'] if r[2] and 'ETF' not in r[1]]
P['kic-stocks'] = dict(k='kic', h1='한국투자공사 KIC 미국 주식 보유 순위', tag=f'미국 상장 {kg["n"]}개 종목·분기마다 갱신',
 title=f'한국투자공사 KIC 미국 주식 보유 순위 | {based(kg["base"])} {kg["n"]}종목',
 desc=f'한국투자공사(KIC) 미국 주식 보유 순위. {based(kg["base"])} 개별 종목 1위는 {stk[0][1]} {stk[0][3]/1e8:.1f}억 달러, 전체 {kg["n"]}종목 {kg["total"]/1e8:.0f}억 달러입니다.',
 lead=f'{based(kg["base"])} 한국투자공사(KIC)가 신고한 미국 상장 주식은 {kg["n"]}개, {kg["total"]/1e8:.0f}억 달러입니다. 개별 종목으로는 {stk[0][1]}가 {stk[0][3]/1e8:.1f}억 달러로 가장 많아요.',
 kr='<p class="dly">한국투자공사는 국내 주식에 투자하지 않습니다. 그래서 국내 순위가 없어요.</p><p>KIC는 정부와 한국은행이 맡긴 외환보유액 등을 해외 자산에 투자하려고 만든 국부펀드입니다. 국내 종목은 <a href="/nps-stocks">국민연금 주식 보유 순위</a>에서 볼 수 있어요.</p>',
 g=[('', f'<p>한국투자공사는 연금이 아니라 나라 돈을 해외에서 굴리는 국부펀드입니다. 미국 주식을 많이 가진 기관은 분기마다 미국 증권거래위원회(SEC)에 13F라는 보유 내역을 내야 해서, KIC의 미국 주식도 종목별로 볼 수 있습니다. {based(kg["base"])} 상위 10개는 {names(kg, 10)}입니다.</p><p>전체 1위가 S&amp;P500 지수를 따라가는 ETF라는 점이 눈에 띕니다. 상위 10개가 {top10(kg):.1f}%를 차지해요.</p>'),
    ('국민연금 자료와 기준이 달라요', f'<p>국민연금 종목별 공시는 1년에 한 번 원화로 나오고, KIC의 13F는 분기마다 달러로 나옵니다. 이번 자료의 기준일은 {kd(kg["base"])}, 제출일은 {kd(kpub)}이라 약 한 달 반 전 숫자예요. 두 표의 금액을 그대로 견주면 시점과 환율이 섞이니 주의하세요.</p>'),
    ('13F에 없는 것', '<p>미국 증시에 상장된 주식과 ETF만 신고 대상입니다. 유럽·일본 등 다른 나라에 상장된 주식, 채권, 부동산 같은 대체투자는 나오지 않아요. 지분율도 신고 항목이 아니라서 이 표에는 대신 보유 주식 수를 적었습니다.</p>')],
 faq=[('KIC가 가장 많이 가진 미국 주식은?', f'{based(kg["base"])} 기준 ETF를 빼면 {stk[0][1]} {stk[0][3]/1e8:.1f}억 달러, {stk[1][1]} {stk[1][3]/1e8:.1f}억 달러, {stk[2][1]} {stk[2][3]/1e8:.1f}억 달러 순입니다.'),
  ('KIC 보유 종목은 언제 새로 나오나요?', '분기가 끝나고 45일 안에 SEC에 제출합니다. 보통 2월·5월·8월·11월 중순이에요.'),
  ('KIC도 연금인가요?', '아닙니다. 2005년에 세워진 국부펀드로, 정부와 한국은행 등이 맡긴 돈을 해외에 투자합니다. 종목별 내역이 공개되는 큰 공공 투자기관이라 함께 실었어요.'), MIL, BUY])

CSS = '''<style>h1{word-break:keep-all}.ag{display:flex;flex-wrap:wrap;gap:6px;margin:14px 0 0}.ag a{padding:8px 14px;border:1.5px solid var(--line);border-radius:99px;color:var(--ink)!important;text-decoration:none;font-size:14px;font-weight:700}.ag a[aria-current]{border-color:var(--blue);color:var(--blue)!important;background:var(--blue2)}.yr{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 12px}.yr button{font:inherit;font-size:14px;padding:7px 12px;min-height:40px;border-radius:10px;border:1.5px solid var(--line);background:#fff;color:var(--ink);cursor:pointer}.yr button[aria-pressed=true]{border-color:var(--blue);color:var(--blue);font-weight:700}.dly{margin:0 0 12px;padding:12px 14px;border-radius:12px;background:var(--blue2);color:#26509A;font-size:14.5px;line-height:1.6;word-break:keep-all}.hs{width:100%;height:50px;margin-top:12px;border:1.5px solid var(--line);border-radius:12px;padding:0 14px;font:inherit;font-size:16px;color:inherit;background:#fff}.hs:focus{outline:0;border-color:var(--blue)}.ht{font-size:15px;table-layout:fixed}.ht th{font-size:12.5px;color:var(--mute);font-weight:500;text-align:right;line-height:1.35;vertical-align:bottom}.ht td{text-align:right;vertical-align:top}.ht td:first-child,.ht th:first-child{width:42px;text-align:left;color:var(--mute)}.ht td:nth-child(2),.ht th:nth-child(2){text-align:left;overflow-wrap:anywhere;padding-right:6px}.ht b{word-break:keep-all}.ht small{display:block;color:var(--mute);font-size:12px;line-height:1.35}.ht th:nth-child(3){width:88px}.ht th:nth-child(4){width:70px}.ht th:nth-child(5){width:78px}.mr{width:100%;min-height:48px;margin-top:14px;border:1.5px solid var(--blue);border-radius:12px;background:#fff;color:var(--blue);font:inherit;font-weight:700;cursor:pointer}.nf{text-align:center;color:var(--mute)}.src a{color:var(--blue)}@media(max-width:520px){.sum{grid-template-columns:.85fr 1.1fr 1fr;gap:6px}.sum div{padding:9px 8px}.sum b{font-size:16px;white-space:nowrap}.sum span{font-size:12px;white-space:nowrap}.ht{font-size:14px}.ht td:first-child,.ht th:first-child{width:30px}.ht th:nth-child(3){width:62px}.ht th:nth-child(4){width:64px}.ht th:nth-child(5){width:60px}}</style>'''
IC = '<i><svg viewBox="0 0 24 24"><path d="M4 19h16M7 15v-3M11 15V8M15 15v-5M19 15V6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></i>'
SUB = {'nps-stocks': '국내·해외 전 종목 평가액·비중·지분율', 'geps-stocks': '국내 상위 종목과 연도별 자료', 'tp-stocks': '국내 직접운용 상위 5개 종목', 'kic-stocks': '분기마다 새로 나오는 미국 주식 보유 내역'}
def J(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False).replace('</', '<\\/') + '</script>'
def one(pat, rep, s, n=1):
    s2, k = re.subn(pat, lambda m: rep, s, flags=re.S); assert k >= 1, pat; return s2
for slug, p in P.items():
    url = f'https://punddon.com/{slug}'; ti, de = e(p['title']), e(p['desc']); sets = IDX[p['k']]
    kr, gl = sets.get('kr', []), sets.get('gl', []); first = 'kr' if kr else 'gl'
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
    ag = '<nav class="ag" aria-label="기관 고르기">' + ''.join(f'<a href="/{s}"' + (' aria-current="page"' if s == slug else '') + f'>{n}</a>' for s, n in AG) + '</nav>'
    tabs = ''.join(f'<button type="button" data-t="{m}" aria-pressed="{str(m == first).lower()}">{n}</button>' for m, n in (('kr', '국내 주식'), ('gl', '해외 주식')))
    empty = lambda m: f'<div class="pn" id="{m}" hidden>{p[m]}</div>'
    body = f'''<div class="band" style="padding-bottom:8px"> <h1>{e(p["h1"])}</h1>{fav} <p class="lead">{e(p["lead"])}</p> <span class="dday">{e(p["tag"])}</span>{ag} </div> <div class="band" style="padding-top:16px"> <div class="card"> <div class="tabs" id="tabs" role="group" aria-label="국내·해외 고르기">{tabs}</div>{panel("kr", kr, first == "kr") or empty("kr")}{panel("gl", gl, first == "gl") or empty("gl")}</div> </div>'''
    secs = ''.join((f'<h3>{e(h)}</h3>' if h else '') + t for h, t in p['g'])
    guide = f'''<section class="pg-guide" id="guide"><div><h2>{e(p["h1"])} 정리</h2><p class="pg-up">최종 업데이트 {kd(DAY)} · 푼돈투자자의 돈계산기</p> {secs}<h3>자주 묻는 질문</h3>{"".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in p["faq"])}</div></section>'''
    li = ''.join(f'<li><a href="{e(s["url"])}" target="_blank" rel="noopener">{e(s["source"])}</a> — 기준일 {s["base"]}, 공개일 {s["published"]}</li>' for s in kr + gl)
    svg = re.search(r'<h2 id="pd-src-h">(<svg.*?</svg>)', rest, re.S)[1]; svg2 = re.search(r'<h2 id="pd-rel-h">(<svg.*?</svg>)', rest, re.S)[1]
    source = f'''<section class="pd-src" id="pd-src" aria-labelledby="pd-src-h"><div><h2 id="pd-src-h">{svg}근거와 기준일</h2><dl><dt>근거·출처</dt><dd><ul>{li}</ul></dd><dt>최종 업데이트</dt><dd>{kd(DAY)}</dd></dl><p>평가액·비중·지분율은 공시 원문 숫자를 그대로 옮겼습니다. {"비중은 신고된 평가액 합계로 나눠 계산했고, 한글 종목명은 보기 쉽게 붙였어요. " if p["k"] == "kic" else ""}새 공시가 나오면 표와 이 기준일을 함께 고칩니다.</p></div></section>'''
    rel = [(s, n) for s, n in AG if s != slug]
    H = {s: x['h1'] for s, x in P.items()}
    related = f'<section class="pd-rel" aria-labelledby="pd-rel-h"><h2 id="pd-rel-h">{svg2}이것도 같이 보세요</h2><div>' + ''.join(f'<a href="/{s}">{IC}<span><b>{H[s]}</b><small>{SUB[s]}</small></span><em>›</em></a>' for s, _ in rel) + '</div></section>'
    out = head + '<body>' + top + body + ' ' + guide + ' ' + source + related + nav + ' ' + foot + ' ' + dock + ' <script src="/stocks.js?v=1" defer></script>' + tail
    out = out.replace('https://punddon.com/car-sales-ranking', url).replace('https://punddon.com/og/car-sales-ranking.png', f'https://punddon.com/og/{slug}.png')
    assert 'car-sales-ranking' not in re.sub(r'<nav aria-label="다른 계산기".*?</nav>', '', out, flags=re.S), slug
    (PUB / f'{slug}.html').open('w', encoding='utf-8', newline='').write(out); print(slug, len(out), p['title'], len(p['desc']))
