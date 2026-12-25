(function(){
var $=function(s,p){return(p||document).querySelector(s)},$$=function(s,p){return[].slice.call((p||document).querySelectorAll(s))};
var T=['공기업','준정부기관','기타공공기관'],P=['기본급','고정수당','실적수당','급여성 복리후생비','성과상여금','기타'],Y=[2021,2022,2023,2024,2025];
var AL={'한국전력공사':'한전 kepco','한국수력원자력':'한수원 khnp','한국철도공사':'코레일 korail','한국토지주택공사':'lh 엘에이치','인천국제공항공사':'인국공 인천공항','국민건강보험공단':'건보 건보공단','건강보험심사평가원':'심평원','한국산업은행':'산은 kdb','중소기업은행':'기업은행 ibk 기은','한국수출입은행':'수은','대한무역투자진흥공사':'코트라 kotra','한국수자원공사':'수공 k-water','한국자산관리공사':'캠코 kamco','신용보증기금':'신보 kodit','기술보증기금':'기보 kibo','한국농수산식품유통공사':'at','에스알':'sr srt','한국도로공사':'도공 ex','한국가스공사':'kogas','국민연금공단':'nps 연금공단','한국농어촌공사':'농어촌','한국주택금융공사':'주금공 hf','주택도시보증공사':'허그 hug','한국인터넷진흥원':'kisa','한국국토정보공사':'lx','한국투자공사':'kic','사립학교교직원연금공단':'사학연금','공무원연금공단':'공무원연금','한국산업인력공단':'산인공 큐넷','한국토지주택':'lh','한국무역보험공사':'무보 k-sure','예금보험공사':'예보','한국방송광고진흥공사':'코바코','한국과학기술정보연구원':'kisti','한국전자통신연구원':'etri','한국개발연구원':'kdi','국방과학연구소':'add 국과연','한국부동산원':'감정원','서울대학교병원':'서울대병원','한국중부발전':'komipo','한국남부발전':'kospo','한국동서발전':'ewp','한국서부발전':'wp','한국남동발전':'koen'};
var D=null,S={t:-1,s:'a',q:'',n:50},rk={},cp=['한국전력공사','한국수력원자력'];
function f(x){return Math.round(x).toLocaleString('ko-KR')}
function man(x){return x?f(x/10):null}
function na(x,u){return x?man(x)+(u||''):'<span class="na">미공시</span>'}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function nm(s){return s.toLowerCase().replace(/[\s()·\-]|주식회사|재단법인/g,'')}
function ch(r,k){return r[k][4]&&r[k][3]?(r[k][4]/r[k][3]-1)*100:null}
function pc(v){if(v===null)return'<span class="na">미공시</span>';var a=Math.abs(v).toFixed(1);return a==='0.0'?'0.0%':'<b class="'+(v>0?'up':'dn')+'">'+(v>0?'+':'-')+a+'%</b>'}
/* 근로소득 간이세액표(공제대상가족 1명, 100%)와 2026년 근로자 부담 보험료율 */
function wt(m){
 if(m>=1e7)return 1507400+(m>1e7?25000+(m-1e7)*.98*.35:0);
 if(m<15e5)return 0;
 var st=m<3e6?1e4:2e4,a=(Math.floor(m/st)*st+st/2)*12;
 var d=a<=15e6?35e5+(a-5e6)*.4:a<=45e6?75e5+(a-15e6)*.15:a<=1e8?12e6+(a-45e6)*.05:1475e4+(a-1e8)*.02;
 var p=Math.min(a/12,449e4)*.045*12;
 var s=a<=3e7?31e5+a*.04:a<=45e6?31e5+a*.04-(a-3e7)*.05:a<=7e7?31e5+a*.015:31e5+a*.005;
 var b=Math.max(0,a-d-15e5-p-s),t=b<=14e6?b*.06:b<=5e7?b*.15-126e4:b<=88e6?b*.24-576e4:b*.35-1544e4;
 var c=t<=5e5?t*.55:275e3+(t-5e5)*.3;
 return Math.floor(Math.max(0,t-Math.min(c,a<=55e6?66e4:a<=7e7?63e4:5e5))/12/10)*10;
}
function net(k){if(!k)return null;var m=k*1000/12;return m-Math.min(m,659e4)*.0475-m*.03595*1.1314-m*.009-wt(m)*1.1}
function nt(k){var v=net(k);return v===null?'<span class="na">미공시</span>':'약 '+f(v/1e4)+'만 원'}
function key(r){return S.s==='a'?r[5][4]:S.s==='s'?r[6][4]:ch(r,5)}
function list(){
 var L=D.filter(function(r){return S.t<0||r[1]===S.t});
 L.sort(function(a,b){var x=key(a),y=key(b);if(x===null||y===null)return(x===null)-(y===null)||(a[0]<b[0]?-1:1);return y-x||(a[0]<b[0]?-1:1)});
 rk={};var p=null,c=0;L.forEach(function(r,i){var v=key(r);if(v===null){rk[r[0]]='–';return}if(v!==p)c=i+1;p=v;rk[r[0]]=c});
 if(S.q){var q=nm(S.q);L=L.filter(function(r){return nm(r[0]).indexOf(q)>=0||(AL[r[0]]||'').split(' ').some(function(a){return a&&nm(a).indexOf(q)===0})})}
 return L;
}
function row(r){return'<tr><td class="num">'+rk[r[0]]+'</td><td><button type="button" class="nm" aria-expanded="false" data-k="'+esc(r[0])+'">'+esc(r[0])+'</button><small>'+T[r[1]]+(r[4]?' · 부설':'')+'</small></td><td class="num'+(S.s==='a'?' on':'')+'">'+na(r[5][4])+'</td><td class="num'+(S.s==='s'?' on':'')+'">'+na(r[6][4])+'</td><td class="num">'+pc(ch(r,5))+'</td></tr>'}
var TB=$('#ps tbody');
function draw(){
 var L=list(),n=S.q?Math.max(S.n,60):S.n,V=L.slice(0,n);
 TB.innerHTML=V.map(row).join('');
 $('#ps .ln').textContent=S.q?'"'+S.q+'" 검색 결과 '+L.length+'곳':(S.t<0?'전체':T[S.t])+' '+L.length+'곳 중 상위 '+V.length+'곳';
 $('#ps .nf').hidden=L.length>0;var m=$('#ps .mr');m.hidden=L.length<=V.length;m.textContent=Math.min(100,L.length-V.length)+'곳 더 보기';
}
function bar(r){
 var c=r[7],s=c.reduce(function(a,b){return a+Math.max(0,b)},0);if(!s)return'';
 var g=[['기본급',c[0]],['수당',c[1]+c[2]],['성과상여금',c[4]],['복리후생비·기타',c[3]+c[5]]];
 return'<h4>2025년 평균연봉 구성</h4><div class="mxb" aria-hidden="true">'+g.map(function(x,i){return'<i class="c'+i+'" style="width:'+(x[1]/s*100)+'%"></i>'}).join('')+'</div><ul class="lg">'+g.map(function(x,i){return'<li><i class="c'+i+'"></i>'+x[0]+' <b>'+(x[1]/s*100).toFixed(1)+'%</b><span>'+f(x[1]/10)+'만 원</span></li>'}).join('')+'</ul>';
}
function det(r){
 var a=r[5],s=r[6],mx=Math.max.apply(null,a.map(function(x){return x||0})),g=ch(r,5),bo=r[7][4];
 var h='<p class="mt">'+[T[r[1]]+(r[2]?'('+r[2]+')':''),r[3]?'주무부처 '+esc(r[3]):'',r[4]?esc(r[4])+' 부설기관':'',r[10]?'일반정규직 '+f(r[10])+'명':'',r[9]?'평균 근속 '+(r[9]/12).toFixed(1)+'년':''].filter(Boolean).join(' · ')+'</p>';
 if(g!==null&&Math.abs(g)>=15)h+='<p class="wn">평균연봉이 전년과 '+Math.abs(g).toFixed(1)+'% 차이 납니다. 급여표가 바뀐 게 아니라 인원 구성이나 근무 기간이 달라진 결과일 수 있으니 공시 원문을 함께 확인하세요.</p>';
 h+='<h4>최근 5년 추이 (만 원)</h4><table><thead><tr><th>연도</th><th>평균연봉</th><th>신입초봉</th></tr></thead><tbody>'+Y.map(function(y,i){return'<tr><td>'+y+'</td><td><span class="tr"><i style="width:'+(a[i]?a[i]/mx*100:0)+'%"></i></span><b class="num">'+na(a[i])+'</b></td><td class="num">'+na(s[i])+'</td></tr>'}).reverse().join('')+'</tbody></table>';
 h+=bar(r);
 h+='<h4>월 실수령액 추정 (세후)</h4><dl><div><dt>평균연봉 ÷ 12</dt><dd>'+nt(a[4])+'</dd></div>'+(bo>0?'<div><dt>성과상여금 빼고 ÷ 12</dt><dd>'+nt(a[4]-bo)+'</dd></div>':'')+'<div><dt>신입초봉 ÷ 12</dt><dd>'+nt(s[4])+'</dd></div></dl><p class="fx">부양가족 없는 1인, 비과세 0원으로 계산한 참고용 추정치입니다.'+(r[8]>0?' 이 기관은 초봉에 성과상여금 '+f(r[8]/10)+'만 원이 들어 있습니다.':'')+'</p><button type="button" class="ad" data-k="'+esc(r[0])+'">다른 기관과 비교하기</button>';
 return'<div>'+h+'</div>';
}
function by(n){for(var i=0;i<D.length;i++)if(D[i][0]===n)return D[i];return null}
TB.addEventListener('click',function(e){
 var ad=e.target.closest('.ad');if(ad){cp=[ad.dataset.k,cp[0]===ad.dataset.k?cp[1]:cp[0]];cmp();$('#cmp').scrollIntoView({behavior:'smooth',block:'start'});return}
 var b=e.target.closest('.nm');if(!b||!D)return;var tr=b.closest('tr'),x=tr.nextElementSibling;
 if(x&&x.className==='dt'){x.remove();b.setAttribute('aria-expanded','false');return}
 var o=document.createElement('tr');o.className='dt';o.innerHTML='<td colspan="5">'+det(by(b.dataset.k))+'</td>';tr.after(o);b.setAttribute('aria-expanded','true');
});
function press(g,b){$$('button',g).forEach(function(x){x.setAttribute('aria-pressed',x===b)})}
$('#ft').addEventListener('click',function(e){var b=e.target.closest('button');if(!b||!D)return;S.t=+b.dataset.t;S.n=50;press(this,b);draw()});
$('#so').addEventListener('click',function(e){var b=e.target.closest('button');if(!b||!D)return;S.s=b.dataset.s;S.n=50;press(this,b);draw()});
$('#ps .hs').addEventListener('input',function(){if(!D)return;S.q=this.value.trim();S.n=50;draw()});
$('#ps .mr').addEventListener('click',function(){S.n+=100;draw()});
/* 비교 */
function cmp(){
 var a=by(cp[0]),b=by(cp[1]);$$('#cmp input').forEach(function(x,i){x.value=cp[i]||''});if(!a||!b)return;
 function g5(r){return r[5][0]&&r[5][4]?(r[5][4]/r[5][0]-1)*100:null}
 function bo(r){var s=r[7].reduce(function(x,y){return x+y},0);return s?r[7][4]/s*100:null}
 var R=[['평균연봉',a[5][4],b[5][4],function(v){return na(v,'만 원')},1],['신입초봉',a[6][4],b[6][4],function(v){return na(v,'만 원')},1],['평균연봉<br>전년 대비',ch(a,5),ch(b,5),pc],['평균연봉<br>4년 상승률',g5(a),g5(b),pc],['성과상여금<br>비중',bo(a),bo(b),function(v){return v===null?'미공시':v.toFixed(1)+'%'}],['평균 근속',a[9],b[9],function(v){return v?(v/12).toFixed(1)+'년':'미공시'}],['일반정규직',a[10],b[10],function(v){return v?f(v)+'명':'<span class="na">미공시</span>'}],['평균연봉<br>세후 월',net(a[5][4]),net(b[5][4]),function(v){return v?'약 '+f(v/1e4)+'만 원':'미공시'},1],['초봉<br>세후 월',net(a[6][4]),net(b[6][4]),function(v){return v?'약 '+f(v/1e4)+'만 원':'<span class="na">미공시</span>'},1]];
 $('#cmp table').innerHTML='<thead><tr><th></th><th>'+esc(a[0])+'</th><th>'+esc(b[0])+'</th></tr></thead><tbody>'+R.map(function(x){return'<tr><td>'+x[0]+'</td>'+[1,2].map(function(i){return'<td class="num'+(x[4]&&x[1]&&x[2]&&x[i]>x[3-i]?' w':'')+'">'+x[3](x[i])+'</td>'}).join('')+'</tr>'}).join('')+'</tbody>';
 var d=a[5][4]-b[5][4],e=a[6][4]&&b[6][4]?a[6][4]-b[6][4]:null,w=function(x){return x>0?a[0]:b[0]};
 $('#cmp .sy').textContent=a[0]===b[0]?'서로 다른 두 기관을 골라 주세요.':(Math.round(d/10)===0?'두 기관의 평균연봉은 거의 같습니다.':'평균연봉은 '+w(d)+' 쪽이 '+f(Math.abs(d)/10)+'만 원 많습니다.')+(e===null?' 초봉은 한쪽이 공시되지 않아 비교할 수 없습니다.':Math.round(e/10)===0?' 초봉은 거의 같습니다.':' 초봉은 '+w(e)+' 쪽이 '+f(Math.abs(e)/10)+'만 원 많습니다.');
}
$$('#cmp .ci').forEach(function(w,i){
 var x=$('input',w),s=$('.sg',w);
 function open(){var q=nm(x.value),L=!q?[]:D.filter(function(r){return nm(r[0]).indexOf(q)>=0||(AL[r[0]]||'').split(' ').some(function(a){return a&&nm(a).indexOf(q)===0})}).slice(0,6);s.innerHTML=L.length?L.map(function(r){return'<button type="button" data-k="'+esc(r[0])+'">'+esc(r[0])+'<small>'+T[r[1]]+'</small></button>'}).join(''):q?'<p>찾는 기관이 없어요.</p>':'';s.hidden=!q}
 x.addEventListener('focus',function(){x.select()});x.addEventListener('input',function(){if(D)open()});
 s.addEventListener('mousedown',function(e){e.preventDefault()});
 s.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;cp[i]=b.dataset.k;s.hidden=true;cmp();x.blur()});
 x.addEventListener('keydown',function(e){if(e.key==='Enter'){var b=$('button',s);if(b&&!s.hidden)b.click();e.preventDefault()}});
 x.addEventListener('blur',function(){setTimeout(function(){s.hidden=true;x.value=cp[i]},150)});
});
fetch('/data/public-salary.json?v=__V__').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){D=j.rows;S.q=$('#ps .hs').value.trim();draw();cmp()}).catch(function(){$('#ps .ln').textContent='자료를 불러오지 못했어요. 새로고침해 주세요. 아래는 평균연봉 상위 50곳입니다.'});
window.__net=net;
})();
