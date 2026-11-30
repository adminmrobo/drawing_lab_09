/* ===================== 실전 연습장 (09 헤어 캐스팅 편) ===================== */
function practice(){var root=document.getElementById('practice');if(!root)return;var tabs=root.querySelectorAll('.tabs button'),scenes=root.querySelectorAll('.scene');
  function show(id){tabs.forEach(function(b){b.classList.toggle('on',b.dataset.t===id);});scenes.forEach(function(s){s.classList.toggle('on',s.id===id);});if(history.replaceState)history.replaceState(null,'','#'+id);}
  tabs.forEach(function(b){b.addEventListener('click',function(){show(b.dataset.t);});});var hsh=(location.hash||'').slice(1);show([].some.call(scenes,function(s){return s.id===hsh;})?hsh:'casting');
  casting();darkroom();workshop();desk();}
function wire(S,f){S.querySelectorAll('.ctrl input,.ctrl select').forEach(function(i){i.addEventListener(i.tagName==='SELECT'||i.type==='checkbox'?'change':'input',f);});}
function sv(S,cls,W,H,label){var s=el('svg',{viewBox:'0 0 '+W+' '+H,role:'img','aria-label':label});var g=S.querySelector(cls);g.innerHTML='';g.appendChild(s);el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);return s;}
function qv(S,n){var e=S.querySelector('[name='+n+']');return e.type==='checkbox'?e.checked:(e.tagName==='SELECT'?e.value:+e.value);}

/* 캐스팅 보드: 배역마다 판정 규칙 */
var C0P=[0.5,0.3,0.6,0.6,0.3],HERO=[0.4,1,0.8,1.0,0.2];
function sameAx(a,b){var n=0;for(var i=0;i<5;i++)if(Math.abs(a[i]-b[i])<=0.1)n++;return n;}
var ROLE={hero:['주인공 · 하루','haru',function(v){var d=dist(v,C0P);return [['군중 중심에서 0.7 이상',d>=0.7,f2(d,2)],['실루엣 둥글게(0.4 이하)',v[4]<=0.4,f2(v[4],2)],['단정함 0.6 이상',v[2]>=0.6,f2(v[2],2)]];}],
 vopp:['정반대형 빌런 · 모아','moa',function(v){var d=dist(v,HERO);return [['주인공과 1.5 이상',d>=1.5,f2(d,2)],['실루엣 뾰족(0.6 이상)',v[4]>=0.6,f2(v[4],2)],['같은 축 1개 이하',sameAx(v,HERO)<=1,sameAx(v,HERO)+'개']];}],
 vmir:['거울형 빌런 · 모아','moa',function(v){var d=dist(v,HERO);return [['주인공과 0.9~1.5',d>=0.9&&d<1.5,f2(d,2)],['주인공과 같은 축 2개 이상',sameAx(v,HERO)>=2,sameAx(v,HERO)+'개'],['실루엣 뾰족(0.6 이상)',v[4]>=0.6,f2(v[4],2)]];}],
 rival:['라이벌 · 시아','sia',function(v){var d=dist(v,HERO),c=dist(v,C0P);return [['주인공과 0.4~0.9',d>=0.4&&d<0.9,f2(d,2)],['군중 중심에서 0.5 이상',c>=0.5,f2(c,2)],['대칭 0.7 이상(단정한 라이벌)',v[3]>=0.7,f2(v[3],2)]];}]};
function casting(){var S=document.getElementById('casting');if(!S)return;var touched=false,hit={};
  function upd(e){if(e&&e.target&&e.target.name!=='role')touched=true;var rk=qv(S,'role'),R_=ROLE[rk],v=[0,1,2,3,4].map(function(i){return qv(S,'a'+i);});var it=R_[2](v),all=it.every(function(x){return x[1];});if(all&&touched)hit[rk]=1;
    board(S.querySelector('.board'),it.map(function(x){return [x[0]+' ('+x[2]+')',x[1]?'맞음':'아직',x[1]];}));
    var s=sv(S,'.g1',430,300,'내 분장');hairArt(s,215,130,70,v,{who:R_[1],ex:rk.charAt(0)==='v'?'glare':'smile'});ktxt(s,215,270,R_[0]+' '+vtxt(v),{size:12.5,anchor:'middle',fill:C.ink});
    var s2=sv(S,'.g2',430,300,'비교');hairArt(s2,110,120,48,HERO,{who:'haru',ex:'smile'});ktxt(s2,110,215,'주인공(기준)',{size:12,anchor:'middle'});
    CROWD.forEach(function(k,i){hairArt(s2,250+i*60,130,24,CAST[k][2],{who:k});});ktxt(s2,310,190,'엑스트라',{size:12,anchor:'middle'});
    say(S.querySelector('.talk'),[all?['doctor','e08','박사','좋아, '+R_[0]+' 배역으로 갑니다. 거리가 연출 의도와 맞아요.']:['fruitfly','e09','초파리','아직 걸리는 줄이 있어. 빨간 줄의 축만 하나씩 움직여 봐.']]);
    missions(S.querySelector('.missions'),[!!hit.hero,!!hit.vmir,Object.keys(hit).length>=4],touched);}
  wire(S,upd);upd();}

/* 흑화 편집실: t가 주어지면 가장 가까운 견본 맞히기 */
function darkroom(){var S=document.getElementById('darkroom');if(!S)return;var touched=false,right=0,seenT={},streak=0;
  var opts=S.querySelector('.hopts');opts.innerHTML=HS.map(function(x){return '<button type="button" class="btn" data-k="'+x[0]+'">'+x[1]+'</button>';}).join('');
  function cur(){var t=+qv(S,'t');var M=lerpV(CAST.hero[2],CAST.vopp[2],t);return [t,M,nearest(M)];}
  function draw(msg){var c=cur();var s=sv(S,'.g1',430,300,'장면');hairArt(s,215,130,70,c[1],{who:'haru',ex:c[0]>0.6?'glare':'neutral'});ktxt(s,215,270,'t = '+c[0]+' · '+vtxt(c[1]),{size:12.5,anchor:'middle'});
    S.querySelector('.g1').setAttribute('data-ans',c[2][0][0]);board(S.querySelector('.board'),[['맞힌 수',String(right),right>0],['연속',String(streak),streak>=3]]);
    if(msg)say(S.querySelector('.talk'),[msg]);missions(S.querySelector('.missions'),[streak>=3,Object.keys(seenT).length>=3,right>=5],touched);}
  opts.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){touched=true;var c=cur();var ok=b.dataset.k===c[2][0][0];
    if(ok){right++;streak++;seenT[c[0]]=1;}else streak=0;
    draw(ok?['doctor','e08','박사','맞아요. '+c[2][0][1]+'까지 거리 '+f2(c[2][1],3)+' — 분장팀이 이 이름으로 준비합니다.']:['jupanbot','e16','주판봇','앗, 아니에요! 가장 가까운 건 '+c[2][0][1]+'(거리 '+f2(c[2][1],3)+')였어요.']);});});
  wire(S,function(){draw();});draw();}

/* 헤어 문장 공방 */
var WS_AX=['hair length (short to long)','how much hair is tied up (loose to fully tied)','neatness (messy to tidy)','symmetry (asymmetric to symmetric)','silhouette (rounded to spiky)'];
function workshop(){var S=document.getElementById('workshop');if(!S)return;var touched=false,hit={};
  function upd(e){if(e&&e.target&&e.target.name!=='job')touched=true;var job=qv(S,'job'),who=qv(S,'who'),ax=+qv(S,'ax'),fix=qv(S,'fix'),mk=qv(S,'mk'),back=qv(S,'back'),neg=qv(S,'neg'),n=+qv(S,'n');
    var NM={haru:'Haru',sia:'Sia',moa:'Moa'};var lines=['Character: '+NM[who]+' (adult in her twenties), attached reference sheet.'];
    if(fix)lines.push('Keep exactly the same: face, eye color, outfit, expression (calm smile), lighting, framing.');
    if(mk)lines.push(who==='haru'?'Keep her identity marks: TWO round buns on top, ONE navy streak in the center of the bangs, pink hair color.':who==='moa'?'Keep her identity marks: white frilled headband, white ribbon over her LEFT ear, ash-beige hair color.':'Keep her identity marks: jet-black hair color, no hair accessories.');
    lines.push(n===1?'Change only: '+WS_AX[ax]+'.':'Make '+n+' versions in a grid. Change ONLY '+WS_AX[ax]+', in even steps from 0 to 1.');
    if(back)lines.push('Add a small round inset showing the back of the head for each version.');
    if(neg)lines.push('No text, no letters, no numbers, no school uniform, not childlike, adult proportions.');
    S.querySelector('.g1 pre').textContent=lines.join('\n');
    var need={sheet:[fix,mk,n===9,back,neg],role:[fix,mk,n===1,neg],scene:[fix,mk,n===5,neg]}[job];var lab={sheet:['고정 문장','캐릭터 표지','9장','뒷모습 확대','금지 줄'],role:['고정 문장','캐릭터 표지','1장','금지 줄'],scene:['고정 문장','캐릭터 표지','5장(t = 0, 0.25, 0.5, 0.75, 1)','금지 줄']}[job];
    var ok=need.every(Boolean);board(S.querySelector('.board'),lab.map(function(l,i){return [l,need[i]?'있음':'빠짐',need[i]];}));
    if(ok&&touched){hit[job]=1;if(job==='sheet'&&ax===1)hit.tie=1;}
    var s=sv(S,'.g2',430,240,'미리 보기');for(var i=0;i<Math.min(n,5);i++){var v=CAST.hero[2].slice();v[ax]=n===1?0.5:i/Math.max(1,Math.min(n,5)-1);hairArt(s,50+i*82,110,28,v,{who:who,mark:mk,ex:'smile'});}
    ktxt(s,215,215,n>5?'(앞 다섯 장만 미리 보기)':'',{size:11.5,anchor:'middle'});
    missions(S.querySelector('.missions'),[!!hit.sheet,!!hit.tie,!!hit.sheet&&!!hit.role&&!!hit.scene],touched);}
  wire(S,upd);var cp=S.querySelector('.copy');if(cp)cp.addEventListener('click',function(){var t=S.querySelector('.g1 pre').textContent;if(navigator.clipboard)navigator.clipboard.writeText(t).then(function(){cp.textContent='복사했습니다';},function(){cp.textContent='직접 선택해 복사하세요';});});upd();}

/* 진단 데스크 */
var DESK=[['가장 반대라던 두 헤어가 그림으로 보니 거의 같은 머리다','① 묶음 축을 정면만 보고 매김'],['정돈 점수는 높은데 그림 속 머리는 부스스하다','① 축 방향을 거꾸로 매김'],
 ['빌런 분장을 하니 하루의 번 두 개가 없어져 누군지 모른다','② 캐릭터 표지를 축처럼 바꿈'],['머리만 바꿨는데 얼굴까지 화난 얼굴이 되었다','② 표정을 고정하지 않음'],
 ['엑스트라의 머리가 주인공보다 눈에 띈다','③ 엑스트라가 군중 중심에서 멂'],['빌런이 다른 작품의 사람처럼 따로 논다','③ 대립 거리가 최대에 가까움'],
 ['그림자만 보면 주인공과 빌런을 구별하지 못한다','④ 실루엣 축에 무게를 안 줌'],['헤어 시트 아홉 장에서 머리 말고 얼굴과 옷도 달라졌다','⑤ 한 번에 여러 축이 바뀜']];
function desk(){var S=document.getElementById('desk');if(!S)return;var touched=false,cur=0,streak=0,seen={},right=0,wrong=0,R=rng(7);
  var opts=S.querySelector('.deskopts');var order=DESK.map(function(d){return d[1];}).slice().sort();opts.innerHTML=order.map(function(c){return '<button type="button">'+c+'</button>';}).join('');
  function next(){cur=Math.floor(R()*DESK.length);S.querySelector('.sym').textContent='증상: '+DESK[cur][0];}
  function upd(msg){board(S.querySelector('.board'),[['연속 정답',String(streak),streak>=3],['맞힌 종류',Object.keys(seen).length+' / 8',Object.keys(seen).length>=8],['틀림',String(wrong),wrong===0]]);if(msg)say(S.querySelector('.talk'),[msg]);
    missions(S.querySelector('.missions'),[streak>=3,Object.keys(seen).length>=8,right>=5&&wrong===0],touched);}
  opts.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){touched=true;var ok=b.textContent===DESK[cur][1];if(ok){streak++;right++;seen[cur]=1;}else{streak=0;wrong++;}
    upd(ok?['fruitfly','e09','초파리','맞아. '+DESK[cur][1].slice(0,1)+' 항목에서 처음 걸렸어.']:['doctor','e07','박사','다시 보죠. 정답은 "'+DESK[cur][1]+'"입니다. 진단은 늘 ①부터.']);setTimeout(next,450);});});
  next();upd();}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.promptbox .copy');if(!b||b.closest('#workshop'))return;var pre=b.parentNode.querySelector('pre');if(!pre)return;var t=pre.textContent;
  if(navigator.clipboard)navigator.clipboard.writeText(t).then(function(){b.textContent='복사했습니다';},function(){b.textContent='직접 선택해 복사하세요';});else b.textContent='직접 선택해 복사하세요';});
