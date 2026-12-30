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
