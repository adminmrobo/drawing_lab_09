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
