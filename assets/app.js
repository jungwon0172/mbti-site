(function(){
'use strict';
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var KEY={saved:'mbti.saved',read:'mbti.read',theme:'mbti.theme',big:'mbti.big',type:'mbti.type',consent:'mbti.consent'};
function get(k){try{return localStorage.getItem(k)}catch(e){return null}}
function set(k,v){try{localStorage.setItem(k,v);return true}catch(e){toast('이 브라우저에서는 저장할 수 없어요');return false}}
function ids(k){try{var a=JSON.parse(get(k)||'[]');return Array.isArray(a)?a.filter(function(x){return typeof x==='string'&&/^[0-9a-f]{8}$/.test(x)}):[]}catch(e){return []}}
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return '&#'+c.charCodeAt(0)+';'})}
var tt;function toast(m){var t=$('.toast');if(!t){t=document.createElement('div');t.className='toast';t.setAttribute('role','status');document.body.appendChild(t)}t.textContent=m;t.hidden=false;clearTimeout(tt);tt=setTimeout(function(){t.hidden=true},2200)}
// 책 데이터는 필요할 때만 불러옴
var data;function books(){return data||(data=fetch('/assets/books.json?v='+document.documentElement.dataset.v).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(a){return a.map(function(x){return {id:x[0],t:x[1],a:x[2],y:x[3],g:x[4],p:x[5],l:x[6],m:x[7],r:x[8],s:x[9]}})}).catch(function(){data=null;toast('책 목록을 불러오지 못했어요');return []}))}
var LV=['','입문','중급','도전'];
function url(b){return b.s?'/book/'+b.s+'.html':'/mbti/'+b.y.toLowerCase()+'.html#b-'+b.id}
function hrs(b){return Math.max(1,Math.round(b.p*[0,1.2,1.6,2.2][b.l]/60))}
function norm(s){return String(s).toLowerCase().replace(/[\s·,.:!『』]/g,'')}
function row(b,extra){return '<li><div><a href="'+url(b)+'"><b>'+esc(b.t)+'</b></a> <span class="m">'+esc(b.a)+'</span><br><span class="m">'+b.y+' · '+esc(b.g)+' · 약 '+b.p+'쪽 · '+LV[b.l]+' · '+esc(b.m)+'</span></div>'+(extra||'<button type="button" data-save="'+b.id+'">담기</button>')+'</li>'}
// 화면 설정
function theme(){return document.documentElement.dataset.theme}
$$('[data-act=theme]').forEach(function(b){var f=function(){b.textContent=theme()==='light'?'어둡게':'밝게'};f();b.onclick=function(){var n=theme()==='light'?'dark':'light';document.documentElement.dataset.theme=n;set(KEY.theme,n);f()}});
$$('[data-act=big]').forEach(function(b){var f=function(){var on=document.documentElement.dataset.big==='1';b.textContent=on?'보통 글씨':'큰 글씨';b.setAttribute('aria-pressed',on)};f();b.onclick=function(){var n=document.documentElement.dataset.big==='1'?'0':'1';document.documentElement.dataset.big=n;set(KEY.big,n);f()}});
// 담기·읽음
function sync(){var s=ids(KEY.saved),r=ids(KEY.read);
 $$('[data-save]').forEach(function(b){var on=s.indexOf(b.dataset.save)>=0;b.setAttribute('aria-pressed',on);b.textContent=on?'담았어요':'담기'});
 $$('[data-read]').forEach(function(b){var on=r.indexOf(b.dataset.read)>=0;b.setAttribute('aria-pressed',on);b.textContent=on?'읽음 취소':'읽었어요'});
 $$('[data-book]').forEach(function(l){l.classList.toggle('is-read',r.indexOf(l.dataset.book)>=0)});
 $$('.spine').forEach(function(l){l.classList.toggle('done',r.indexOf(l.dataset.id)>=0)});
 var p=$('#typeProg');if(p){var all=$$('[data-book]'),n=all.filter(function(l){return r.indexOf(l.dataset.book)>=0}).length;p.querySelector('span').textContent=all.length+'권 중 '+n+'권 읽음';p.querySelector('i').style.width=(n/all.length*100)+'%'}}
function toggle(k,id,on,off){var a=ids(k),i=a.indexOf(id);if(i>=0)a.splice(i,1);else a.unshift(id);if(set(k,JSON.stringify(a))){toast(i>=0?off:on);sync();document.dispatchEvent(new Event('shelf'))}}
document.addEventListener('click',function(e){var b=e.target.closest('[data-save],[data-read],[data-del]');if(!b)return;
 if(b.dataset.save)toggle(KEY.saved,b.dataset.save,'내 서랍에 담았어요','내 서랍에서 뺐어요');
 else if(b.dataset.read)toggle(KEY.read,b.dataset.read,'읽음 도장을 찍었어요','도장을 지웠어요');
 else toggle(b.dataset.del==='r'?KEY.read:KEY.saved,b.dataset.id,'','목록에서 뺐어요')});
sync();
// 검색
$$('form[data-search]').forEach(function(f){var i=$('input',f),o=$('#'+f.dataset.search),n=0;function go(){var q=norm(i.value),k=++n;if(!q){o.hidden=true;return}books().then(function(a){if(k!==n)return;var r=a.filter(function(b){return norm(b.t).indexOf(q)>=0||norm(b.a).indexOf(q)>=0||norm(b.y)===q}).slice(0,8);o.innerHTML=r.map(function(b){return '<a href="'+url(b)+'"><b>'+esc(b.t)+'</b> <span>'+esc(b.a)+' · '+b.y+'</span></a>'}).join('')||'<p>찾는 책이 없어요. 다른 낱말로 찾아보세요.</p>';o.hidden=false})}
 i.addEventListener('input',go);f.addEventListener('submit',function(e){e.preventDefault();if(i.value.trim())location.href='/books.html?q='+encodeURIComponent(i.value.trim())})});
// 내 유형 기억
var my=get(KEY.type);if(/^[EI][NS][TF][JP]$/.test(my||'')){$$('.catalog-tab').forEach(function(a){if(a.dataset.type===my)a.classList.add('mine')});var mb=$('#myType');if(mb){mb.hidden=false;mb.innerHTML='내 유형으로 정한 <a class="link" href="/mbti/'+my.toLowerCase()+'.html">'+my+' 책장</a>으로 바로 갈 수 있어요.'}}
$$('[data-mine]').forEach(function(b){function f(){var on=get(KEY.type)===b.dataset.mine;b.setAttribute('aria-pressed',on);b.textContent=on?'내 유형으로 정했어요':'내 유형으로 정하기'}f();b.onclick=function(){if(get(KEY.type)===b.dataset.mine){try{localStorage.removeItem(KEY.type)}catch(e){}}else set(KEY.type,b.dataset.mine);f()}});
// 오늘의 한 권
var td=$('#today');if(td){var show=function(b){td.innerHTML='<div><h3>'+esc(b.t)+'</h3><span class="b-auth">'+esc(b.a)+'</span><p>'+esc(b.r)+'. '+b.y+' 목록에 있는 책이고, 읽는 데 약 '+hrs(b)+'시간 걸려요.</p></div><div class="actions"><a class="btn" href="'+url(b)+'">자세히 보기</a><button class="btn ghost" type="button" id="again">다시 뽑기</button></div>';$('#again').onclick=function(){books().then(function(a){show(a[Math.floor(Math.random()*a.length)])})}};
 books().then(function(a){if(!a.length)return;var d=new Date(),n=Math.floor((Date.UTC(d.getFullYear(),d.getMonth(),d.getDate()))/864e5);show(a[(n*137)%a.length])})}
// 전체 책 목록
var bl=$('#bookList');if(bl){var F={q:$('#fq'),g:$('#fg'),p:$('#fp'),l:$('#fl'),m:$('#fm'),y:$('#fy'),o:$('#fo')},u=new URLSearchParams(location.search);['q','g','p','l','m','y','o'].forEach(function(k){if(u.get(k)){F[k].value=u.get(k);if(F[k].selectedIndex===-1)F[k].selectedIndex=0}});
 var draw=function(push){books().then(function(a){if(!a.length)return;var q=norm(F.q.value),p=F.p.value,r=a.filter(function(b){return(!q||norm(b.t).indexOf(q)>=0||norm(b.a).indexOf(q)>=0)&&(!F.g.value||b.g===F.g.value)&&(!F.l.value||b.l==F.l.value)&&(!F.m.value||b.m===F.m.value)&&(!F.y.value||b.y===F.y.value)&&(!p||(p==='s'?b.p<=200:p==='m'?b.p>200&&b.p<=400:p==='l'?b.p>400&&b.p<=800:b.p>800))});
  var o=F.o.value,c=function(x,y){return x.localeCompare(y,'ko')};r.sort(function(x,y){return(o==='a'?c(x.a,y.a):o==='g'?c(x.g,y.g):o==='p'?x.p-y.p:0)||c(x.t,y.t)});var last='';
  bl.innerHTML=r.map(function(b){var h='',k=o==='a'?b.a:o==='g'?b.g:'';if(k&&k!==last){last=k;h='<li class="group">'+esc(k)+'</li>'}return h+row(b)}).join('')||'<li>조건에 맞는 책이 없어요. 조건을 하나 줄여 보세요.</li>';$('#cnt').textContent=r.length+'권';sync();
  if(push){var s=new URLSearchParams();Object.keys(F).forEach(function(k){if(F[k].value)s.set(k,F[k].value)});history.replaceState(null,'',location.pathname+(s.toString()?'?'+s:''))}})};
 Object.keys(F).forEach(function(k){F[k].addEventListener(k==='q'?'input':'change',function(){draw(true)})});$('#freset').onclick=function(){Object.keys(F).forEach(function(k){F[k].value=''});draw(true)};if(location.search)draw(false)}
// 간단 고르기
var qf=$('#quiz');if(qf)qf.addEventListener('submit',function(e){e.preventDefault();var v=['a','b','c','d'].map(function(n){var c=$('input[name='+n+']:checked',qf);return c?c.value:''});var o=$('#quizOut');if(v.indexOf('')>=0){toast('네 질문에 모두 답해 주세요');return}var t=v.join('');o.hidden=false;o.innerHTML='<h2>'+t+' 책장부터 보세요</h2><p>네 가지 답을 이은 출발점이에요. 정식 MBTI 검사 결과가 아니니, 설명이 어색하면 글자 하나가 다른 유형도 함께 보세요.</p><div class="actions"><a class="btn" href="/mbti/'+t.toLowerCase()+'.html">'+t+' 책 20권 보기</a><a class="btn ghost" href="/types.html">비슷한 유형 구분하기</a></div>';o.scrollIntoView({block:'center'})});
// 궁합 추천
var mf=$('#match');if(mf){var A=$('#ma'),B=$('#mb'),out=$('#matchOut');var q0=new URLSearchParams(location.search);if(/^[EI][NS][TF][JP]$/.test(q0.get('a')||my||''))A.value=q0.get('a')||my;if(/^[EI][NS][TF][JP]$/.test(q0.get('b')||''))B.value=q0.get('b');
 var MSG=[['에너지를 얻는 방식','혼자 정리할 시간과 함께 이야기할 시간을 번갈아 두세요.'],['먼저 보는 것','한 사람은 장면을, 한 사람은 의미를 말해 주면 한 권이 두 배로 넓어져요.'],['판단하는 기준','옳고 그름보다 인물이 왜 그랬는지를 먼저 이야기하세요.'],['읽는 속도와 계획','날짜는 정하되 다 못 읽어도 만나는 것으로 해 두세요.']];
 var pick=function(all,from,to,skip){var L=all.filter(function(b){return b.y===to}),g={},m={};L.forEach(function(b){g[b.g]=(g[b.g]||0)+1;m[b.m]=(m[b.m]||0)+1});return all.filter(function(b){return b.y===from&&skip.indexOf(b.id)<0}).map(function(b){return[(g[b.g]||0)*1.5+(m[b.m]||0)-b.p/250-b.l*1.5,b]}).sort(function(x,y){return y[0]-x[0]}).map(function(x){return x[1]})};
 var run=function(){books().then(function(all){if(!all.length)return;var a=A.value,b=B.value,h='',same=[0,1,2,3].filter(function(i){return a[i]===b[i]}).length;
  if(a===b){var s=all.filter(function(x){return x.y===a}).sort(function(x,y){return x.p*x.l-y.p*y.l}).slice(0,4);h='<h2>'+a+' 두 사람</h2><p class="lead">취향이 비슷할 가능성이 커요. 짧고 부담 없는 책부터 같이 읽고, 두 번째는 '+a+' 책장의 "반대 취향" 책에서 골라 보세요.</p><ul class="list">'+s.map(function(x){return row(x)}).join('')+'</ul>'}
  else{var x=pick(all,a,b,[]).slice(0,3),y=pick(all,b,a,[]).slice(0,3),both=[x[0],y[0]].sort(function(m,n){return m.p*m.l-n.p*n.l})[0];h='<h2>'+a+' × '+b+'</h2><p class="lead">네 글자 중 '+same+'개가 같아요. '+[0,1,2,3].filter(function(i){return a[i]!==b[i]}).slice(0,2).map(function(i){return MSG[i][0]+'이 다를 수 있어요. '+MSG[i][1]}).join(' ')+'</p><h3>첫 책으로 추천</h3><ul class="list">'+row(both)+'</ul><h3 class="sec">'+a+' 책장에서 '+b+'에게 건넬 책</h3><ul class="list">'+x.filter(function(z){return z!==both}).map(function(z){return row(z)}).join('')+'</ul><h3 class="sec">'+b+' 책장에서 '+a+'에게 건넬 책</h3><ul class="list">'+y.filter(function(z){return z!==both}).map(function(z){return row(z)}).join('')+'</ul>'}
  out.innerHTML=h;sync();history.replaceState(null,'','?a='+a+'&b='+b)})};mf.addEventListener('submit',function(e){e.preventDefault();run()});if(q0.get('a')&&q0.get('b'))run()}
// 내 서랍
var sh=$('#shelfPage');if(sh){var sel=null;var dr=function(){books().then(function(a){var by={};a.forEach(function(b){by[b.id]=b});var f=function(k){return ids(k).map(function(i){return by[i]}).filter(Boolean)},s=f(KEY.saved),r=f(KEY.read);
  $('#sv').innerHTML=s.map(function(b){return row(b,'<button type="button" data-del="s" data-id="'+b.id+'">빼기</button>')}).join('')||'<li><span class="m">아직 담은 책이 없어요. 유형별 책장에서 "담기"를 눌러 보세요.</span></li>';
  $('#rd').innerHTML=r.map(function(b){return row(b,'<button type="button" data-del="r" data-id="'+b.id+'">빼기</button>')}).join('')||'<li><span class="m">읽은 책에 "읽었어요"를 누르면 여기에 모여요.</span></li>';
  $('#svn').textContent=s.length;$('#rdn').textContent=r.length;$('#tools').hidden=!(s.length||r.length);
  var pool=s.concat(r.filter(function(b){return s.indexOf(b)<0}));if(!sel)sel=pool.slice(0,3).map(function(b){return b.id});sel=sel.filter(function(i){return by[i]&&pool.indexOf(by[i])>=0});
  $('#pick3').innerHTML=pool.slice(0,30).map(function(b){return '<button type="button" class="chip" data-p="'+b.id+'" aria-pressed="'+(sel.indexOf(b.id)>=0)+'">'+esc(b.t)+'</button>'}).join('');
  $$('[data-p]').forEach(function(b){b.onclick=function(){var i=sel.indexOf(b.dataset.p);if(i>=0)sel.splice(i,1);else{if(sel.length>2){toast('세 권까지 고를 수 있어요');return}sel.push(b.dataset.p)}dr()}});paint(sel.map(function(i){return by[i]}));
  $('#export').onclick=function(){var now=Date.now(),o={v:2,exportedAt:now,books:pool.map(function(b){var d=r.indexOf(b)>=0;return{id:'mbti-'+b.id,title:b.t,author:b.a,status:d?'done':'want',pages:b.p,updatedAt:now}})};var c=btoa(encodeURIComponent(JSON.stringify(o)).replace(/%([0-9A-F]{2})/g,function(m,p){return String.fromCharCode('0x'+p)}));var ta=$('#code');ta.value=c;ta.hidden=false;$('#go').hidden=false;(navigator.clipboard?navigator.clipboard.writeText(c):Promise.reject()).then(function(){toast('코드를 복사했어요')}).catch(function(){ta.select();toast('코드를 길게 눌러 복사해 주세요')})}})};
 var paint=function(l){var c=$('#card'),x=c.getContext('2d'),t=get(KEY.type)||'';(document.fonts?Promise.all([document.fonts.load('700 60px "Noto Serif KR"','책장'),document.fonts.load('400 30px "Noto Sans KR"','책장')]).catch(function(){}):Promise.resolve()).then(function(){x.fillStyle='#16233b';x.fillRect(0,0,1080,1080);x.fillStyle='#f1ecdc';x.fillRect(70,70,940,940);x.fillStyle='#d9a441';x.fillRect(70,70,940,16);x.fillStyle='#5f5746';x.font='400 32px "Noto Sans KR",sans-serif';x.fillText('MBTI 책장 대출카드',130,170);x.fillStyle='#241c10';x.font='700 62px "Noto Serif KR",serif';x.fillText((t?t+'의 ':'내가 고른 ')+'책 '+l.length+'권',130,260);x.strokeStyle='#d9cfb0';x.lineWidth=3;
  var fit=function(s,w){if(x.measureText(s).width<=w)return s;while(s&&x.measureText(s+'…').width>w)s=s.slice(0,-1);return s+'…'};l.forEach(function(b,i){var y=380+i*180;x.beginPath();x.moveTo(130,y-70);x.lineTo(950,y-70);x.stroke();x.fillStyle='#241c10';x.font='700 46px "Noto Serif KR",serif';x.fillText(fit(b.t,810),130,y+4);x.fillStyle='#5f5746';x.font='400 32px "Noto Sans KR",sans-serif';x.fillText(fit(b.a+' · '+b.g,810),130,y+58)});x.fillStyle='#5f5746';x.font='400 28px "Noto Sans KR",sans-serif';x.fillText(location.host,130,955)})};
 $('#dl').onclick=function(){$('#card').toBlob(function(b){var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='mbti-books.png';a.click();setTimeout(function(){URL.revokeObjectURL(a.href)},5000)})};
 $('#share').onclick=function(){$('#card').toBlob(function(b){var f=new File([b],'mbti-books.png',{type:'image/png'});if(navigator.canShare&&navigator.canShare({files:[f]}))navigator.share({files:[f],title:'내가 고른 책'}).catch(function(){});else toast('이 기기에서는 이미지 저장을 이용해 주세요')})};
 document.addEventListener('shelf',dr);dr()}
// 쿠키 선택: 선택 전·거부는 비맞춤 광고
function ask(force){if((get(KEY.consent)!==null&&!force)||$('.consent'))return;var d=document.createElement('div');d.className='consent';d.setAttribute('role','region');d.setAttribute('aria-label','광고 쿠키 선택');d.innerHTML='<p>광고 쿠키로 맞춤 광고를 보여 드려도 될까요? 거부해도 사이트는 똑같이 쓸 수 있고, 맞춤이 아닌 광고만 나와요. <a href="/privacy.html">자세히 보기</a></p><div class="actions"><button class="btn" type="button" data-c="0">거부</button><button class="btn" type="button" data-c="1">허용</button></div>';document.body.appendChild(d);d.addEventListener('click',function(e){var c=e.target.dataset.c;if(!c)return;set(KEY.consent,c);(window.adsbygoogle=window.adsbygoogle||[]).requestNonPersonalizedAds=c==='1'?0:1;d.remove();toast(force?'선택을 바꿨어요. 다음 페이지부터 적용돼요':'선택을 저장했어요')})}
$$('[data-act=consent]').forEach(function(b){b.onclick=function(){ask(true)}});ask(false);
})();
