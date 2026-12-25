/* SCHD 환율: 환율 제공처가 두 곳이라 접속마다 값이 달라지던 것을, 한 번 불러온 값을 세션 동안 같이 쓰게 하고 기준 시각을 남긴다 */
(function(){
  var K='pd-fx-usdkrw',H=6*36e5,of=window.fetch,now=null;
  function rd(){try{var v=JSON.parse(sessionStorage.getItem(K));return v&&v.r>500&&Date.now()-v.t<H?v:null}catch(e){return null}}
  function wr(v){now=v;try{sessionStorage.setItem(K,JSON.stringify(v))}catch(e){}paint()}
  if(of)window.fetch=function(u){
    var s=String(u&&u.url||u),er=/er-api\.com/.test(s);if(!er&&!/frankfurter/.test(s))return of.apply(this,arguments);
    var c=rd();if(c){now=c;return Promise.resolve(new Response(JSON.stringify({result:'success',rates:{KRW:c.r}}),{headers:{'content-type':'application/json'}}))}
    return of.apply(this,arguments).then(function(r){if(r.ok)r.clone().json().then(function(j){var k=j&&j.rates&&j.rates.KRW;if(k)wr({r:k,t:Date.now(),s:er?'e':'f',b:er?(j.time_last_update_unix||0)*1e3:j.date})}).catch(function(){});return r})};
  function $(i){return document.getElementById(i)}
  function kst(ms){var p={};new Intl.DateTimeFormat('en-GB',{timeZone:'Asia/Seoul',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date(ms)).forEach(function(x){p[x.type]=x.value});return p.year+'.'+p.month+'.'+p.day+' '+p.hour+':'+p.minute}
  function num(i){return parseFloat(String(($(i)||{}).value||'').replace(/,/g,''))}
  function won(n){return n.toLocaleString('ko-KR',{maximumFractionDigits:1})+'원'}
  function man(n,u){n=Math.round(n/1000)*1000;var m=Math.floor(n/1e4),c=(n%1e4)/1e3;return m.toLocaleString('ko-KR')+'만'+(c?' '+c+'천':'')+u}
  function eok(n){n=Math.round(n/1e5)*10;var e=Math.floor(n/1e4),m=n%1e4;return (e?e+'억':'')+(m?(e?' ':'')+m.toLocaleString('ko-KR')+'만':'')+'원'}
  function set(e,t){if(e&&e.textContent!==t)e.textContent=t}
  function paint(){
    var fx=num('fx'),fx2=num('fx2'),p=num('price'),y=num('yld'),at=$('fxAt'),ex=$('fxEx');if(!at)return;
    if(now&&Math.abs(fx-now.r)<.06)set(at,'환율 기준 '+(now.s==='e'?(now.b?kst(now.b)+' 고시':kst(now.t)+' 조회')+' (ExchangeRate-API)':String(now.b||'').replace(/-/g,'.')+' 유럽중앙은행 고시')+' · 하루 한 번 바뀌는 값이라 은행·증권사 실시간 환율과 조금 달라요');
    else if(Math.abs(fx-1344.6)<.06)set(at,'환율 기준 2026.12.17 고정값 · 오늘 환율을 불러오면 바뀌어요');
    else if(fx)set(at,'환율은 직접 넣은 값이에요');
    if(ex&&fx&&fx2&&p&&y){var usd=12e6/fx2/(y/100*.85),sh=usd/p;
      set(ex,'지금 위 계산기에 들어간 환율 '+won(fx)+'으로 다시 계산하면, 세후 월 100만원에 약 '+man(usd,' 달러')+', SCHD로는 약 '+(Math.round(sh/10)*10).toLocaleString('ko-KR')+'주, 원화로 약 '+eok(usd*fx)+'이 필요합니다.')}
  }
  document.addEventListener('DOMContentLoaded',function(){var b=$('basis');if(b)new MutationObserver(paint).observe(b,{childList:true,subtree:true,characterData:true});
    document.addEventListener('input',function(){setTimeout(paint,0)});document.addEventListener('click',function(){setTimeout(paint,0)});paint()});
})();
