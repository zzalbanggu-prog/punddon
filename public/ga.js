/* 구글 애널리틱스(GA4). 공유 링크의 ?s= 에는 계산기 입력값이 들어 있으므로 주소에서 지우고 보낸다. */
(function(){
var ID='G-BJ09W03K8E',L=location;
if(L.hostname!=='punddon.com'&&L.hostname!=='www.punddon.com')return;
function clean(u){try{var a=new URL(u),q=new URLSearchParams();a.searchParams.forEach(function(v,k){if(/^(utm_[a-z_]+|gclid)$/.test(k))q.append(k,v)});var s=q.toString();return a.origin+a.pathname+(s?'?'+s:'')}catch(e){return ''}}
window.dataLayer=window.dataLayer||[];
window.gtag=window.gtag||function(){dataLayer.push(arguments)};
var c={page_location:clean(L.href),allow_google_signals:false,allow_ad_personalization_signals:false};
if(document.referrer)c.page_referrer=clean(document.referrer);
gtag('js',new Date());gtag('config',ID,c);
var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+ID;document.head.appendChild(s);
})();
