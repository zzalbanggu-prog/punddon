/* 휴대폰 하단 메뉴 : 모든 페이지 공통 */
(function(){
  var p=location.pathname.replace(/\.html$/,''),b=document.body,I=function(s){return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+s+'</svg>'};
  var rank=/^\/(car-sales-ranking|nps-stocks|public-salary|school-ranking|car-size)$/.test(p),home=p==='/'||p==='/index',rep=/^\/report/.test(p),etc=/^\/(about|privacy|contact|404)$/.test(p);
  var L=[['/','홈','<path d="M4 11.5 12 5l8 6.5V19a1 1 0 0 1-1 1h-4.5v-5h-5v5H5a1 1 0 0 1-1-1z"/>',home],
    ['/#all','계산기','<rect x="5" y="3.5" width="14" height="17" rx="2.5"/><path d="M8.5 7.5h7M8.5 12h.01M12 12h.01M15.5 12h.01M8.5 16h.01M12 16h.01M15.5 16h.01"/>',!home&&!rank&&!rep&&!etc],
    ['/#rank','순위','<path d="M5 20v-7h4.5v7M9.5 20V6h5v14M14.5 20v-9.5H19V20M3.5 20h17"/>',rank],
    ['/report','리포트','<rect x="5" y="4" width="14" height="16" rx="2.5"/><path d="M8.5 9h7M8.5 12.5h7M8.5 16h4"/>',rep],
    ['https://blog.naver.com/punddon','블로그','<path d="M5 19l1.2-4.4L16 4.8a1.8 1.8 0 0 1 2.6 0l.6.6a1.8 1.8 0 0 1 0 2.6L9.4 17.8z"/>',0]];
  var c=document.createElement('style');c.textContent='.ptab{display:none}@media(max-width:760px){.ptab{position:fixed;left:0;right:0;bottom:0;z-index:40;display:grid;grid-template-columns:repeat(5,1fr);background:#fff;border-top:1px solid #e6ebf3;padding-bottom:env(safe-area-inset-bottom)}.ptab a{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;height:58px;font-size:12px;font-weight:600;color:#454f61!important;text-decoration:none}.ptab svg{width:23px;height:23px}.ptab a[aria-current]{color:#2F63B8!important;font-weight:800}.ptab a:focus-visible{outline:3px solid #ffd43b;outline-offset:-3px}.pd-typing .ptab{display:none}body.has-tab{padding-bottom:calc(58px + env(safe-area-inset-bottom))!important}body.has-tab .dock{bottom:calc(58px + env(safe-area-inset-bottom))!important;padding-bottom:10px}body.has-tab.dk-off .dock,body.has-tab.pd-res-in .dock{visibility:hidden}body.has-tab .pd-toast{bottom:120px}}@media print{.ptab{display:none!important}}';
  document.head.appendChild(c);
  var n=document.createElement('nav');n.className='ptab';n.setAttribute('aria-label','하단 메뉴');
  n.innerHTML=L.map(function(x){return '<a href="'+x[0]+'"'+(x[3]?' aria-current="page"':'')+(x[0][0]==='h'?' target="_blank" rel="noopener"':'')+'>'+I(x[2])+x[1]+'</a>'}).join('');
  b.appendChild(n);b.classList.add('has-tab');
})();
/* 하단 블로그 배너: 닫으면 그 세션 동안 숨김, 푸터가 보이면 비켜 줌.
   계산기 페이지에서는 입력·결과·표를 다 지나 설명글(.pg-guide)에 들어왔을 때만 뜬다. */
(function(){
  var K='pd-dock-x',d=document.querySelector('.dock');if(!d)return;
  var b=document.body,guide=document.querySelector('.pg-guide'),foot=document.querySelector('footer'),x=d.querySelector('.dx');
  function closed(){try{return sessionStorage.getItem(K)==='1'}catch(e){return b.dataset.dx==='1'}}
  if(!x){x=document.createElement('button');x.type='button';x.className='dx';x.setAttribute('aria-label','블로그 안내 닫기');
    x.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>';d.appendChild(x)}
  x.addEventListener('click',function(){b.dataset.dx='1';try{sessionStorage.setItem(K,'1')}catch(e){}run()});
  function run(){var h=innerHeight,c=closed(),f=foot&&foot.getBoundingClientRect().top<h;
    b.classList.toggle('dk-off',c||!!f);
    b.classList.toggle('dk-show',!c&&!f&&!!guide&&guide.getBoundingClientRect().top<h*.6)}
  var t=0;function q(){if(!t)t=requestAnimationFrame(function(){t=0;run()})}
  addEventListener('scroll',q,{passive:true});addEventListener('resize',q);addEventListener('load',run);run();
})();

/* 계산기마다 제목이 딱 맞는 블로그 글로 연결. 블로그 첫 화면으로만 가던 링크를 바꾸고, 맞는 글이 없으면 원래대로 둔다. */
(function(){
  var M={'schd':/SCHD|슈드/i,'dividend':/배당주|배당금|배당 ?ETF|월배당|커버드콜/i,'qld':/QLD/i,'average-down':/물타기/,'rebalancing':/리밸런싱|QLD.{0,6}SCHD|SCHD.{0,6}QLD|포트폴리오/i,
    'overseas-stock-tax':/(해외|미국) ?주식.{0,12}(양도|세금|공제)|250만/,'productive-isa':/ISA/,'roc-tax-refund':/커버드콜|배당소득세|ROC/,'nps-stocks':/국민연금.{0,12}(주식|종목|보유)/,
    'gift-tax':/증여|엄마가 준 돈|부모.{0,8}돈/,'annuity-gift':/유기정기금|증여/,'child-stock-gift':/(자녀|아이|미성년).{0,14}(주식|증여|계좌)|아동수당/,'capital-gains-tax':/(집|아파트|주택|부동산).{0,12}양도|1주택/,
    'acquisition-tax':/(집|아파트|주택|부동산|생애최초).{0,12}취득세/,'property-tax':/재산세/,'repair-fund':/장기수선|장충금/,'brokerage-fee':/복비|중개/,'jeonse-vs-monthly':/전세|월세/,'school-ranking':/초품아|초등학교|학군/,
    'loan':/대출 ?이자|대출.{0,8}(금리|이자)|주담대/,'refinance':/대환|대출.{0,6}갈아타기/,'prepayment-fee':/중도상환/,'stress-dsr':/DSR|대출 ?한도|주담대/i,
    'weekly-holiday-pay':/주휴|최저임금|최저시급/,'night-pay':/야간수당|야근수당|연장수당/,'unemployment-benefit':/실업급여|구직급여/,'public-salary':/(공기업|공공기관).{0,10}(연봉|초봉)/,
    'pension-tax-credit':/연금저축|IRP/,'card-deduction':/(신용|체크)카드.{0,20}(공제|연말정산|세금)|연말정산.{0,20}카드/,'hometown':/고향사랑/,'health-dependent':/피부양자|건강보험료|건보료/,'childcare-time':/육아시간/,
    'car-tax':/자동차세/,'car-acquisition-tax':/(자동차|전기차|모델 ?Y|테슬라).{0,14}(취득세|취등록세)/i,'ev-price':/전기차|보조금.{0,10}(차|모델)|모델 ?Y/i,'tesla':/테슬라|모델 ?Y/i,'car-size':/차.{0,6}크기/,'car-sales-ranking':/(차|자동차).{0,8}판매/};
  var p=location.pathname.replace(/^\/|\.html$/g,''),re=M[p],H='https://blog.naver.com/punddon';if(!re||!window.fetch)return;
  var A=[].slice.call(document.querySelectorAll('a.blog,a.my,.dock a')).filter(function(a){return a.getAttribute('href')===H});if(!A.length)return;
  function put(items){
    var L=(items||[]).filter(function(x){return x&&x.title&&/^https:\/\/blog\.naver\.com\/punddon\/\d+$/.test(x.link)&&re.test(x.title)&&!/주간 ?리포트|챌린지|AI가/.test(x.title)});if(!L.length)return;
    A.forEach(function(a,i){var x=L[a.closest('.dock')&&L[1]?1:0],t;a.href=x.link;
      if(a.classList.contains('my')){t=a.querySelector('b');if(t)t.textContent=x.title;t=a.querySelector('u');if(t)t.textContent='글 보기';return}
      if(a.closest('.dock')){t=a.querySelector('span');if(t)t.textContent=x.title;return}
      t=a.querySelector('span');if(t){t.textContent='';var b=document.createElement('b');b.textContent=x.title;t.appendChild(b);t.appendChild(document.createElement('br'));t.appendChild(document.createTextNode('푼돈투자자 블로그에서 보기'))}})}
  var K='pd-posts';try{var c=JSON.parse(sessionStorage.getItem(K)||'null');if(c&&Date.now()-c.t<36e5){put(c.i);return}}catch(e){}
  fetch('/api/blog-rss').then(function(r){return r.ok?r.json():null}).then(function(j){if(!j||!j.items)return;put(j.items);try{sessionStorage.setItem(K,JSON.stringify({t:Date.now(),i:j.items}))}catch(e){}}).catch(function(){});
})();
