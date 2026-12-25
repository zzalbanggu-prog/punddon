"""알리오 통계 다운로드 화면에서 엑셀 3개를 내려받는다."""
import os, re
from playwright.sync_api import sync_playwright
os.makedirs('out', exist_ok=True)
U = 'https://www.alio.go.kr/statistics/statisticsDownload.do'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(accept_downloads=True, locale='ko-KR')
    r = pg.goto(U, timeout=90000); print('page', r.status)
    open('out/page.html', 'w').write(pg.content())
    for name in ['직원 평균보수', '임직원수', '복리후생비']:
        li = pg.locator('li').filter(has=pg.get_by_text(name, exact=True)).last
        with pg.expect_download(timeout=180000) as d:
            li.get_by_text('엑셀 다운로드').click()
        f = d.value; ext = os.path.splitext(f.suggested_filename)[1] or '.xlsx'
        path = 'out/' + {'직원 평균보수': 'pay', '임직원수': 'staff', '복리후생비': 'welfare'}[name] + ext
        f.save_as(path); print(name, f.suggested_filename, os.path.getsize(path)); pg.wait_for_timeout(2000)
    b.close()
