/* ════════ المحرّك ════════ */
const $=s=>document.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const stage=$('#stage'),scenesEl=$('#scenes');
scenesEl.innerHTML=SC.join('');
const scenes=$$('.scene');

/* أرقام بعلامات (~ ≥ + × – /) تُعزل باتجاه LTR حتى لا تنقلب */
(function ltr(root){const tw=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),ns=[];let n;
 while(n=tw.nextNode())if(!n.parentElement.closest('.ltr,[data-count]'))ns.push(n);
 const re=/[~≥≈>]?\d(?:[\d,.]*\d)?(?:[–\/]\d(?:[\d,.]*\d)?)?[%+×]?/g;
 ns.forEach(n=>{const s=n.textContent;if(!/[~≥≈>+×–\/]/.test(s))return;let last=0,m,fr=document.createDocumentFragment(),hit=false;
  while(m=re.exec(s)){if(!/[~≥≈>+×–\/]/.test(m[0]))continue;hit=true;fr.append(s.slice(last,m.index));
   const sp=document.createElement('span');sp.className='ltr';sp.textContent=m[0];fr.append(sp);last=m.index+m[0].length}
  if(hit){fr.append(s.slice(last));n.replaceWith(fr)}})})(scenesEl);

/* تقسيم العناوين إلى كلمات تصعد من خلف قناع */
$$('[data-split]').forEach(el=>{let k=0;
 const wrap=node=>{const w=document.createElement('span');w.className='w';const i=document.createElement('i');i.style.setProperty('--k',k++);i.append(node);w.append(i);return w};
 const walk=node=>[...node.childNodes].forEach(ch=>{
  if(ch.nodeType===3){const fr=document.createDocumentFragment();
   ch.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;fr.append(/^\s+$/.test(t)?' ':wrap(document.createTextNode(t)))});ch.replaceWith(fr)}
  else if(ch.tagName==='EM')walk(ch);
  else if(ch.tagName!=='BR'){const ph=document.createComment('');ch.replaceWith(ph);ph.replaceWith(wrap(ch))}});
 walk(el)});

/* توقيت ظهور العناصر */
scenes.forEach(sc=>{const it=$$('[data-e]',sc).filter(e=>!e.dataset.d),step=Math.min(80,1500/Math.max(1,it.length));
 it.forEach((e,i)=>e.style.setProperty('--d',Math.round(420+i*step)+'ms'));
 $$('[data-d]',sc).forEach(e=>e.style.setProperty('--d',e.dataset.d+'ms'))});

/* الشعار */
const logo=$('#logo'),lsw=$('#lsw');{let h='';for(let i=8;i>=1;i--)h+=`<img class="dp" src="${LOGO}" alt="" style="transform:translateZ(${-i*2.4}px)">`;
 lsw.innerHTML=h+`<img src="${LOGO}" alt="الهيئة السعودية للبيانات والذكاء الاصطناعي">`}
const LP={hero:[1186,96,1],dock:[48,24,.5]};
const logoTo=(p,inst)=>{const[x,y,s]=LP[p];if(inst)logo.style.transition='none';
 logo.style.transform=`translate(${x}px,${y}px) scale(${s})`;logo.classList.toggle('dock',p!=='hero');if(inst){void logo.offsetWidth;logo.style.transition=''}};

/* بطاقات الفئات */
const tiersEl=$('#tiers');
tiersEl.innerHTML=T.map((t,i)=>`<div class="tier" style="--c:${t.c}"><div class="tc"><i class="lamp"></i>${ico(i)}<b class="tn">${t.n}</b>
 <div class="tt tint num">${TV(t,0)}</div><div class="tb"><i></i></div></div>
 <div class="tp"><i class="lamp"></i><b>${t.n}</b><span class="num">${t.v}${t.u==='%'?'%':t.u?' '+t.u:''}</span></div></div>`).join('');
const tiers=[...tiersEl.children];
const LAY={hidden:i=>[668,300,264,330,0,.3],grid:i=>[102+(4-i)*283,292,264,330],dock:i=>[125+(4-i)*272,826,262,42],
 head:i=>[82+(4-i)*291,196,272,56],final:i=>[102+(4-i)*283,512,264,262]};
const setTiers=(m,st)=>tiers.forEach((el,i)=>{const[x,y,w,h,o=1,s=1]=LAY[m](i);
 el.classList.remove('m-hidden','m-grid','m-dock','m-head','m-final');el.classList.add('m-'+m);
 el.style.transitionDelay=(reduce?0:i*st)+'ms';el.style.transform=`translate(${x}px,${y}px) scale(${s})`;
 el.style.width=w+'px';el.style.height=h+'px';el.style.opacity=o;
 el.querySelector('.tb i').style.width=(m==='hidden'?0:T[i].pct)+'%'});
const setLamps=(on,base)=>tiers.forEach((el,i)=>{clearTimeout(el._t);if(!on){el.classList.remove('lit','burst');return}
 if(el.classList.contains('lit')||T[i].lamp===0)return;el._t=setTimeout(()=>el.classList.add('lit','burst'),reduce?0:base+i*160)});
const setReady=on=>tiers.forEach((el,i)=>{clearTimeout(el._r);el.classList.remove('showr');if(!on)return;
 el._r=setTimeout(()=>{el.classList.add('showr');el.classList.remove('burst');void el.offsetWidth;el.classList.add('burst')},reduce?0:1700+i*240)});
const setHi=h=>tiers.forEach((el,i)=>{el.classList.toggle('hi',h===i);el.classList.toggle('dimd',h!=null&&h!==i)});

/* العدّادات */
const fmt=(v,dec,sep)=>{let s=v.toFixed(dec);if(sep){const p=s.split('.');s=p[0].replace(/\B(?=(\d{3})+(?!\d))/g,',')+(p[1]?'.'+p[1]:'')}return s};
const count=sc=>$$('[data-count]',sc).forEach(el=>{const t=+el.dataset.count,dec=+el.dataset.dec||0,sep=el.dataset.sep==='1',fin=fmt(t,dec,sep);
 if(reduce){el.textContent=fin;return}
 const dl=parseFloat(getComputedStyle(el).getPropertyValue('--d'))||0,t0=performance.now()+dl+120,dur=1700,id=el._id=(el._id||0)+1;
 el.textContent=fmt(0,dec,sep);
 const f=now=>{if(el._id!==id)return;const p=Math.min(1,Math.max(0,(now-t0)/dur)),e=1-Math.pow(1-p,4);
  el.textContent=p<1?fmt(t*e,dec,sep):fin;if(p<1)requestAnimationFrame(f)};requestAnimationFrame(f)});

/* ════════ حقل الجسيمات: يتشكّل مع كل مشهد ════════ */
const FX=(()=>{
 const cv=$('#fx'),c=cv.getContext('2d');let res=1;
 const COL=['#BCD2FF','#34E3A4','#2AC9E6','#5B9DFF','#9388FF','#D18BFF','#F4C766','#FFFFFF'];
 const NG=LAND.length/2,N=NG+520,P=[],R=Math.random,D=Math.PI/180;
 for(let i=0;i<N;i++){const k=(i%NG)*2,la=LAND[k]*D,lo=LAND[k+1]*D,yv=Math.sin(la);
  P.push({x:R()*1600,y:R()*900,vx:0,vy:0,hx:R()*1600,hy:R()*900,gx:0,gy:0,s:.9+R()*1.7,a:0,c:0,c0:R()<.12?1+(i%5):0,
   k:.012+R()*.03,ph:R()*6.283,m:0,u:0,v:0,sp:0,X:Math.cos(la)*Math.sin(lo),Y:yv,Z:Math.cos(la)*Math.cos(lo)})}
 const vec=(la,lo)=>[Math.cos(la*D)*Math.sin(lo*D),Math.sin(la*D),Math.cos(la*D)*Math.cos(lo*D)];
 const CT=[['المملكة',24,45],['الإمارات',24.4,54.4],['المملكة المتحدة',53,-1.5],['سنغافورة',1.3,103.8],['الصين',35,104],
  ['كوريا الجنوبية',36.5,127.8],['الولايات المتحدة',39,-98]].map(a=>({n:a[0],v:vec(a[1],a[2])}));
 let spec={type:'field',amb:.25},G={x:350,y:478,r:270},gA=0,gT=0,t=0,cs=1,sn=0,cph=Math.cos(.36),sph=Math.sin(.36);
 const rot=(X,Y,Z)=>{const x=X*cs-Z*sn,z=X*sn+Z*cs;return[x,Y*cph-z*sph,Y*sph+z*cph]};
 const sample=(txt,size,cx,cy)=>{const o=document.createElement('canvas');o.width=1600;o.height=900;const k=o.getContext('2d');
  k.font=`700 ${size}px "IBM Plex Sans Arabic",sans-serif`;k.textAlign='center';k.textBaseline='middle';k.fillText(txt,cx,cy);
  const d=k.getImageData(0,0,1600,900).data,pts=[],st=4;
  for(let y=0;y<900;y+=st)for(let x=0;x<1600;x+=st)if(d[(y*1600+x)*4+3]>128)pts.push([x+R()*3,y+R()*3]);
  for(let i=pts.length-1;i>0;i--){const j=R()*(i+1)|0;[pts[i],pts[j]]=[pts[j],pts[i]]}return pts};
 function set(s){if(s.type==='globe'&&spec.type!=='globe')gT=0;spec=s;
  if(s.type==='text'){const pts=sample(s.text,s.size,s.cx,s.cy),n=Math.min(pts.length,1780);
   P.forEach((p,i)=>{if(i<n){p.m=2;p.gx=pts[i][0];p.gy=pts[i][1];p.c=R()<.8?6:7}else{p.m=0;p.c=p.c0}})}
  else if(s.type==='globe')P.forEach((p,i)=>{p.m=i<NG?1:0;p.c=i<NG?(R()<.82?0:1):p.c0});
  else if(s.type==='cols')P.forEach((p,i)=>{if(i<1300){const col=i%5;p.m=3;p.gx=XS[col]+(R()+R()+R()-1.5)*s.w;p.gy=R()*900;p.sp=14+R()*40;p.c=col+1}else{p.m=0;p.c=p.c0}});
  else if(s.type==='wave')P.forEach((p,i)=>{if(i<70*15){p.m=4;p.u=(i%70)/69;p.v=(i/70|0)/14;p.c=p.v>.5&&R()<.25?2:0}else{p.m=0;p.c=p.c0}});
  else P.forEach(p=>{p.m=0;p.c=p.c0});
  if(reduce)for(let i=0;i<40;i++)frame(1/30,true);kickLoop()}
 const kick=()=>P.forEach(p=>{const dx=p.x-800,dy=p.y-450;p.vx+=-dy*.014+(R()-.5)*12;p.vy+=dx*.014+(R()-.5)*12});
 function frame(dt,quiet){t+=dt;gT+=dt;const L0=(50+44*Math.sin(t*.12))*D;cs=Math.cos(L0);sn=Math.sin(L0);
  const isG=spec.type==='globe';gA+=((isG?1:0)-gA)*.05;
  if(!quiet){c.setTransform(res,0,0,res,0,0);c.clearRect(0,0,1600,900);c.globalCompositeOperation='lighter'}
  if(gA>.02&&!quiet){const g=c.createRadialGradient(G.x,G.y,G.r*.2,G.x,G.y,G.r*1.35);g.addColorStop(0,'rgba(60,120,255,.20)');g.addColorStop(.72,'rgba(52,227,164,.06)');g.addColorStop(1,'rgba(0,0,0,0)');
   c.globalAlpha=gA;c.fillStyle=g;c.beginPath();c.arc(G.x,G.y,G.r*1.35,0,7);c.fill();
   c.strokeStyle='rgba(150,200,255,.28)';c.lineWidth=1;c.beginPath();c.arc(G.x,G.y,G.r,0,7);c.stroke()}
  const amb=spec.amb||.2;
  for(let i=0;i<N;i++){const p=P[i];let tx,ty,ta,sz=p.s;
   if(p.m===1){const[x,y,z]=rot(p.X,p.Y,p.Z);tx=G.x+x*G.r;ty=G.y-y*G.r;ta=z>0?.35+.65*z:.04;sz*=z>0?1.15:.6}
   else if(p.m===2){tx=p.gx+Math.sin(t*1.7+p.ph)*1.6;ty=p.gy+Math.cos(t*1.3+p.ph)*1.6;ta=.7+.3*Math.sin(t*2+p.ph*5)**2;sz=1.9+p.s*.6}
   else if(p.m===3){p.gy-=p.sp*dt;if(p.gy<-10){p.gy=910;p.y=910;p.x=p.gx;p.a=0}tx=p.gx+Math.sin(t*.8+p.ph)*9;ty=p.gy;ta=spec.a*Math.sin(Math.PI*Math.min(1,Math.max(0,p.gy/900)))}
   else if(p.m===4){const v=p.v,pv=Math.pow(v,1.7);tx=800+(p.u-.5)*(1500+pv*1500);
    ty=560+pv*330+(Math.sin(p.u*9+t*.7)+Math.sin(p.u*4-t*.4+v*5))*(6+pv*26);ta=(.08+pv*.34)*(spec.amb/.16);sz=.8+pv*2}
   else{tx=p.hx+Math.sin(t*.21+p.ph)*38;ty=p.hy+Math.cos(t*.17+p.ph*1.7)*30;ta=amb*(.35+.65*Math.sin(t*.8+p.ph*3)**2)}
   p.vx=(p.vx+(tx-p.x)*p.k)*.86;p.vy=(p.vy+(ty-p.y)*p.k)*.86;p.x+=p.vx;p.y+=p.vy;p.a+=(ta-p.a)*.07;
   if(quiet)continue;c.globalAlpha=p.a;c.fillStyle=COL[p.c];
   if(sz<1.7)c.fillRect(p.x,p.y,sz,sz);else{c.beginPath();c.arc(p.x,p.y,sz*.55,0,6.3);c.fill()}}
  if(gA>.02&&!quiet){const A=CT[0].v;c.lineWidth=1.2;c.font='500 14px "IBM Plex Sans Arabic",sans-serif';c.textAlign='center';
   CT.forEach((o,ci)=>{const[x,y,z]=rot(...o.v),sx=G.x+x*G.r,sy=G.y-y*G.r;
    if(ci){const B=o.v,dot=A[0]*B[0]+A[1]*B[1]+A[2]*B[2],om=Math.acos(dot),so=Math.sin(om),pg=Math.min(1,Math.max(0,(gT-1.2-ci*.45)/1.5)),hs=pg<1?pg:(t*.22+ci*.13)%1;let pen=false;if(pg<=0)return;o.pg=pg;
     c.beginPath();for(let s=0;s<=pg+.0001;s+=1/36){const a=Math.sin((1-s)*om)/so,b=Math.sin(s*om)/so,l=1+.2*Math.sin(Math.PI*s),
       [ax,ay,az]=rot((A[0]*a+B[0]*b)*l,(A[1]*a+B[1]*b)*l,(A[2]*a+B[2]*b)*l);
      if(az>-.12){pen?c.lineTo(G.x+ax*G.r,G.y-ay*G.r):c.moveTo(G.x+ax*G.r,G.y-ay*G.r);pen=true}else pen=false}
     c.globalAlpha=gA*.42;c.strokeStyle='#F4C766';c.stroke();
     {const s=hs,a=Math.sin((1-s)*om)/so,b=Math.sin(s*om)/so,l=1+.2*Math.sin(Math.PI*s),[ax,ay,az]=rot((A[0]*a+B[0]*b)*l,(A[1]*a+B[1]*b)*l,(A[2]*a+B[2]*b)*l);
      if(az>-.12){c.globalAlpha=gA;c.fillStyle='#FFF1C9';c.beginPath();c.arc(G.x+ax*G.r,G.y-ay*G.r,2.6,0,7);c.fill()}}}
    if(z>.05&&(!ci||o.pg>=1)){const al=gA*Math.min(1,.35+z);c.globalAlpha=al;c.fillStyle=ci?'#FFFFFF':'#F4C766';c.beginPath();c.arc(sx,sy,ci?3.2:5.5,0,7);c.fill();
     if(!ci){for(const ph of[0,.5]){const u=(t*.55+ph)%1,pr=7+u*34;c.globalAlpha=al*(1-u);c.strokeStyle='#F4C766';c.lineWidth=1.6;c.beginPath();c.arc(sx,sy,pr,0,7);c.stroke()}c.lineWidth=1.2;c.globalAlpha=al}
     c.font=(ci?'500 14px':'700 19px')+' "IBM Plex Sans Arabic",sans-serif';c.fillText(o.n,sx,sy-(ci?11:17))}})}
  c.globalAlpha=1}
 let last=0,raf=0;
 const loop=now=>{const dt=Math.min(.05,(now-last)/1000||.016);last=now;frame(dt);if(!reduce)raf=requestAnimationFrame(loop)};
 const kickLoop=()=>{if(reduce){frame(.016)}else if(!raf)raf=requestAnimationFrame(loop)};
 const size=s=>{res=Math.min(2,Math.max(1,s*(devicePixelRatio||1)));cv.width=1600*res;cv.height=900*res;if(reduce)frame(.016)};
 return{set,kick,size,cv}})();

/* ════════ المخرج ════════ */
const dots=$('#dots'),pg=$('#pg'),prog=$('#prog'),blades=$('#blades'),ring=$('#ring'),beam=$('#beam');
blades.innerHTML=Array.from({length:14},(_,i)=>`<b style="--i:${i}"></b>`).join('');
dots.innerHTML=scenes.map(s=>`<button aria-label="${s.dataset.name}"><span>${s.dataset.name}</span></button>`).join('');
const db=[...dots.children];db.forEach((b,i)=>b.onclick=()=>go(i));
const TR={dolly:{T:1150,go:430},tilt:{T:1080,go:480},iris:{T:1130,go:430},scan:{T:1080,go:400},blades:{T:1600,go:900,swap:760}};
const pad=n=>String(n).padStart(2,'0');
const rerun=(el,cls)=>{el.className='';void el.offsetWidth;el.className=cls};
let cur=-1,busy=false;
function go(n,first){
 if(n<0||n>=scenes.length||n===cur||(busy&&!first))return;
 const prev=cur,d=DIR[n],inn=scenes[n],out=scenes[prev];cur=n;
 db.forEach((b,i)=>b.classList.toggle('on',i===n));
 pg.innerHTML=`<b>${pad(n+1)}</b> / ${pad(scenes.length)}`;prog.style.width=(n/(scenes.length-1)*100)+'%';
 try{history.replaceState(null,'','#'+(n+1))}catch(e){}
 logoTo(d.logo,!!first);
 setTiers(d.sec,d.sec==='grid'||d.sec==='final'?90:45);
 setLamps(!!d.lamps,prev>=0&&DIR[prev].lamps?0:1500);setReady(!!d.ready);setHi(d.hi);
 FX.set(d.fx);
 const enter=()=>{inn.classList.add('go');count(inn)};
 if(first||reduce){scenes.forEach((s,i)=>{s.className='scene'+(i===n?' on':'')});requestAnimationFrame(()=>requestAnimationFrame(enter));return}
 FX.kick();busy=true;
 const rev=n<prev,name=rev?DIR[prev].tr:d.tr,tr=TR[name];stage.classList.toggle('rev',rev);
 if(name==='blades'){blades.classList.remove('run');void blades.offsetWidth;blades.classList.add('run');
  setTimeout(()=>{out.classList.remove('on','go');inn.classList.add('on')},tr.swap)}
 else{out.classList.remove('on');out.classList.add('x-out','t-'+name);inn.classList.add('on','x-in','t-'+name);
  if(name==='iris')rerun(ring,'run');if(name==='scan')rerun(beam,rev?'runr':'run')}
 setTimeout(enter,tr.go);
 setTimeout(()=>{out.classList.remove('x-out','t-'+name,'go','on');inn.classList.remove('x-in','t-'+name);busy=false},tr.T);
}
$('#next').onclick=()=>go(cur+1);$('#prev').onclick=()=>go(cur-1);
const toggleFs=()=>{try{document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen().catch(()=>{})}catch(e){}};
$('#fs').onclick=toggleFs;
addEventListener('keydown',e=>{
 if(['ArrowDown','PageDown',' ','ArrowLeft','Enter'].includes(e.key)){e.preventDefault();go(cur+1)}
 else if(['ArrowUp','PageUp','ArrowRight','Backspace'].includes(e.key)){e.preventDefault();go(cur-1)}
 else if(e.key==='Home')go(0);else if(e.key==='End')go(scenes.length-1);
 else if(e.key.length===1&&'fFب'.includes(e.key))toggleFs()});
let acc=0,wt=0;
addEventListener('wheel',e=>{e.preventDefault();if(busy)return;acc+=e.deltaY;clearTimeout(wt);wt=setTimeout(()=>acc=0,180);
 if(Math.abs(acc)>45){go(cur+(acc>0?1:-1));acc=0}},{passive:false});
let ty=null,tx=null;
addEventListener('touchstart',e=>{ty=e.touches[0].clientY;tx=e.touches[0].clientX},{passive:true});
addEventListener('touchend',e=>{if(ty===null)return;const dy=ty-e.changedTouches[0].clientY,dx=e.changedTouches[0].clientX-tx;
 if(Math.abs(dy)>50&&Math.abs(dy)>Math.abs(dx))go(cur+(dy>0?1:-1));else if(Math.abs(dx)>50)go(cur+(dx>0?1:-1));ty=null},{passive:true});
if(!reduce)addEventListener('mousemove',e=>{const mx=e.clientX/innerWidth-.5,my=e.clientY/innerHeight-.5;
 FX.cv.style.transform=`translate(${-mx*18}px,${-my*12}px)`;$('.bg').style.transform=`translate(${mx*14}px,${my*10}px) scale(1.03)`});
const fit=()=>{const s=Math.min(innerWidth/1600,innerHeight/900);stage.style.transform=`translate(-50%,-50%) scale(${s})`;FX.size(s)};
addEventListener('resize',fit);fit();
setTiers('hidden',0);
const start=()=>{const h=parseInt(location.hash.slice(1));go(h>0&&h<=scenes.length?h-1:0,true)};
(document.fonts&&document.fonts.ready?Promise.race([document.fonts.load('700 100px "IBM Plex Sans Arabic"','0123456789'),new Promise(r=>setTimeout(r,1500))]):Promise.resolve()).then(start,start);
