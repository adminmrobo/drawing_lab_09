/* 구조 먼저 그리기 연구실 09 · 헤어 캐스팅 편 — 실험 패널 모음 (외부 라이브러리 없음) */
(function(){
'use strict';
var NS='http://www.w3.org/2000/svg';
var C={teal:'#0f8f84',orange:'#e8731a',navy:'#1e2f6e',blue:'#2458d6',green:'#13733a',red:'#c9302c',purple:'#6b4fb0',grid:'#e3e8ee',muted:'#5b6874',ink:'#16212b'};
var KFONT='"IBM Plex Sans KR","Malgun Gothic","Noto Sans KR",sans-serif';
var RM=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var P={};

/* ---------- 공용 도구 ---------- */
function el(tag,a,parent){var e=document.createElementNS(NS,tag);for(var k in a){if(a[k]!=null)e.setAttribute(k,a[k]);}if(parent)parent.appendChild(e);return e;}
function ktxt(p,x,y,s,a){a=a||{};var t=el('text',{x:x,y:y,'font-size':a.size||13,fill:a.fill||C.muted,'font-family':KFONT,'text-anchor':a.anchor||'start','font-weight':a.weight||'normal'},p);t.textContent=s;return t;}
function svgOf(h,W,H,label){h.innerHTML='';return el('svg',{viewBox:'0 0 '+W+' '+H,role:'img','aria-label':'실험 그림: '+(label||noteOf(h))},h);}
function noteOf(h){var n=h.parentNode&&h.parentNode.querySelector('.ph small');return n?n.textContent:'';}
function canvasOf(h,W,H,mw){h.innerHTML='';var c=document.createElement('canvas');c.width=W;c.height=H;c.style.width='100%';c.style.maxWidth=(mw||W*1.2)+'px';c.style.margin='0 auto';c.style.height='auto';c.style.display='block';c.style.borderRadius='10px';c.setAttribute('role','img');c.setAttribute('aria-label','실험 그림: '+noteOf(h));h.appendChild(c);return c;}
function out(h){return h.parentNode.querySelector('.readout');}
function ctl(h){return h.parentNode.querySelector('.ctrl');}
function f2(v,d){d=d==null?2:d;if(d===0)return String(Math.round(v));var m=Math.pow(10,d);var s=(Math.round(v*m)/m).toFixed(d);s=s.replace(/\.?0+$/,'');if(s==='-0')s='0';return s;}
function num(v,d){return v<0?'−'+f2(-v,d):f2(v,d);}
function clamp(v,a,b){return Math.max(a,Math.min(b,v));}
function lerp(a,b,t){return a+(b-a)*t;}
function hex(c){c=c.replace('#','');return[parseInt(c.substr(0,2),16),parseInt(c.substr(2,2),16),parseInt(c.substr(4,2),16)];}
function rgb(a){return 'rgb('+a.map(function(v){return Math.round(clamp(v,0,255));}).join(',')+')';}
function mix(c1,c2,t){var a=hex(c1),b=hex(c2);return rgb([lerp(a[0],b[0],t),lerp(a[1],b[1],t),lerp(a[2],b[2],t)]);}
function shade(c,k){var a=hex(c);return rgb([a[0]*k,a[1]*k,a[2]*k]);}
function rad(d){return d*Math.PI/180;}
function seg(h,sel,cb){var bs=ctl(h).querySelectorAll(sel);bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.classList.remove('on');});b.classList.add('on');cb(b);});});}
function rng(seed){var s=seed>>>0||1;return function(){s=(s*1664525+1013904223)>>>0;return s/4294967296;};}
function onIn(inp,f){inp.addEventListener('input',f);}
function svgPt(s,e){var m=s.getScreenCTM().inverse();var q=s.createSVGPoint();q.x=e.clientX;q.y=e.clientY;return q.matrixTransform(m);}

function board(el_,items){el_.innerHTML=items.map(function(it){return '<div class="'+(it[2]?'good':'bad')+'"><span>'+it[0]+'</span><b>'+it[1]+'</b></div>';}).join('');}
function say(el_,lines){el_.innerHTML=lines.map(function(l){return '<div class="line"><img src="../assets/chars/'+l[0]+'_'+l[1]+'.webp" alt="" width="48" height="48"><div class="bub"><b>'+l[2]+'</b>'+l[3]+'</div></div>';}).join('');}
function missions(el_,state,touched){el_.querySelectorAll('li').forEach(function(li,i){if(touched&&state[i])li.classList.add('done');});}
var DONE={};
var PC={ink:'#3a3f47',soft:'#9aa5b1',guide:'#e0337f',paper:'#ffffff',hot:'#e8731a',fill:'#dfe6ee'};
function pth(s,d,a){a=a||{};return el('path',{d:d,fill:a.fill||'none',stroke:a.stroke||PC.ink,'stroke-width':a.w||2,'stroke-linecap':'round','stroke-linejoin':'round','stroke-dasharray':a.dash||null,opacity:a.op==null?null:a.op},s);}
function ln(s,x1,y1,x2,y2,a){a=a||{};return el('line',{x1:x1,y1:y1,x2:x2,y2:y2,stroke:a.stroke||PC.ink,'stroke-width':a.w||2,'stroke-linecap':'round','stroke-dasharray':a.dash||null,opacity:a.op==null?null:a.op},s);}
function P2(x,y){return x.toFixed(1)+','+y.toFixed(1);}
function wrapT(t,n){var out=[],cur='';t.split(' ').forEach(function(w){if((cur+' '+w).trim().length>n&&cur){out.push(cur);cur=w;}else cur=(cur?cur+' ':'')+w;});if(cur)out.push(cur);var o2=[];out.forEach(function(l){while(l.length>n+2){o2.push(l.slice(0,n));l=l.slice(n);}o2.push(l);});return o2;}
function wtxt(s,x,y,t,n,lh,a){wrapT(t,n).forEach(function(l,i){ktxt(s,x,y+i*lh,l,a);});}
function pick(h,sel){return ctl(h).querySelector(sel);}
function rv(h,name){var e=pick(h,'[name='+name+']');return e?(e.type==='checkbox'?e.checked:(e.tagName==='SELECT'?e.value:+e.value)):null;}
function allIn(h,f){ctl(h).querySelectorAll('input,select').forEach(function(i){i.addEventListener(i.tagName==='SELECT'||i.type==='checkbox'?'change':'input',f);});}
function bg(s,W,H){el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);}
function seg2(h,cb){var bs=ctl(h).querySelectorAll('button[data-v]');bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.classList.remove('on');});b.classList.add('on');cb(b.dataset.v);});});}
function verdict(ok,txt){return '<span style="color:'+(ok?C.green:C.red)+';font-weight:700">'+(ok?'✔ ':'⚠ ')+txt+'</span>';}
function frame(s,x,y,w,h,a){a=a||{};return el('rect',{x:x,y:y,width:w,height:h,fill:a.fill||PC.paper,stroke:a.stroke||PC.ink,'stroke-width':a.w||1.6,rx:a.rx||0},s);}
var CLIPN=0;
function clipTo(s,x,y,w,h){var id='cl'+(++CLIPN)+'_'+Math.floor(Math.random()*1e6);var d=el('defs',{},s);var c=el('clipPath',{id:id},d);el('rect',{x:x,y:y,width:w,height:h},c);return el('g',{'clip-path':'url(#'+id+')'},s);}
function arrow(s,x1,y1,x2,y2,a){a=a||{};var col=a.stroke||PC.ink,w=a.w||2.4,ang=Math.atan2(y2-y1,x2-x1),L=a.head||10;
  if(a.hollow){var nx=-Math.sin(ang)*w*1.6,ny=Math.cos(ang)*w*1.6;var bx=x2-Math.cos(ang)*L,by=y2-Math.sin(ang)*L;
    el('path',{d:'M'+P2(x1+nx,y1+ny)+' L'+P2(bx+nx,by+ny)+' L'+P2(bx+nx*2.6,by+ny*2.6)+' L'+P2(x2,y2)+' L'+P2(bx-nx*2.6,by-ny*2.6)+' L'+P2(bx-nx,by-ny)+' L'+P2(x1-nx,y1-ny)+'Z',fill:'#fff',stroke:col,'stroke-width':1.8,'stroke-linejoin':'round'},s);return;}
  ln(s,x1,y1,x2-Math.cos(ang)*L*0.6,y2-Math.sin(ang)*L*0.6,{stroke:col,w:w,dash:a.dash});
  el('path',{d:'M'+P2(x2,y2)+' L'+P2(x2-Math.cos(ang-0.45)*L,y2-Math.sin(ang-0.45)*L)+' L'+P2(x2-Math.cos(ang+0.45)*L,y2-Math.sin(ang+0.45)*L)+'Z',fill:col},s);}
/* ===================== 헤어 좌표 — 자료와 그림 함수 (09 헤어 캐스팅 편) ===================== */
/* 헤어 하나 = 숫자 다섯 개 [길이 L, 묶음 T, 정돈 N, 대칭 S, 실루엣 P], 모두 0~1 예시값 */
var AXK=['L','T','N','S','P'];
var AXN=['길이','묶음','정돈','대칭','실루엣'];
var AXE=[['짧다','길다'],['풀었다','묶었다'],['흐트러짐','단정함'],['비대칭','대칭'],['둥근','뾰족한']];
var AXC=['#2458d6','#e8731a','#13733a','#6b4fb0','#c9302c'];
function V(a){return {L:a[0],T:a[1],N:a[2],S:a[3],P:a[4]};}
function arr(v){return [v.L,v.T,v.N,v.S,v.P];}
/* 이름 있는 헤어 견본 11종 */
var HS=[['pixie','픽시 컷',[0.1,0,0.6,0.7,0.6]],['bob','보브',[0.35,0,0.9,1.0,0.1]],['wolf','울프 컷',[0.5,0,0.1,0.3,0.9]],
 ['halfup','하프업(반묶음)',[0.65,0.5,0.6,0.6,0.4]],['pony','하이 포니테일',[0.9,1,0.9,0.9,0.2]],['twin','트윈테일',[0.9,1,0.8,1.0,0.3]],
 ['lowbun','로우 번',[0.6,1,1.0,1.0,0.1]],['messybun','메시 번',[0.6,1,0.2,0.4,0.6]],['sidebraid','사이드 브레이드',[0.8,0.8,0.7,0.1,0.2]],
 ['hime','히메 컷',[0.9,0,1.0,1.0,0.1]],['wave','롱 웨이브',[0.8,0,0.5,0.8,0.3]]];
function hsOf(k){for(var i=0;i<HS.length;i++)if(HS[i][0]===k)return HS[i];return null;}
/* 배역 — 연구실 캐스팅 (예시값) */
var CAST={
 haru0:['하루 · 평소 머리','haru',[0.8,0.5,0.7,1.0,0.3]],
 sia0:['시아 · 평소 머리','sia',[0.9,0,0.9,1.0,0.1]],
 moa0:['모아 · 평소 머리','moa',[0.8,0,0.6,0.9,0.2]],
 x1:['X1 · 엑스트라','x1',[0.2,0.2,0.55,0.5,0.3]],
 x2:['X2 · 엑스트라','x2',[0.5,0.3,0.6,0.6,0.4]],
 x3:['X3 · 엑스트라','x3',[0.8,0.4,0.65,0.7,0.2]],
 hero:['주인공 · 하루','haru',[0.4,1,0.8,1.0,0.2]],
 vopp:['정반대형 빌런 · 모아','moa',[0.6,0,0.2,0,0.8]],
 vmir:['거울형 빌런 · 모아','moa',[0.4,1,0.2,0,0.8]],
 rival:['라이벌 · 시아','sia',[0.9,1,0.9,1.0,0.1]]};
var CROWD=['x1','x2','x3'];
var HC={haru:'#f2a3bf',sia:'#24262e',moa:'#cbb596',x1:'#8a6d55',x2:'#6f84a6',x3:'#a08c5a',gen:'#b8a6d8',doctor:'#3a3d44'};
function dist(a,b,w){var s=0;for(var i=0;i<5;i++){var d=a[i]-b[i];s+=(w?w[i]:1)*d*d;}return Math.sqrt(s);}
function mean(list){var m=[0,0,0,0,0];list.forEach(function(v){for(var i=0;i<5;i++)m[i]+=v[i]/list.length;});return m;}
function sdev(list){var m=mean(list),s=[0,0,0,0,0];list.forEach(function(v){for(var i=0;i<5;i++)s[i]+=(v[i]-m[i])*(v[i]-m[i])/list.length;});return s.map(Math.sqrt);}
function lerpV(a,b,t){return a.map(function(x,i){return x+(b[i]-x)*t;});}
function flip(a,mask){return a.map(function(x,i){return mask[i]?Math.round((1-x)*100)/100:x;});}
function nearest(v){var best=null,bd=9;HS.forEach(function(h){var d=dist(v,h[2]);if(d<bd){bd=d;best=h;}});return [best,bd];}
function vtxt(a){return '('+a.map(function(x){return f2(x,2);}).join(', ')+')';}
function cosAt(a,b,c){var p=0,na=0,nb=0;for(var i=0;i<5;i++){var x=a[i]-c[i],y=b[i]-c[i];p+=x*y;na+=x*x;nb+=y*y;}return p/Math.sqrt(na*nb);}
function band(d){return d<0.4?['헷갈림 — 같은 사람처럼 보인다',C.red]:d<0.9?['라이벌·동료 거리',C.green]:d<1.5?['대립 거리',C.blue]:['정반대 거리',C.purple];}

/* 헤어 그림: g에 (cx,cy) 중심, 머리 반지름 r. v=[L,T,N,S,P]. o={who, mark, sil, hideTie, ex, seed, face} */
function hairArt(g,cx,cy,r,v,o){o=o||{};var L=v[0],T=v[1],N=v[2],S=v[3],Pk=v[4];var who=o.who||'gen';
  var col=o.sil?'#2a2f3a':(o.color||HC[who]||HC.gen),line=o.sil?'#2a2f3a':shade(col.charAt(0)==='#'?col:'#b8a6d8',0.55);
  var R=rng(o.seed||(Math.round(L*7+T*11+N*13+S*17+Pk*19)*101+7));
  var mess=(1-N),spike=r*(0.04+0.3*Pk),lf=1-T;
  function jit(a){return (R()-0.5)*2*a;}
  var side=S<0.5?1:1; var asy=(1-S);
  /* 1. 뒤쪽으로 내려오는 풀린 머리 */
  var yEnd=Math.min(cy+r*1.95,cy+r*(0.15+2.3*L*(0.3+0.7*lf)));var w=r*(1.06+0.22*mess+0.05*(1-L));
  var yl=yEnd+asy*r*0.7,yr=Math.max(cy+r*0.3,yEnd-asy*r*0.45);
  if(lf>0.1||L<0.3){var pts=[];var n=7;pts.push(P2(cx-r*1.08,cy-r*0.1));pts.push(P2(cx-w+jit(mess*r*0.12),(cy+yl)/2));
    for(var i=0;i<=n;i++){var x=cx-w+2*w*i/n,yb=yl+(yr-yl)*i/n;var tip=(i%2===0)?spike*0.9:-spike*0.2;pts.push(P2(x+jit(mess*r*0.1),yb+tip+jit(mess*r*0.18)));}
    pts.push(P2(cx+w+jit(mess*r*0.12),(cy+yr)/2));pts.push(P2(cx+r*1.08,cy-r*0.1));
    el('path',{d:'M'+pts.join(' L')+' Z',fill:col,stroke:line,'stroke-width':1.5,'stroke-linejoin':'round'},g);}
  /* 2. 묶은 머리(번·포니테일·트윈) */
  if(T>0.2&&!o.hideTie){var tl=r*(0.45+2.1*L)*T,tw=r*(0.28+0.12*T);
    if(L<0.45){if(who==='haru'&&o.mark!==false){}else{var br=r*(0.2+0.25*T);el('circle',{cx:cx+asy*r*0.5,cy:cy-r*1.02,r:br,fill:col,stroke:line,'stroke-width':1.5},g);
      if(mess>0.4){for(var k=0;k<4;k++)pth(g,'M'+P2(cx+asy*r*0.5+jit(br),cy-r*1.02-br*0.6)+' q '+jit(br)+' '+(-br*0.8)+' '+jit(br*1.2)+' '+(-br*0.6-spike),{stroke:line,w:1.4});}}}
    else{var tails=(S>=0.95&&Pk>=0.25&&T>=0.6)?[-1,1]:[S<0.5?1:0];
      tails.forEach(function(sd){var x0=cx+sd*r*0.95,y0=cy-r*(sd?0.55:0.95);var x1=x0+sd*r*0.35+(sd?0:r*0.55),y1=y0+tl;
        var d='M'+P2(x0-tw*0.5,y0)+' C'+P2(x0-tw*0.9+sd*r*0.2,y0+tl*0.4)+' '+P2(x1-tw*0.6,y1-tl*0.3)+' '+P2(x1+jit(spike),y1+spike)+' C'+P2(x1+tw*0.6,y1-tl*0.3)+' '+P2(x0+tw*0.9+sd*r*0.2,y0+tl*0.4)+' '+P2(x0+tw*0.5,y0)+' Z';
        el('path',{d:d,fill:col,stroke:line,'stroke-width':1.5,'stroke-linejoin':'round'},g);
        if(!o.sil)el('circle',{cx:x0,cy:y0,r:r*0.09,fill:'#e0337f'},g);});}}
  /* 3. 얼굴 */
  if(o.face!==false){el('ellipse',{cx:cx,cy:cy+r*0.05,rx:r*0.86,ry:r*0.95,fill:o.sil?'#2a2f3a':'#fbe6d8',stroke:o.sil?'#2a2f3a':'#c99a85','stroke-width':1.4},g);
    if(!o.sil){var ey=cy+r*0.22,ex=o.ex||'neutral';[-1,1].forEach(function(sd){var x=cx+sd*r*0.33;
      if(ex==='smile')pth(g,'M'+P2(x-r*0.13,ey+r*0.02)+' Q'+P2(x,ey-r*0.14)+' '+P2(x+r*0.13,ey+r*0.02),{stroke:'#2b3a7a',w:2.4});
      else{el('ellipse',{cx:x,cy:ey,rx:r*0.1,ry:r*0.14,fill:'#2b3a7a'},g);el('circle',{cx:x-r*0.03,cy:ey-r*0.05,r:r*0.035,fill:'#fff'},g);}
      if(ex==='glare')ln(g,x-sd*r*0.15,ey-r*0.3,x+sd*r*0.15,ey-r*0.18,{stroke:'#3a3f47',w:2.2});});
      var my=cy+r*0.58;if(ex==='smile')pth(g,'M'+P2(cx-r*0.14,my-r*0.03)+' Q'+P2(cx,my+r*0.1)+' '+P2(cx+r*0.14,my-r*0.03),{stroke:'#a0485a',w:2});
      else if(ex==='glare')pth(g,'M'+P2(cx-r*0.12,my+r*0.03)+' Q'+P2(cx,my-r*0.05)+' '+P2(cx+r*0.12,my+r*0.03),{stroke:'#a0485a',w:2});
      else ln(g,cx-r*0.09,my,cx+r*0.09,my,{stroke:'#a0485a',w:2});}}
  /* 4. 정수리와 앞머리 */
  var top=[],m=9;for(var j=0;j<=m;j++){var a=Math.PI*(1.02+0.96*j/m);var rr=r*1.1+((j%2)?spike:0)+jit(mess*r*0.12);top.push(P2(cx+Math.cos(a)*rr,cy-r*0.05+Math.sin(a)*rr));}
  var tilt=asy*r*0.45,bang=[],bn=6;for(var q=bn;q>=0;q--){var bx=cx-r*0.98+1.96*r*q/bn;var by=cy-r*0.12+tilt*(bx-cx)/r*(-1)+jit(mess*r*0.12);
    var tipY=by+((q%2)?-r*0.05:r*(0.06+0.18*Pk));bang.push(P2(bx,q%2?by-r*0.1:tipY));}
  el('path',{d:'M'+top.join(' L')+' L'+bang.join(' L')+' Z',fill:col,stroke:line,'stroke-width':1.6,'stroke-linejoin':'round'},g);
  /* 5. 옆머리(앞) */
  if(lf>0.3){[-1,1].forEach(function(sd){var x0=cx+sd*r*0.82,y0=cy-r*0.1,y1=Math.min(sd<0?yl:yr,cy+r*1.0)+jit(mess*r*0.1);
    el('path',{d:'M'+P2(x0-sd*r*0.05,y0)+' Q'+P2(x0+sd*r*0.2,(y0+y1)/2)+' '+P2(x0+sd*r*0.12,y1)+' L'+P2(x0-sd*r*0.08,y1-r*0.1-spike*0.5)+' Q'+P2(x0-sd*r*0.06,(y0+y1)/2)+' '+P2(x0-sd*r*0.18,y0)+' Z',fill:col,stroke:line,'stroke-width':1.3},g);});}
  /* 6. 캐릭터 표지 (고정값) */
  if(o.mark!==false&&o.sil&&who==='haru'){[-1,1].forEach(function(sd){el('circle',{cx:cx+sd*r*0.55,cy:cy-r*1.08,r:r*0.27,fill:col},g);});}
  if(o.mark!==false&&!o.sil){
    if(who==='haru'){[-1,1].forEach(function(sd){el('circle',{cx:cx+sd*r*0.55,cy:cy-r*1.08,r:r*0.27,fill:col,stroke:line,'stroke-width':1.5},g);});
      pth(g,'M'+P2(cx,cy-r*1.08)+' L'+P2(cx+jit(r*0.03),cy-r*0.12),{stroke:'#2b3a7a',w:Math.max(3,r*0.1)});}
    if(who==='moa'){pth(g,'M'+P2(cx-r*0.95,cy-r*0.45)+' Q'+P2(cx,cy-r*1.35)+' '+P2(cx+r*0.95,cy-r*0.45),{stroke:'#ffffff',w:Math.max(4,r*0.14)});
      pth(g,'M'+P2(cx-r*0.95,cy-r*0.45)+' Q'+P2(cx,cy-r*1.35)+' '+P2(cx+r*0.95,cy-r*0.45),{stroke:'#c9c3d6',w:1,dash:'3 3'});
      var rx=cx+r*0.98,ry=cy-r*0.25;el('path',{d:'M'+P2(rx,ry)+' l'+P2(-r*0.22,-r*0.14)+' l0,'+(r*0.28)+' Z M'+P2(rx,ry)+' l'+P2(r*0.22,-r*0.14)+' l0,'+(r*0.28)+' Z',fill:'#fff',stroke:'#9aa5b1','stroke-width':1.2},g);}}
}
/* 작은 이름표 */
function hlabel(s,x,y,t,c){ktxt(s,x,y,t,{size:12.5,anchor:'middle',fill:c||C.ink,weight:'bold'});}
/* 축 막대 다섯 개 */
function axbars(s,x,y,w,a,b){for(var i=0;i<5;i++){var yy=y+i*24;ktxt(s,x,yy+12,AXN[i],{size:12,fill:AXC[i],weight:'bold'});
  el('rect',{x:x+50,y:yy+3,width:w,height:12,fill:'#eef1f5',rx:3},s);el('rect',{x:x+50,y:yy+3,width:w*a[i],height:12,fill:AXC[i],opacity:0.75,rx:3},s);
  if(b){el('rect',{x:x+50+w*b[i]-2,y:yy,width:4,height:18,fill:C.ink},s);}
  ktxt(s,x+56+w,yy+13,f2(a[i],2)+(b?' / '+f2(b[i],2):''),{size:11.5,fill:C.muted});}}
/* ===================== 실험 패널 (09 헤어 캐스팅 편) ===================== */
function W0(h){return (h.clientWidth||800)<600;}
function sel(name,lab,opts,v){return '<label>'+lab+' <select name="'+name+'">'+opts.map(function(o){return '<option value="'+o[0]+'"'+(o[0]===v?' selected':'')+'>'+o[1]+'</option>';}).join('')+'</select></label>';}
function rgN(name,lab,mn,mx,st,v){return '<label>'+lab+' <input type="range" name="'+name+'" min="'+mn+'" max="'+mx+'" step="'+st+'" value="'+v+'"></label>';}
function cbN(name,lab,on){return '<label><input type="checkbox" name="'+name+'"'+(on?' checked':'')+'> '+lab+'</label>';}
var ALLOPT=HS.map(function(x){return ['hs:'+x[0],x[1]];}).concat(Object.keys(CAST).map(function(k){return ['c:'+k,CAST[k][0]];}));
function vecOf(key){if(key.indexOf('hs:')===0)return [hsOf(key.slice(3))[2],'gen',hsOf(key.slice(3))[1]];var c=CAST[key.slice(2)];return [c[2],c[1],c[0]];}
function axSliders(pre,v){return AXN.map(function(n,i){return rgN(pre+i,n+' ('+AXE[i][0]+' 0 ~ '+AXE[i][1]+' 1)',0,1,0.05,v[i]);}).join('');}
function readAx(h,pre){var a=[];for(var i=0;i<5;i++)a.push(rv(h,pre+i));return a;}
/* 2D 지도: 고른 두 축 위에 점 찍기 */
function map2(s,x,y,w,hh,ax,ay,pts,o){o=o||{};el('rect',{x:x,y:y,width:w,height:hh,fill:'#fff',stroke:C.grid},s);
  for(var k=1;k<4;k++){ln(s,x+w*k/4,y,x+w*k/4,y+hh,{stroke:C.grid,w:1});ln(s,x,y+hh*k/4,x+w,y+hh*k/4,{stroke:C.grid,w:1});}
  ktxt(s,x+w/2,y+hh+18,AXN[ax]+' →  ('+AXE[ax][0]+' 0 ~ '+AXE[ax][1]+' 1)',{size:12,anchor:'middle',fill:AXC[ax],weight:'bold'});
  ktxt(s,x-8,y+hh/2,AXN[ay]+' ↑',{size:12,anchor:'end',fill:AXC[ay],weight:'bold'});
  var P_=function(v){return [x+w*v[ax],y+hh*(1-v[ay])];};
  (o.links||[]).forEach(function(l){var a=P_(l[0]),b=P_(l[1]);ln(s,a[0],a[1],b[0],b[1],{stroke:l[2]||C.orange,w:2.2,dash:l[3]});});
  var used=[];pts.forEach(function(p){var q=P_(p[0]);el('circle',{cx:q[0],cy:q[1],r:p[3]||7,fill:p[2]||C.navy,stroke:'#fff','stroke-width':2},s);if(!p[1])return;var ly=q[1]-8,tries=0;while(tries<4&&used.some(function(u){return Math.abs(u[0]-q[0])<70&&Math.abs(u[1]-ly)<13;})){ly+=14;tries++;}used.push([q[0],ly]);ktxt(s,q[0]+10,ly,p[1],{size:11.5,fill:C.ink});});return P_;}

/* ---------- 목차: 헤어 지도 ---------- */
P.p0_map=function(h){var c=ctl(h);c.innerHTML=sel('ax','가로 축',AXN.map(function(n,i){return [String(i),n];}),'0')+sel('ay','세로 축',AXN.map(function(n,i){return [String(i),n];}),'2')+cbN('cast','배역도 함께 보기',true)+sel('pick','헤어 보기',[['','— 고르기 —']].concat(ALLOPT),'');var cur=null;
  function draw(){var nar=W0(h),W=nar?420:780,H=nar?620:430;var s=svgOf(h,W,H,'헤어 지도');bg(s,W,H);var ax=+rv(h,'ax'),ay=+rv(h,'ay');
    var pts=HS.map(function(x){return [x[2],x[1],'#8e9bb0',6];});if(rv(h,'cast'))['hero','vopp','vmir','rival','x1','x2','x3'].forEach(function(k){var cc=CAST[k];pts.push([cc[2],cc[0].split(' · ')[0],k.charAt(0)==='x'?'#9aa5b1':(k==='hero'?C.orange:k==='rival'?C.green:C.purple),8]);});
    map2(s,60,30,nar?330:410,nar?290:330,ax,ay,pts);
    var bx=nar?210:640,by=nar?470:190;if(cur){var vv=vecOf(cur);hairArt(s,bx,by,nar?55:70,vv[0],{who:vv[1]});hlabel(s,bx,by+(nar?120:140),vv[2]);}
    else{ktxt(s,bx,by,'아래에서 헤어를 골라 보세요',{size:13,anchor:'middle'});}
    out(h).innerHTML=cur?('<b>'+vecOf(cur)[2]+'</b> = '+vtxt(vecOf(cur)[0])+' — 순서는 (길이, 묶음, 정돈, 대칭, 실루엣)입니다.'):'헤어 11종(회색)과 이 편의 배역(색)을 두 축 위에 찍었습니다. 축을 바꾸면 가까워 보이던 헤어가 멀어지기도 합니다. 다섯 축을 모두 쓴 거리는 1부 2단계에서 계산합니다.';}
  allIn(h,function(){cur=rv(h,'pick')||null;draw();});draw();};

/* ---------- 1부 오디션 ---------- */
P.p1_axes=function(h){ctl(h).innerHTML=axSliders('a',[0.8,0.5,0.7,1.0,0.3])+sel('who','모델',[['haru','하루'],['sia','시아'],['moa','모아']],'haru');
  function draw(){var nar=W0(h),W=nar?420:760,H=nar?470:300;var s=svgOf(h,W,H,'헤어 좌표 다섯 개');bg(s,W,H);var a=readAx(h,'a');
    hairArt(s,nar?210:170,nar?130:140,nar?62:72,a,{who:rv(h,'who')});axbars(s,nar?40:330,nar?290:60,nar?230:270,a);
    var nm=nearest(a);out(h).innerHTML='이 헤어의 좌표 = <b>'+vtxt(a)+'</b>. 숫자 다섯 개로 머리 모양 하나를 적었습니다. 가장 비슷한 견본: <b>'+nm[0][1]+'</b> (거리 '+f2(nm[1],2)+').';}
  allIn(h,draw);draw();};
P.p1_dist=function(h){ctl(h).innerHTML=sel('a','헤어 A',ALLOPT,'c:haru0')+sel('b','헤어 B',ALLOPT,'c:sia0')+cbN('two','두 축(길이·묶음)만 쓰기',false);
  function draw(){var nar=W0(h),W=nar?420:760,H=nar?560:330;var s=svgOf(h,W,H,'두 헤어 사이 거리');bg(s,W,H);var A=vecOf(rv(h,'a')),B=vecOf(rv(h,'b'));var two=rv(h,'two');
    hairArt(s,nar?110:110,100,nar?46:52,A[0],{who:A[1]});hairArt(s,nar?310:300,100,nar?46:52,B[0],{who:B[1]});hlabel(s,nar?110:110,nar?205:225,A[2]);hlabel(s,nar?310:300,nar?205:225,B[2]);
    var x0=nar?30:430,y0=nar?250:40,sum=0,rows=[];for(var i=0;i<5;i++){var d=A[0][i]-B[0][i],use=!two||i<2;if(use)sum+=d*d;var yy=y0+i*44;
      ktxt(s,x0,yy+14,AXN[i]+(use?'':' (뺌)'),{size:12.5,fill:use?AXC[i]:C.muted,weight:'bold'});el('rect',{x:x0+80,y:yy+2,width:Math.abs(d)*200,height:16,fill:AXC[i],opacity:use?0.7:0.2},s);
      ktxt(s,x0+86+Math.abs(d)*200,yy+15,'차이 '+num(d,2)+' → 제곱 '+f2(d*d,4),{size:11.5,fill:C.muted});if(use)rows.push(f2(d*d,4));}
    var D=Math.sqrt(sum);ktxt(s,x0,y0+235,'거리 = √('+rows.join(' + ')+') = '+f2(D,3),{size:13,fill:C.navy,weight:'bold'});
    out(h).innerHTML='축마다 차이를 제곱해 더하고 제곱근을 씌우면 <b>거리 '+f2(D,3)+'</b>. '+(two?'두 축만 쓰면 평면의 피타고라스와 같습니다.':'다섯 축을 다 쓰면 최대 거리는 √5 ≈ 2.236입니다.')+' <span class="muted">'+band(D)[0]+'</span>';}
  allIn(h,draw);draw();};
P.p1_back=function(h){ctl(h).innerHTML=sel('k','헤어',HS.map(function(x){return [x[0],x[1]];}),'pony')+cbN('back','뒷모습 원형 확대 보기',false);
  function draw(){var nar=W0(h),W=nar?420:760,H=nar?440:300;var s=svgOf(h,W,H,'앞모습과 뒷모습');bg(s,W,H);var hs=hsOf(rv(h,'k')),v=hs[2],back=rv(h,'back');
    var seen=back?v.slice():[v[0],0,v[2],v[3],v[4]];hairArt(s,nar?150:170,150,nar?62:72,v,{hideTie:true});hlabel(s,nar?150:170,nar?265:270,'정면 — 묶은 부분이 머리 뒤로 숨는다');
    if(back){var bx=nar?320:380,by=nar?110:120;el('circle',{cx:bx,cy:by,r:62,fill:'#fff',stroke:C.ink,'stroke-width':2},s);var g=clipTo(s,bx-62,by-62,124,124);hairArt(g,bx,by+12,40,v,{face:false,mark:false});ln(s,bx-50,by+45,nar?200:230,190,{stroke:C.ink,w:1.4});}
    var hime=hsOf('hime')[2];var d1=dist(seen,hime),d0=dist(v,hime);
    axbars(s,nar?40:470,nar?300:70,nar?220:180,seen,v);
    out(h).innerHTML='매긴 좌표 '+vtxt(seen)+' / 실제 '+vtxt(v)+'. 히메 컷과의 거리: 매긴 값으로 <b>'+f2(d1,3)+'</b>, 실제 값으로 <b>'+f2(d0,3)+'</b>. '+(back?verdict(true,'뒷모습을 보니 묶음 축을 제대로 매겼습니다.'):verdict(dist(seen,v)<0.05,dist(seen,v)<0.05?'풀린 머리는 정면만으로도 충분합니다.':'정면만 보고 매기면 묶음이 0으로 적혀 다른 머리와 헷갈립니다.'));}
  allIn(h,draw);draw();};
P.p1_mark=function(h){ctl(h).innerHTML=sel('k','하루에게 씌울 헤어',HS.map(function(x){return [x[0],x[1]];}),'bob')+cbN('mk','캐릭터 표지 지키기(번 두 개·앞머리 남색 줄)',true)+cbN('col','머리색 지키기',true);
  function draw(){var nar=W0(h),W=nar?420:760,H=nar?300:270;var s=svgOf(h,W,H,'캐릭터 표지');bg(s,W,H);var v=hsOf(rv(h,'k'))[2],mk=rv(h,'mk'),cl=rv(h,'col');
    hairArt(s,nar?110:150,135,nar?52:68,CAST.haru0[2],{who:'haru'});hlabel(s,nar?110:150,nar?250:255,'하루 · 평소');
    hairArt(s,nar?300:420,135,nar?52:68,v,{who:'haru',mark:mk,color:cl?HC.haru:'#9d7bb5'});hlabel(s,nar?300:420,nar?250:255,'하루 · '+hsOf(rv(h,'k'))[1]);
    var score=(mk?2:0)+(cl?1:0);if(!nar)ktxt(s,560,120,'알아보는 단서 '+score+' / 3',{size:16,fill:C.navy,weight:'bold'});
    out(h).innerHTML='헤어 좌표는 바뀌었지만 '+(score===3?verdict(true,'번 두 개·남색 줄·머리색이 남아 있어 하루로 읽힙니다. 표지는 축에서 빼고 고정합니다.'):verdict(false,'알아보는 단서가 '+score+'개뿐이라 다른 사람처럼 보입니다. 표지와 머리색은 바꾸는 축이 아니라 고정값입니다.'));}
  allIn(h,draw);draw();};

/* ---------- 2부 주인공 캐스팅 ---------- */
P.p2_center=function(h){ctl(h).innerHTML=cbN('hero','주인공도 평균에 넣어 보기',false);
  function draw(){var nar=W0(h),W=nar?420:760,H=nar?540:345;var s=svgOf(h,W,H,'군중 중심');bg(s,W,H);var list=CROWD.map(function(k){return CAST[k][2];});if(rv(h,'hero'))list=list.concat([CAST.hero[2]]);var m=mean(list);
    CROWD.forEach(function(k,i){var x=nar?70+i*140:80+i*130;hairArt(s,x,90,nar?42:46,CAST[k][2],{who:k});hlabel(s,x,nar?175:182,CAST[k][0]);});
    var cx=nar?210:560,cy=nar?280:110;el('rect',{x:cx-80,y:cy-80,width:160,height:180,rx:12,fill:'#fff7ec',stroke:C.orange},s);hairArt(s,cx,cy,50,m,{who:'gen'});hlabel(s,cx,cy+85,'평균 헤어 = 군중 중심',C.orange);
    axbars(s,nar?40:60,nar?410:215,nar?230:300,m);
    out(h).innerHTML='세 엑스트라를 축마다 더해 3으로 나누면 군중 중심 <b>'+vtxt(m)+'</b>. '+(rv(h,'hero')?'주인공을 넣으니 중심이 주인공 쪽으로 끌려갑니다. 그래서 중심은 엑스트라만으로 잡습니다.':'평균 헤어는 누구의 머리도 아니지만, "화면에서 흔한 머리"를 나타냅니다.');}
  allIn(h,draw);draw();};
P.p2_spot=function(h){ctl(h).innerHTML=axSliders('a',[0.5,0.3,0.6,0.6,0.3]);var touched=false;
  function draw(e){if(e)touched=true;var nar=W0(h),W=nar?420:760,H=nar?380:300;var s=svgOf(h,W,H,'군중 속 주인공');bg(s,W,H);var a=readAx(h,'a'),C0=mean(CROWD.map(function(k){return CAST[k][2];}));
    var xs=nar?[60,160,260,360]:[90,230,370,560];CROWD.forEach(function(k,i){hairArt(s,xs[i],110,nar?38:50,CAST[k][2],{who:k});});hairArt(s,xs[3],110,nar?44:60,a,{who:'haru',ex:'smile'});
    var d=dist(a,C0),dx=CROWD.map(function(k){return dist(CAST[k][2],C0);}),mx=Math.max.apply(null,dx);
    var lx=nar?30:90,ly=nar?250:230,lw=nar?360:580;ln(s,lx,ly,lx+lw,ly,{stroke:C.grid,w:3});ktxt(s,lx,ly+20,'0',{size:11});ktxt(s,lx+lw,ly+20,'1.2',{size:11,anchor:'end'});
    el('rect',{x:lx+lw*0.7/1.2,y:ly-10,width:lw*(0.5/1.2),height:20,fill:'#fff7ec'},s);ktxt(s,lx+lw*0.7/1.2+4,ly-14,'눈에 띔(0.7 이상, 예시)',{size:11,fill:C.orange});
    dx.forEach(function(x){el('circle',{cx:lx+lw*Math.min(x,1.2)/1.2,cy:ly,r:6,fill:'#9aa5b1'},s);});el('circle',{cx:lx+lw*Math.min(d,1.2)/1.2,cy:ly,r:9,fill:C.orange,stroke:'#fff','stroke-width':2},s);
    var ok=d>=0.7;out(h).innerHTML='주인공 좌표 '+vtxt(a)+', 군중 중심까지 <b>'+f2(d,3)+'</b> (엑스트라는 가장 멀어도 '+f2(mx,3)+'). '+(touched?verdict(ok,ok?'군중 속에서 눈에 띕니다.':'아직 엑스트라에 묻힙니다. 축 한두 개를 크게 벌려 보세요.'):'오른쪽 끝이 주인공 후보입니다. 처음에는 군중 중심과 똑같은 머리로 시작합니다.');}
  allIn(h,draw);draw();};
P.p2_std=function(h){ctl(h).innerHTML=sel('ax','바꿀 축',AXN.map(function(n,i){return [String(i),n];}),'0')+rgN('amt','바꾸는 양',0,0.4,0.05,0.2);
  function draw(){var nar=W0(h),W=nar?420:760,H=nar?360:260;var s=svgOf(h,W,H,'흩어진 정도로 나눈 거리');bg(s,W,H);var list=CROWD.map(function(k){return CAST[k][2];}),m=mean(list),sd=sdev(list),ax=+rv(h,'ax'),amt=rv(h,'amt');
    var x0=nar?30:60;for(var i=0;i<5;i++){var yy=30+i*(nar?44:40);ktxt(s,x0,yy+12,AXN[i],{size:12.5,fill:AXC[i],weight:'bold'});var bw=nar?260:420;el('rect',{x:x0+60,y:yy,width:bw,height:16,fill:'#eef1f5',rx:3},s);
      list.forEach(function(v){el('circle',{cx:x0+60+bw*v[i],cy:yy+8,r:6,fill:'#9aa5b1'},s);});el('rect',{x:x0+60+bw*(m[i]-sd[i]),y:yy+3,width:Math.max(2,bw*2*sd[i]),height:10,fill:AXC[i],opacity:0.35},s);
      ktxt(s,x0+66+bw,yy+13,'흩어짐 '+f2(sd[i],3),{size:11.5,fill:C.muted});if(i===ax)el('rect',{x:x0-6,y:yy-6,width:bw+170,height:28,fill:'none',stroke:C.orange,'stroke-width':2,rx:6},s);}
    var z=amt/sd[ax];out(h).innerHTML='군중 중심에서 <b>'+AXN[ax]+'</b>만 '+f2(amt,2)+' 바꾸면 그냥 거리는 '+f2(amt,2)+', 흩어진 정도('+f2(sd[ax],3)+')로 나눈 거리는 <b>'+f2(z,2)+'</b>. '+(z>=2?verdict(true,'엑스트라들이 이 축에서 모두 비슷해서 조금만 달라도 튑니다.'):verdict(false,'엑스트라들이 이 축에서 제각각이라 이만큼 바꿔서는 묻힙니다.'));}
  allIn(h,draw);draw();};
P.p2_sil=function(h){ctl(h).innerHTML=cbN('sil','그림자만 보기',true)+rgN('p','주인공 실루엣(둥근 0 ~ 뾰족 1)',0,1,0.05,0.2);
  function draw(){var nar=W0(h),W=nar?420:760,H=nar?260:240;var s=svgOf(h,W,H,'실루엣');bg(s,W,H);var sil=rv(h,'sil'),p=rv(h,'p');var hero=CAST.hero[2].slice();hero[4]=p;
    var xs=nar?[55,150,245,355]:[100,250,400,600];CROWD.forEach(function(k,i){hairArt(s,xs[i],110,nar?36:52,CAST[k][2],{who:k,sil:sil});});hairArt(s,xs[3],110,nar?40:58,hero,{who:'haru',sil:sil,ex:'smile'});
    hlabel(s,xs[3],nar?200:215,'주인공',C.orange);var sp=Math.abs(p-0.3);
    out(h).innerHTML='주인공 실루엣 '+f2(p,2)+' (엑스트라 평균 0.3). '+(p<=0.35?'둥근 모양은 친근하게 읽힙니다. 다만 엑스트라와 실루엣이 비슷하면 그림자만으로는 구별이 어렵습니다 — 길이·묶음처럼 다른 축으로 띄웁니다.':p>=0.7?'뾰족한 실루엣은 멀리서도 눈에 띄지만, 위협적으로 읽혀 빌런 쪽 신호가 됩니다(3부).':'둥근 쪽도 뾰족한 쪽도 아닌 중간입니다. 차이 '+f2(sp,2)+'만큼 군중과 다릅니다.');}
  allIn(h,draw);draw();};

/* ---------- 3부 빌런 캐스팅 ---------- */
function flipPanel(def){return function(h){var c=ctl(h);c.innerHTML=AXN.map(function(n,i){return cbN('f'+i,n+' 뒤집기',def[i]);}).join('');
  function draw(){var nar=W0(h),W=nar?420:760,H=nar?520:320;var s=svgOf(h,W,H,'축 뒤집기');bg(s,W,H);var H0=CAST.hero[2],mask=[0,1,2,3,4].map(function(i){return rv(h,'f'+i);}),Vv=flip(H0,mask),d=dist(H0,Vv),C0=mean(CROWD.map(function(k){return CAST[k][2];}));
    hairArt(s,nar?110:110,110,nar?48:62,H0,{who:'haru',ex:'smile'});hairArt(s,nar?310:310,110,nar?48:62,Vv,{who:'moa',ex:'glare'});hlabel(s,nar?110:110,nar?215:245,'주인공 · 하루',C.orange);hlabel(s,nar?310:310,nar?215:245,'빌런 · 모아',C.purple);
    var b=band(d);var x0=nar?30:440,y0=nar?250:50;axbars(s,x0,y0,nar?220:180,Vv,H0);
    var cs=cosAt(H0,Vv,C0);ktxt(s,x0,y0+140,'거리 '+f2(d,3)+' / 최대 2.236',{size:14,fill:C.navy,weight:'bold'});ktxt(s,x0,y0+162,'군중 중심에서 본 방향: cos = '+num(cs,2),{size:13,fill:C.ink});
    var n=mask.filter(Boolean).length;out(h).innerHTML='뒤집은 축 '+n+'개 — 빌런 '+vtxt(Vv)+'. 주인공과 거리 <b>'+f2(d,3)+'</b>: <span style="color:'+b[1]+';font-weight:700">'+b[0]+'</span>. cos가 −1에 가까우면 군중 중심을 사이에 두고 정반대 방향, 0 근처면 옆 방향입니다.';}
  allIn(h,draw);draw();};}
P.p3_flip=flipPanel([1,1,1,1,1]);P.p3_mirror=flipPanel([0,0,1,1,1]);
P.p3_weight=function(h){ctl(h).innerHTML=AXN.map(function(n,i){return rgN('w'+i,n+' 무게',0,3,0.5,1);}).join('');
  function draw(){var nar=W0(h),W=nar?420:760,H=nar?300:250;var s=svgOf(h,W,H,'가중치 거리');bg(s,W,H);var w=[0,1,2,3,4].map(function(i){return rv(h,'w'+i);});var H0=CAST.hero[2];
    var items=[['vopp','정반대형 빌런'],['vmir','거울형 빌런'],['rival','라이벌'],['x2','엑스트라 X2']].map(function(k){return [k[1],dist(H0,CAST[k[0]][2],w),dist(H0,CAST[k[0]][2])];});
    var mx=Math.max.apply(null,items.map(function(x){return Math.max(x[1],x[2]);}).concat([1]));var x0=nar?20:40,bw=nar?250:520;
    items.forEach(function(it,i){var yy=30+i*52;ktxt(s,x0,yy+12,it[0],{size:12.5,fill:C.ink,weight:'bold'});el('rect',{x:x0+100,y:yy,width:bw*it[2]/mx,height:10,fill:'#c4ccd6'},s);el('rect',{x:x0+100,y:yy+13,width:bw*it[1]/mx,height:14,fill:C.purple,opacity:0.8},s);
      ktxt(s,x0+104+bw*Math.max(it[1],it[2])/mx,yy+24,f2(it[2],3)+' → '+f2(it[1],3),{size:11.5,fill:C.muted});});
    ktxt(s,x0,H-12,'회색: 무게 없이 · 보라: 무게를 준 거리',{size:11.5,fill:C.muted});
    var rank=items.slice().sort(function(a,b){return b[1]-a[1];}).map(function(x){return x[0];});out(h).innerHTML='무게 '+vtxt(w).replace(/[()]/g,'')+'. 무게를 준 거리로 가장 먼 배역: <b>'+rank[0]+'</b>. 무게를 바꾸면 "가장 반대인 짝"의 순서도 바뀝니다. 무게는 감독(박사)이 정하는 연출 의도입니다.';}
  allIn(h,draw);draw();};
P.p3_rival=function(h){ctl(h).innerHTML=sel('k','시아에게 씌울 헤어',HS.map(function(x){return [x[0],x[1]];}).concat([['rival','라이벌 배역 머리']]),'rival');var seen={};
  function draw(){var nar=W0(h),W=nar?420:760,H=nar?330:240;var s=svgOf(h,W,H,'거리 띠');bg(s,W,H);var k=rv(h,'k'),v=k==='rival'?CAST.rival[2]:hsOf(k)[2],d=dist(CAST.hero[2],v),b=band(d);
    hairArt(s,nar?90:90,90,nar?40:52,CAST.hero[2],{who:'haru',ex:'smile'});hairArt(s,nar?220:230,90,nar?40:52,v,{who:'sia'});
    var lx=nar?20:320,ly=nar?220:110,lw=nar?380:400;[[0,0.4,'#fde8e8','헷갈림'],[0.4,0.9,'#e6f4ea','라이벌'],[0.9,1.5,'#e6eefb','대립'],[1.5,2.236,'#efe9f8','정반대']].forEach(function(z){el('rect',{x:lx+lw*z[0]/2.236,y:ly-14,width:lw*(z[1]-z[0])/2.236,height:28,fill:z[2]},s);ktxt(s,lx+lw*(z[0]+z[1])/2/2.236,ly+34,z[3],{size:11.5,anchor:'middle'});});
    el('circle',{cx:lx+lw*d/2.236,cy:ly,r:9,fill:b[1],stroke:'#fff','stroke-width':2},s);
    out(h).innerHTML='주인공과 거리 <b>'+f2(d,3)+'</b> → <span style="color:'+b[1]+';font-weight:700">'+b[0]+'</span>. 라이벌은 "같은 편처럼 가깝지만 겹치지 않는" 0.4~0.9 띠에 둡니다(예시 경계).';}
  allIn(h,draw);draw();};

/* ---------- 4부 흑화 장면 ---------- */
P.p4_lerp=function(h){ctl(h).innerHTML=rgN('t','흑화 비율 t (0 주인공 ~ 1 빌런)',0,1,0.05,0.5);
  function draw(){var nar=W0(h),W=nar?420:760,H=nar?470:300;var s=svgOf(h,W,H,'선형 보간');bg(s,W,H);var t=rv(h,'t'),A=CAST.hero[2],B=CAST.vopp[2],M=lerpV(A,B,t);
    hairArt(s,nar?210:170,140,nar?62:76,M,{who:'haru',ex:t>0.6?'glare':(t<0.3?'smile':'neutral')});axbars(s,nar?40:330,nar?300:60,nar?230:270,M);
    out(h).innerHTML='t = '+f2(t,2)+': 중간 머리 = (1 − t) × 주인공 + t × 빌런 = <b>'+vtxt(M)+'</b>. 주인공에서 '+f2(t*dist(A,B),3)+', 빌런까지 '+f2((1-t)*dist(A,B),3)+' 떨어져 있습니다.';}
  allIn(h,draw);draw();};
P.p4_near=function(h){ctl(h).innerHTML=rgN('t','흑화 비율 t',0,1,0.05,0.5);
  function draw(){var nar=W0(h),W=nar?420:760,H=nar?470:330;var s=svgOf(h,W,H,'가장 가까운 견본');bg(s,W,H);var t=rv(h,'t'),M=lerpV(CAST.hero[2],CAST.vopp[2],t),nm=nearest(M);
    var list=HS.map(function(x){return [x[1],dist(M,x[2])];}).sort(function(a,b){return a[1]-b[1];});
    hairArt(s,nar?100:110,110,nar?50:60,M,{who:'haru'});hlabel(s,nar?100:110,nar?200:215,'계산한 중간 머리');hairArt(s,nar?300:300,110,nar?50:60,nm[0][2],{who:'gen'});hlabel(s,nar?300:300,nar?200:215,'가장 가까운 견본: '+nm[0][1]);
    var x0=nar?30:440,y0=nar?240:40;list.slice(0,5).forEach(function(x,i){ktxt(s,x0,y0+i*24+14,(i+1)+'. '+x[0],{size:12.5,fill:i?C.ink:C.green,weight:i?'normal':'bold'});ktxt(s,x0+(nar?250:200),y0+i*24+14,f2(x[1],3),{size:12.5,anchor:'end',fill:C.muted});});
    out(h).innerHTML='중간 머리 '+vtxt(M)+'에 가장 가까운 견본은 <b>'+nm[0][1]+'</b>(거리 '+f2(nm[1],3)+'). 숫자로 만든 머리를 분장팀이 실제로 만들 수 있는 이름으로 바꾸는 과정이 "최근접 이웃 찾기"입니다.';}
  allIn(h,draw);draw();};
P.p4_steps=function(h){ctl(h).innerHTML=rgN('n','장면 수(구간)',2,8,1,4);
  function draw(){var nar=W0(h),n=rv(h,'n'),W=nar?420:760,H=nar?120+Math.ceil((n+1)/4)*120:260;var s=svgOf(h,W,H,'장면 나누기');bg(s,W,H);var A=CAST.hero[2],B=CAST.vopp[2],D=dist(A,B);
    var names=[];for(var i=0;i<=n;i++){var t=i/n,M=lerpV(A,B,t),nm=nearest(M)[0][1];names.push(nm);var x,y,r;if(nar){x=55+(i%4)*100;y=70+Math.floor(i/4)*120;r=30;}else{x=50+i*(660/n);y=110;r=Math.min(40,300/(n+1));}
      hairArt(s,x,y,r,M,{who:'haru',ex:t>0.6?'glare':(t<0.3?'smile':'neutral')});ktxt(s,x,y+r*2.1,'t='+f2(t,2),{size:11,anchor:'middle'});ktxt(s,x,y+r*2.1+15,nm,{size:10.5,anchor:'middle',fill:(i&&names[i-1]!==nm)?C.orange:C.muted,weight:(i&&names[i-1]!==nm)?'bold':'normal'});}
    var ch=names.filter(function(x,i){return i&&names[i-1]!==x;}).length;out(h).innerHTML='한 장면마다 좌표는 똑같이 '+f2(D/n,3)+'씩 움직입니다. 그런데 견본 이름이 바뀌는 곳(주황)은 '+ch+'번 — 숫자는 고르게 변해도 눈에는 "묶었다 → 풀었다" 같은 계단으로 보입니다.';}
  allIn(h,draw);draw();};
P.p4_fixed=function(h){ctl(h).innerHTML=cbN('mix','캐릭터 표지와 머리색까지 섞기(잘못된 방법)',false);
  function draw(){var nar=W0(h),W=nar?420:760,H=nar?300:220;var s=svgOf(h,W,H,'고정값');bg(s,W,H);var mix_=rv(h,'mix');
    for(var i=0;i<=4;i++){var t=i/4,M=lerpV(CAST.hero[2],CAST.vopp[2],t);var x=nar?45+i*82:90+i*145,y=nar?100:100,r=nar?30:44;
      hairArt(s,x,y,r,M,{who:mix_&&t>0.5?'moa':'haru',mark:!mix_||t<0.5,color:mix_?mix(HC.haru,HC.moa,t):HC.haru,ex:t>0.6?'glare':'neutral'});ktxt(s,x,y+r*2.2,'t='+f2(t,2),{size:11,anchor:'middle'});}
    out(h).innerHTML=mix_?verdict(false,'표지와 머리색까지 섞으니 t = 0.75부터 하루가 아니라 모아처럼 보입니다. "하루가 흑화했다"가 아니라 "사람이 바뀌었다"가 됩니다.'):verdict(true,'헤어 다섯 축만 섞고 번 두 개·남색 줄·머리색은 고정했습니다. 끝까지 같은 사람(하루)으로 읽힙니다.');}
  allIn(h,draw);draw();};

/* ---------- 5부 AI 캐스팅 디렉터 ---------- */
var KM_KEYS=['hero','vopp','rival','vmir','x1','x2','x3'];
P.p5_kmeans=function(h){var c=ctl(h);c.innerHTML='<button type="button" class="btn" data-act="step">한 단계 진행</button><button type="button" class="btn" data-act="reset">처음부터</button>';var st=0;
  function run(k){var pts=KM_KEYS.map(function(x){return CAST[x][2];});var cen=[CAST.x2[2].slice(),CAST.hero[2].slice()];var lab=null,hist=[];
    for(var it=0;it<k;it++){if(it%2===0){lab=pts.map(function(p){return dist(p,cen[0])<=dist(p,cen[1])?0:1;});}else{cen=[0,1].map(function(g){var m=pts.filter(function(p,i){return lab[i]===g;});return m.length?mean(m):cen[g];});}hist.push(1);}
    return [cen,lab];}
  function draw(){var nar=W0(h),W=nar?420:760,H=nar?460:340;var s=svgOf(h,W,H,'k-평균');bg(s,W,H);var r=run(st),cen=r[0],lab=r[1];var cols=['#9aa5b1',C.orange];
    var P_=map2(s,60,20,nar?320:360,nar?300:280,1,4,KM_KEYS.map(function(k,i){return [CAST[k][2],CAST[k][0].split(' · ')[0],lab?cols[lab[i]]:C.navy,8];}));
    cen.forEach(function(cc,g){var q=P_(cc);el('rect',{x:q[0]-8,y:q[1]-8,width:16,height:16,fill:'none',stroke:cols[g],'stroke-width':3},s);});
    var tx=nar?30:520,ty=nar?390:60;var msg=['시작: 엑스트라 X2와 주인공 자리에 무리 중심 두 개를 둡니다(네모).','① 나누기: 각 배역을 더 가까운 중심의 무리에 넣습니다.','② 옮기기: 무리마다 평균을 내어 중심을 옮깁니다.','① 다시 나누기: 바뀐 중심으로 다시 나눕니다.','② 다시 옮기기: 더 바뀌지 않으면 끝.'];
    wtxt(s,tx,ty,msg[Math.min(st,4)],nar?30:16,20,{size:13,fill:C.ink});
    if(lab){var g1=KM_KEYS.filter(function(k,i){return lab[i]===1;}).map(function(k){return CAST[k][0].split(' · ')[0];});out(h).innerHTML='단계 '+st+': 주황 무리 = '+g1.join(', ')+' · 회색 무리 = 나머지. 지도는 다섯 축 가운데 묶음(가로)·실루엣(세로)만 보여 주지만, 나누기는 다섯 축 거리로 합니다.';}
    else out(h).innerHTML='"한 단계 진행"을 눌러 보세요. 배역 7명을 두 무리로 나눕니다. 누가 주연 쪽 무리에 들어갈까요?';}
  c.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){st=b.dataset.act==='reset'?0:Math.min(st+1,6);draw();});});draw();};
P.p5_embed=function(h){ctl(h).innerHTML=rgN('cw','AI가 보는 머리색 무게',0,2,0.25,1)+cbN('sw','사람 쪽 무게도 실루엣 3배로',false);
  /* 예시 임베딩: 헤어 다섯 축 + 머리색 밝기(0~1) */
  var BR={haru:0.75,sia:0.05,moa:0.65,x1:0.4,x2:0.45,x3:0.55};
  function draw(){var nar=W0(h),W=nar?420:760,H=nar?330:250;var s=svgOf(h,W,H,'사람의 거리와 AI의 거리');bg(s,W,H);var cw=rv(h,'cw'),wh=rv(h,'sw')?[1,1,1,1,3]:null;var H0=CAST.hero[2];
    var ks=['vopp','vmir','rival','x1','x2','x3'];var rows=ks.map(function(k){var v=CAST[k][2];var hu=dist(H0,v,wh);var b=BR[CAST[k][1]]-BR.haru;var ai=Math.sqrt(dist(H0,v)*dist(H0,v)+cw*cw*b*b);return [CAST[k][0],hu,ai];});
    var rh=rows.slice().sort(function(a,b){return b[1]-a[1];}).map(function(x){return x[0];}),ra=rows.slice().sort(function(a,b){return b[2]-a[2];}).map(function(x){return x[0];});
    var x0=nar?16:40;ktxt(s,x0,22,'순위',{size:12,weight:'bold'});ktxt(s,x0+(nar?40:60),22,'사람(감독)이 본 먼 순서',{size:12,weight:'bold',fill:C.navy});ktxt(s,x0+(nar?220:380),22,'AI가 본 먼 순서',{size:12,weight:'bold',fill:C.purple});
    var same=0;rh.forEach(function(nm,i){var y=48+i*(nar?40:30);if(ra[i]===nm)same++;ktxt(s,x0,y,(i+1)+'',{size:12.5});ktxt(s,x0+(nar?40:60),y,nm,{size:12,fill:C.ink});ktxt(s,x0+(nar?220:380),y,ra[i],{size:12,fill:ra[i]===nm?C.ink:C.red,weight:ra[i]===nm?'normal':'bold'});});
    out(h).innerHTML='여섯 배역 가운데 같은 순위에 놓인 배역 <b>'+same+' / 6</b>. 예시 AI는 헤어 다섯 축에 머리색 밝기까지 함께 봅니다. 머리색 무게를 올리면 시아(흑발)가 갑자기 "먼" 쪽으로 올라옵니다 — 사람이 정한 대립과 다른 이유로 멀어지는 것입니다.';}
  allIn(h,draw);draw();};
P.p5_sheet=function(h){ctl(h).innerHTML=sel('ax','시트에서 바꿀 축',AXN.map(function(n,i){return [String(i),n];}),'1')+cbN('fix','고정 문장 넣기(얼굴·옷·표정·나머지 축은 그대로)',true);
  function draw(){var nar=W0(h),W=nar?420:760,H=nar?420:400;var s=svgOf(h,W,H,'헤어 시트');bg(s,W,H);var ax=+rv(h,'ax'),fix=rv(h,'fix'),R=rng(42),drift=0;
    for(var i=0;i<9;i++){var v=[0.8,0.5,0.8,1.0,0.2];v[ax]=i/8;if(!fix){for(var j=0;j<5;j++)if(j!==ax){var dv=(R()-0.5)*0.5;v[j]=clamp(v[j]+dv,0,1);drift+=Math.abs(dv);}}
      var fw=nar?124:230,fh=nar?128:122,cx=(nar?75:130)+(i%3)*(nar?135:250),fy=8+Math.floor(i/3)*(fh+8),r=nar?28:30,cy=fy+r*1.6;el('rect',{x:cx-fw/2,y:fy,width:fw,height:fh,fill:'#fff',stroke:C.grid},s);
      var g=clipTo(s,cx-fw/2,fy,fw,fh);hairArt(g,cx,cy,r,v,{who:'haru',ex:fix?'smile':(['smile','neutral','glare'][Math.floor(R()*3)]),color:fix?HC.haru:mix(HC.haru,'#b07fc0',R()*0.6)});ktxt(s,cx-fw/2+6,fy+15,AXN[ax]+' '+f2(i/8,2),{size:11,fill:C.muted});}
    out(h).innerHTML=fix?verdict(true,'아홉 장에서 '+AXN[ax]+'만 0부터 1까지 바뀌었습니다. 시트 한 장이 다섯 축 가운데 한 축을 따라 자른 단면입니다.'):verdict(false,'고정 문장이 없으니 다른 축과 표정·머리색이 함께 흔들렸습니다(다른 축이 바뀐 양 합계 '+f2(drift,2)+'). 무엇 때문에 달라 보이는지 알 수 없습니다.');}
  allIn(h,draw);draw();};
P.p5_prob=function(h){ctl(h).innerHTML=rgN('p','한 장이 맞을 확률 p',0.8,0.99,0.01,0.9)+rgN('n','시트 장수',1,16,1,9);
  function draw(){var nar=W0(h),W=nar?420:760,H=nar?220:180;var s=svgOf(h,W,H,'모두 맞을 확률');bg(s,W,H);var p=rv(h,'p'),n=rv(h,'n'),q=Math.pow(p,n);var x0=30,bw=W-80;
    el('rect',{x:x0,y:60,width:bw,height:30,fill:'#eef1f5',rx:6},s);el('rect',{x:x0,y:60,width:bw*q,height:30,fill:q>=0.7?C.green:q>=0.4?C.orange:C.red,rx:6},s);ktxt(s,x0,45,p+'를 '+n+'번 곱하면 = '+f2(q,3),{size:15,fill:C.navy,weight:'bold'});
    
    out(h).innerHTML='한 장씩 '+f2(p*100,0)+'% 확률로 맞아도, '+n+'장이 <b>모두</b> 맞을 확률은 '+f2(q*100,1)+'%입니다. 그래서 기준 한 장을 먼저 확정하고, 나머지는 그 그림을 첨부해 한 장씩 만듭니다.';}
  allIn(h,draw);draw();};

/* ---------- 6부 실패 사례 실험실: 진단 순서 ---------- */
var DIAG=[['① 축 점수','헤어를 다섯 축 숫자로 제대로 매겼나(뒷모습 포함)'],['② 고정값','캐릭터 표지·머리색·표정이 지켜졌나'],['③ 거리 설계','주목도·대립 거리가 배역에 맞나'],['④ 무게·실루엣','중요한 축에 무게를 주었나, 그림자만으로 구별되나'],['⑤ 시트·보간','한 번에 한 축만 바꿨나, 장면 사이가 고른가']];
P.p6_order=function(h){ctl(h).innerHTML=DIAG.map(function(d,i){return cbN('c'+i,d[0]+' 통과',i<1);}).join('');
  function draw(){var nar=W0(h),W=nar?420:760,H=nar?330:200;var s=svgOf(h,W,H,'진단 순서');bg(s,W,H);var first=-1;
    DIAG.forEach(function(d,i){var ok=rv(h,'c'+i);if(!ok&&first<0)first=i;var x=nar?20:20+i*148,y=nar?20+i*60:40,w=nar?380:136;
      el('rect',{x:x,y:y,width:w,height:nar?50:110,rx:10,fill:ok?'#e6f4ea':(first===i?'#fff7ec':'#fff'),stroke:ok?C.green:(first===i?C.orange:C.grid),'stroke-width':first===i?3:1.4},s);
      ktxt(s,x+10,y+20,d[0],{size:13.5,weight:'bold',fill:ok?C.green:C.ink});wtxt(s,x+10,y+(nar?40:42),d[1],nar?40:12,16,{size:11.5,fill:C.muted});});
    out(h).innerHTML=first<0?verdict(true,'다섯 항목 모두 통과했습니다.'):'처음 걸린 곳: <b>'+DIAG[first][0]+'</b>. 뒤 항목을 먼저 고치면 앞에서 생긴 문제가 그대로 남습니다. 늘 ①부터 차례로 봅니다.';}
  allIn(h,draw);draw();};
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
/* ===================== 퀴즈·지식 색인·꾸러미 ===================== */
function quiz(q){var ans=+q.getAttribute('data-ans');var fb=q.querySelector('.fb');var OK=q.querySelector('.qok'),NO=q.querySelector('.qno');q.querySelectorAll('.opts button').forEach(function(b,i){b.addEventListener('click',function(){q.querySelectorAll('.opts button').forEach(function(x){x.classList.remove('ok','no');});b.classList.add(i===ans?'ok':'no');fb.innerHTML=i===ans?'⭕ '+OK.innerHTML:'❌ '+NO.innerHTML;});});}
function kg(){var raw=document.getElementById('kg-raw');var mount=document.getElementById('kg-mount');if(!raw||!mount)return;var K=JSON.parse(raw.textContent);var LG=(document.documentElement.lang||'ko').slice(0,2);function tx(o){o=o||{};return o[LG]||o.en||o.ko||'';}
  mount.innerHTML='<input class="kg-search" type="search"><div class="kg-list"></div>';var list=mount.querySelector('.kg-list'),inp=mount.querySelector('input');inp.placeholder='개념 찾기 (예: 거리, 평균, 보간)';inp.setAttribute('aria-label','지식 색인 검색');
  var TY={Concept:'개념',Method:'방법',Analogy:'비유',Application:'쓰임',OpenQuestion:'열린 질문'};var pre=document.body.getAttribute('data-root')||'';
  function render(){var qv=inp.value.trim().toLowerCase();list.innerHTML=K.nodes.filter(function(n){return !qv||(n.label.ko+' '+n.label.en+' '+tx(n.label)+' '+tx(n.definition)).toLowerCase().indexOf(qv)>=0;}).map(function(n){
    var nb=K.edges.filter(function(e){return e.s===n.id||e.o===n.id;}).map(function(e){var o=e.s===n.id?e.o:e.s;var m=K.nodes.filter(function(x){return x.id===o;})[0];return m?tx(m.label):'';}).filter(Boolean);
    return '<div class="kg-item"><span class="t">'+(TY[n.type]||n.type)+'</span><b>'+tx(n.label)+'</b><span class="muted">'+(tx(n.label)===n.label.en?'':n.label.en)+'</span><div>'+tx(n.definition)+'</div>'+(nb.length?'<div class="muted" style="font-size:12.5px">이웃: '+nb.join(', ')+'</div>':'')+'<a href="'+pre+n.page+n.anchor+'">설명 보러 가기 →</a></div>';}).join('');}
  inp.addEventListener('input',render);render();var ex=document.getElementById('export-mount');if(!ex)return;
  ex.innerHTML='<div class="exp-btns"><button class="btn" data-x="json">kg.json</button><button class="btn" data-x="ld">JSON-LD</button><button class="btn" data-x="ttl">Turtle (Protégé)</button><button class="btn" data-x="csv">CSV (Neo4j·Gephi)</button><button class="btn" data-x="bib">BibTeX</button><button class="btn" data-x="ris">RIS</button></div>';
  function dl(name,text,type){var b=new Blob([text],{type:type||'text/plain'});var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove();},500);}
  var base=K.page;var refs=JSON.parse((document.getElementById('refs-csl')||{textContent:'[]'}).textContent);
  ex.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){var x=b.getAttribute('data-x');
    if(x==='json')dl(base+'.kg.json',JSON.stringify(K,null,2),'application/json');
    if(x==='ld')dl(base+'.jsonld',document.getElementById('kg-ld').textContent,'application/ld+json');
    if(x==='ttl'){var t='@prefix lab: <urn:lab:> .\n@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .\n@prefix skos: <http://www.w3.org/2004/02/skos/core#> .\n\n';K.nodes.forEach(function(n){t+='<urn:'+n.id+'> a lab:'+n.type+' ;\n  skos:prefLabel "'+n.label.ko+'"@ko , "'+n.label.en+'"@en ;\n  rdfs:comment "'+n.definition.ko.replace(/"/g,'\\"')+'"@ko .\n\n';});K.edges.forEach(function(e){t+='<urn:'+e.s+'> lab:'+e.p+' <urn:'+e.o+'> .\n';});dl(base+'.ttl',t,'text/turtle');}
    if(x==='csv'){var c='id,type,label_ko,label_en,anchor\n'+K.nodes.map(function(n){return [n.id,n.type,n.label.ko,n.label.en,n.page+n.anchor].map(function(v){return '"'+String(v).replace(/"/g,'""')+'"';}).join(',');}).join('\n');c+='\n\nsource,relation,target\n'+K.edges.map(function(e){return [e.s,e.p,e.o].join(',');}).join('\n');dl(base+'.csv',c,'text/csv');}
    if(x==='bib')dl(base+'.bib',refs.map(function(r){return '@misc{'+r.id+',\n  title = {'+r.title+'},\n  author = {'+r.author+'},\n  note = {'+(r.note||'')+'},\n  year = {'+r.year+'}\n}';}).join('\n\n'));
    if(x==='ris')dl(base+'.ris',refs.map(function(r){return 'TY  - GEN\nTI  - '+r.title+'\nAU  - '+r.author+'\nPY  - '+r.year+'\nN1  - '+(r.note||'')+'\nER  - ';}).join('\n'));});});}

function boot(){document.querySelectorAll('[data-panel]').forEach(function(h){var k=h.getAttribute('data-panel');if(P[k]){try{P[k](h);}catch(e){h.textContent='실험을 불러오지 못했습니다.';if(window.console)console.warn(k,e);}}});
  document.querySelectorAll('.quiz').forEach(quiz);kg();practice();
  var pr=document.getElementById('prog');if(pr)window.addEventListener('scroll',function(){var d=document.documentElement;pr.style.width=(100*d.scrollTop/Math.max(1,d.scrollHeight-d.clientHeight))+'%';},{passive:true});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();
})();
