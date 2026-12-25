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
