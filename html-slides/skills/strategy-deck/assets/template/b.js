/* ════════ طبقة البيانات — محتوى توضيحي افتراضي، استبدله بمحتوى مصدرك ════════ */
const T=[
 {id:'access',n:'الإتاحة على مدار الساعة',c:'#34E3A4',v:'24',u:'ساعة',pct:45,d:'كل مستفيد'},
 {id:'selfserve',n:'الإنجاز الذاتي',c:'#2AC9E6',v:'4.5',u:'مليون',pct:40,d:'ينجز معاملته دون مراجعة فرع'},
 {id:'entities',n:'الجهات المرتبطة',c:'#5B9DFF',v:'1,200',u:'',pct:10,d:'تقدّم خدماتها عبر المنصة'},
 {id:'dataexchange',n:'تبادل البيانات',c:'#9388FF',v:'9,000',u:'',pct:50,lamp:0,d:'يربط الأنظمة ببعضها'},
 {id:'flagship',n:'الخدمات النموذجية',c:'#D18BFF',v:'8',u:'',pct:25,lamp:0,d:'خدمات تُصنَّف مرجعًا'}];
const IC={
 access:'<path d="M3 5.5c3-1 6-1 9 1v13c-3-2-6-2-9-1zM21 5.5c-3-1-6-1-9 1v13c3-2 6-2 9-1z"/>',
 selfserve:'<rect x="3" y="7.5" width="18" height="12" rx="2"/><path d="M9 7.5V5.5A1.5 1.5 0 0 1 10.5 4h3A1.5 1.5 0 0 1 15 5.5v2M3 13h18"/>',
 entities:'<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
 dataexchange:'<rect x="7" y="7" width="10" height="10" rx="1.5"/><path d="M10 3v4M14 3v4M10 17v4M14 17v4M3 10h4M3 14h4M17 10h4M17 14h4"/>',
 flagship:'<circle cx="12" cy="12" r="1.6"/><ellipse cx="12" cy="12" rx="9.5" ry="4"/><ellipse cx="12" cy="12" rx="9.5" ry="4" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9.5" ry="4" transform="rotate(120 12 12)"/>'};
const CN={sg:'سنغافورة',gb:'المملكة المتحدة',kr:'كوريا الجنوبية',us:'الولايات المتحدة',cn:'الصين',ae:'الإمارات',sa:'المملكة'};
const ico=i=>`<span class="ico" style="--c:${T[i].c}"><svg viewBox="0 0 24 24">${IC[T[i].id]}</svg></span>`;
const fl=c=>`<i class="fl ${c}"></i>`;
const C=s=>{const v=parseFloat(s.replace(/,/g,'')),dec=(s.split('.')[1]||'').length;
  return `<span class="num" data-count="${v}" data-dec="${dec}" ${s.includes(',')?'data-sep="1"':''}>${s}</span>`};
const TV=(t,cnt=1)=>t.u==='%'?`<span class="ltr">${cnt?C(t.v):t.v}%</span>`:`${cnt?C(t.v):t.v}${t.u?`<small>${t.u}</small>`:''}`;
/* قيمة برقم ووحدة: ['40','%'] أو ['4.5','مليون'] */
const NV=(v,u,cnt=1)=>u==='%'?`<span class="ltr">${cnt?C(v):v}%</span>`:`${cnt?C(v):v}${u?`<small>${u}</small>`:''}`;
const hd=(k,h,sub,cls='')=>`<header class="hd ${cls}">${k?`<span class="kick" data-e="fade" data-d="120">${k}</span>`:''}<h2 data-split>${h}</h2>${sub?`<p class="sub" data-e data-d="520">${sub}</p>`:''}</header>`;
const sw=(t,cls='')=>`<div class="strip ${cls}" data-e><b>الخلاصة</b><span>${t}</span></div>`;
const refs=t=>`<div class="refs" data-e="fade">${t}</div>`;
const SC=[];const S=(name,html)=>SC.push(`<section class="scene" data-name="${name}">${html}</section>`);

/* 1 الغلاف */
S('الغلاف',`<div class="cv"><span class="date" data-e>عرض توضيحي · اسم الجهة</span>
<h1 data-split>جاهزية الخدمات الرقمية:<br>مقارنة مرجعية ومستهدفات مقترحة لعام <em style="color:var(--gold)">2035</em></h1>
<p data-e data-d="900">مثال يوضّح مكونات القالب: مقارنة مرجعية بين الدول، وخمسة محاور، ومستهدفات مقترحة لعام 2035. الأرقام غير حقيقية.</p>
<div class="chips">${[['المقارنة المرجعية','var(--c1)'],['المحاور الخمسة','var(--c3)'],['مستهدفات 2035','var(--gold)']].map((x,i)=>`<span data-e="pop" data-d="${1100+i*120}" style="--c:${x[1]}">${x[0]}</span>`).join('')}</div></div>
<div class="cvh" data-e="fade" data-d="1700">جاهزية الخدمات الرقمية: مقارنة مرجعية (مثال توضيحي) · اسم المؤلف، الصفة · بيانات افتراضية للتوضيح</div>`);

/* 2 المستهدفات المقترحة — لكل مستهدف رسم يعبّر عن معناه */
const TD=['إتاحة الخدمات الأساسية لكل مستفيد على مدار اليوم، بحلول 2035','نصف المستفيدين ينجزون معاملاتهم دون مراجعة فرع، بحلول 2035','جهة وفرع ومركز خدمة، مرتبطة بالمنصة الموحدة، بحلول 2035','واجهة ربط، نصفها على الأقل مفتوح للشركاء، بحلول 2035','خدمات في قائمة أفضل 50 خدمة رقمية، بحلول 2035'];
const pers=(x,y,on,j)=>`<g class="pn ${on?'on':''}" style="--j:${j}" transform="translate(${x} ${y})"><circle r="7" cy="-13"/><path d="M-11 14c0-11 5-17 11-17s11 6 11 17z"/></g>`;
const STARS=[[30,28],[118,20],[160,44],[196,26],[48,96],[92,118],[134,88],[206,78]];
const TGV=[
 /* على مدار الساعة: حلقة مكتملة */ `<circle class="trk" cx="110" cy="78" r="58"/><circle class="rg full" cx="110" cy="78" r="58" pathLength="100" transform="rotate(-90 110 78)"/>${[0,1,2].map(k=>pers(84+k*26,86,1,k)).join('')}`,
 /* النصف: 5 من كل 10 */ [0,1,2,3,4,5,6,7,8,9].map(k=>pers(202-(k%5)*46,46+(k/5|0)*62,k<5,k)).join(''),
 /* شبكة الجهات المرتبطة */ `<path class="ln" d="M110 34L66 76M110 34l44 42M66 76L40 118M66 76l22 42M154 76l-22 42M154 76l26 42"/>${[[110,34,0],[66,76,1],[154,76,2],[40,118,3],[88,118,4],[132,118,5],[180,118,6]].map(n=>`<g class="nd on" style="--j:${n[2]}" transform="translate(${n[0]} ${n[1]})"><circle r="${n[2]?12:15}"/></g>`).join('')}`,
 /* نصفها على الأقل */ `<path class="trk" d="M30 118a80 80 0 0 1 160 0"/><path class="rg half" d="M190 118a80 80 0 0 0-160 0" pathLength="100"/><path class="mk" d="M110 26v26"/>${pers(110,104,1,0)}`,
 /* 8 في القائمة */ `${Array.from({length:84},(_,k)=>`<circle class="dt" cx="${14+(k%14)*15}" cy="${18+(k/14|0)*23}" r="1.5"/>`).join('')}${STARS.map((p,k)=>`<path class="sr on" style="--j:${k}" transform="translate(${p[0]} ${p[1]})" d="M0-9l2.6 5.8 6.4.7-4.8 4.3 1.3 6.2L0 3.9l-5.5 3.1 1.3-6.2-4.8-4.3 6.4-.7z"/>`).join('')}`];
S('المستهدفات المقترحة',hd('عرض توضيحي','المستهدفات المقترحة لعام <em>2035</em>')+
`<div class="tg2">${T.map((t,i)=>`<div class="g" data-e style="--c:${t.c}"><svg class="tgv" viewBox="0 0 220 150">${TGV[i]}</svg><div class="bn tint">${TV(t)}</div><h3>${ico(i)}${t.n}</h3><p>${TD[i]}</p></div>`).join('')}</div>
<div class="note" data-e>بيانات افتراضية للتوضيح: المستهدفات أرقام مثال لا تمثل خطة حقيقية. المصادر: [1] مؤشر الخدمات · [2] سجل الواجهات · [3] قائمة أفضل 50 خدمة · [4] سجل المستفيدين.</div>`);

/* 3 الوضع اليوم */
const rk=r=>r?`<u>${r.replace(/(~?#\d+)/,'<span class="ltr">$1</span>')}</u>`:'';
const sbp=(c,title,cap,rows,max,note,src)=>`<div class="g" data-e style="--c:${c}"><h3>${title}</h3><div class="cap">${cap}</div>
${rows.map((r,j)=>`<div class="br ${r[0]==='sa'?'now':''}"><span>${fl(r[0])}${CN[r[0]]}</span><div class="tk"><i style="--p:${Math.max(.6,parseFloat(r[1].replace(/,/g,''))/max*100).toFixed(1)}%;--j:${j}"></i></div><b class="num">${r[1]}${r[3]||''}</b>${rk(r[2])}</div>`).join('')}
<div class="nt">${note}</div><div class="sr">${src}</div></div>`;
S('الوضع اليوم',hd('02 · المقارنة المرجعية','اليوم: المرتبة <em>19</em> في المعاملات الرقمية، والمرتبة <em>18</em> من 30 في واجهات الربط لكل مليون مستفيد','','xl')+
`<div class="sb">${sbp('var(--c1)','إنجاز المعاملات رقميًا، سنة الأساس','% من المعاملات المنجزة دون مراجعة فرع · الترتيب من 50',
 [['kr','80','#1','%'],['gb','70','#3','%'],['sg','60','#5','%'],['us','55','#9','%'],['ae','45','#13','%'],['sa','40','#19','%'],['cn','30','#27','%']],85,
 'صعدت المملكة من المرتبة 22 خلال سنة واحدة.','المصدر: [1]')}
${sbp('var(--c4)','واجهات الربط لكل مليون مستفيد، سنة الأساس','واجهات ربط منشورة لكل مليون مستفيد · الترتيب بين 30 دولة مدرجة',
 [['us','6,000','#1'],['kr','4,000','#2'],['sg','3,000','#4'],['gb','2,500','#5'],['cn','1,500','#7'],['ae','800','#11'],['sa','500','#18']],6400,
 'سجل الجهة: 4,500 واجهة ربط منشورة حتى الآن.','المصادر: [2,7]')}
${sbp('var(--c5)','قائمة أفضل 50 خدمة رقمية، سنة الأساس','الخدمات المدرجة بحسب الدولة · الترتيب',
 [['sg','12','#1'],['gb','9','#2'],['us','7','#3'],['kr','6','#4'],['ae','4','#6'],['cn','3','#7 مكرر'],['sa','2','~#9']],13,
 'خارج القائمة: 40 خدمة مرشّحة في المملكة.','المصادر: [3,9] · القائمة افتراضية لأغراض المثال')}</div>
${sw('المعاملات الرقمية تتحسن، وواجهات الربط قليلة: 500 لكل مليون مستفيد (المرتبة 18 من 30)، وخدمتان فقط في قائمة أفضل 50 خدمة.','s3')}
${refs('المراجع: [1] [2] [3] [7] [9]')}`);

/* 4 جدول المقارنة: y مستهدف محدد · p برنامج/إطار/ميزانية/رقم جزئي · n لم يُرصد */
const BT=[
 [['y','20 ساعة · 2033'],['y','22 ساعة · 2035'],['p','إطار فقط'],['p','دون مستهدف'],['y','24 ساعة · 2033'],['p','تغطية >80% · 2035'],['y','24 ساعة · 2035']],
 [['y','5 ملايين · 2035'],['y','مليون مستفيد · دون سنة نهاية'],['n','—'],['y','8 ملايين · 2035'],['n','—'],['p','برنامج إقليمي · دون رقم'],['y','4.5 مليون · 2035']],
 [['n','—'],['p','~200 جهة · سنة الأساس'],['p','خطة ربط · دون رقم'],['y','500 جهة · 2033'],['p','خطة ربط · دون رقم'],['n','—'],['y','1,200 · 2035']],
 [['y','20,000 · 2035'],['y','6,000 · 2033–35'],['p','~700 واجهة · أُعلن سابقًا'],['p','«آلاف الواجهات» · 2035'],['p','منصة ربط موحدة · 2033'],['p','400 واجهة سنويًا · حتى 2035'],['y','9,000 · 2035']],
 [['p','5 خدمات مرشّحة · 2033'],['p','ميزانية ابتكار · 2033–35'],['n','—'],['p','~30 خدمة تجريبية · 5 سنوات'],['n','—'],['n','—'],['y','8 · 2035']]];
const BC=['kr','sg','us','gb','ae','cn','sa'],BS=[3,3,0,2,1,0,5];
S('جدول المقارنة',hd('02 · المقارنة المرجعية','المملكة تقترح مستهدفًا محددًا لكل محور من الخمسة')+
`<div class="bt"><div class="r h" data-e="fade"><span>المحور</span>${BC.map(c=>`<span class="${c==='sa'?'sa':''}">${fl(c)}${c==='sa'?'المملكة (مقترح)':CN[c]}</span>`).join('')}</div>
${BT.map((row,i)=>`<div class="r b" data-e="clip" style="--c:${T[i].c}"><div class="nm"><b>${T[i].n}</b><small>${T[i].d}</small></div>${row.map((c,j)=>`<div class="cl ${c[0]} ${j===6?'sa':''}">${c[1]}</div>`).join('')}</div>`).join('')}
<div class="r s" data-e="clip"><div class="nm"><b>المستهدفات المحددة</b><small>المحاور التي لها مستهدف محدد</small></div>${BS.map((n,j)=>`<div class="cl ${j===6?'sa':''}"><span class="pp">${[0,1,2,3,4].map(k=>`<i class="${k<n?'f':''}" style="--j:${k}"></i>`).join('')}</span><b>${n} من 5</b></div>`).join('')}</div>
<div class="lgd" data-e="fade"><span class="y">مستهدف محدد</span><span class="p">برنامج أو إطار أو ميزانية أو رقم جزئي</span><span class="n">— لم يُرصد</span><span>السنة = سنة المستهدف</span></div></div>
${sw('لكل محور ما يقابله عند دول المقارنة. كوريا الجنوبية وسنغافورة لديهما مستهدفات لثلاثة محاور، والمملكة للخمسة كلها.','s4')}
${refs('المراجع: [1]، [5–41] (مدرجة في مشهد المراجع)')}`);

/* 5 المحاور الخمسة: من القمة إلى القاعدة */
const LD=[[2,'','جهات تقدّم خدماتها عبر المنصة',['120',''],'جهة مرتبطة، سنة الأساس [7]','كل جهة رئيسية بحلول 2033',fl('gb')+'المملكة المتحدة: 500 جهة مرتبطة بحلول 2033 [26]'],
 [4,'','خدمات تُصنَّف مرجعًا',['2',''],'في قائمة أفضل 50 خدمة رقمية، سنة الأساس [3]','في قائمة أفضل 50 خدمة',fl('sg')+'سنغافورة: 12 من 50 · '+fl('gb')+'المملكة المتحدة: 9، سنة الأساس [3]'],
 [3,'','واجهات تربط الأنظمة ببعضها',['4,500',''],'واجهة ربط منشورة حتى الآن [7]','نصفها على الأقل مفتوح · 1,000 لكل مليون',fl('kr')+'كوريا: 20,000 بحلول 2035 · 5,000 لكل مليون مستفيد [31,34]'],
 [1,'','مستفيدون ينجزون معاملاتهم بأنفسهم',['20','%'],'ينجزون معاملاتهم ذاتيًا، استطلاع سنة الأساس [38]','نصف المستفيدين [4]',fl('gb')+'المملكة المتحدة: 8 ملايين مستفيد بحلول 2035، نحو ربع المستفيدين [18]'],
 [0,'','كل مستفيد',['40','%'],'من المعاملات تُنجز رقميًا · المرتبة 19 من 50، سنة الأساس [1]','إتاحة على مدار الساعة؛ ≥85% من المعاملات رقمية',fl('kr')+'كوريا: 80% من المعاملات رقمية، الأولى، سنة الأساس [1]']];
S('المحاور الخمسة',hd('03 · المحاور الخمسة','خمسة محاور: من الوضع اليوم إلى مستهدفات <em>2035</em>')+
`<div class="ldr"><div class="r h" data-e="fade"><span>المحور</span><span>الوضع اليوم</span><span></span><span>المستهدف المقترح 2035</span><span>الأفضل بين دول المقارنة (السنة)</span></div>
${LD.map((r,k)=>{const t=T[r[0]];return `<div class="r b" data-e style="--c:${t.c};--w:${56+k*11}%"><div class="py"><div>${ico(r[0])}<span><b>${t.n}</b><small>${r[2]}</small></span></div></div>
<div class="td"><b class="num">${NV(r[3][0],r[3][1])}</b><span>${r[4]}</span></div><i class="ar"></i>
<div class="tt"><b class="gold">${TV(t)}</b><span>${r[5]}</span></div><div class="bs">${r[6]}</div></div>`}).join('')}</div>
${sw('ثلاثة مستهدفات تتقدم على دول المقارنة: الإتاحة والإنجاز الذاتي والجهات المرتبطة. ومستهدفا تبادل البيانات والخدمات النموذجية عند مستوى الخطة المعتمدة.','s5')}
${refs('المراجع: [1] [3] [4] [7] [18] [26] [31] [34] [38]')}`);

/* 6 الترتيب المتوقع */
const br=(cls,lab,p,val,j)=>`<div class="br ${cls}"><span>${lab}</span><div class="tk"><i style="--p:${p}%;--j:${j}"></i></div><b class="num">${val}</b></div>`;
const SA=fl('sa'),q=(f,n,y)=>fl(f)+n+(y?` <em>${y}</em>`:''),BY='سنة الأساس';
const PS=[
 ['المرتبة الأولى','المعاملات المنجزة رقميًا، % من الإجمالي · الترتيب اليوم: 19 من 50',[['tgt',q('sa','المملكة','2035'),94,'≥85%'],['',q('kr','كوريا الجنوبية',BY),88,'80%'],['',q('gb','المملكة المتحدة',BY),77,'70%'],['now',q('sa','المملكة',BY),44,'40%']],'','المصدر: [1]'],
 ['المرتبة الأولى','النسبة المستهدفة من المستفيدين · الترتيب بين دول المقارنة',[['tgt',q('sa','المملكة','2035'),94,'النصف · 4.5 مليون'],['',q('gb','المملكة المتحدة','2035'),47,'~25% · 8 ملايين'],['',q('sg','سنغافورة','دون تاريخ'),37.6,'20% · مليون']],'','المصادر: [4,11,12,18]'],
 ['المرتبة الأولى','مستهدفات ربط الجهات بالمنصة · الترتيب بين دول المقارنة',[['tgt',q('sa','المملكة','2035'),94,'1,200'],['',q('gb','المملكة المتحدة','2033'),39,'500'],['',q('sg','سنغافورة',BY),15.7,'~200 جهة'],['now',q('sa','المملكة',BY),9.4,'120']],'','المصادر: [7,20,26]'],
 ['نحو المرتبة التاسعة','واجهات الربط لكل مليون مستفيد، سنة الأساس · الترتيب اليوم: 18 من 30',[['',q('us','الولايات المتحدة'),94,'6,000'],['',q('cn','الصين'),23.5,'1,500'],['tgt',q('sa','المملكة','2035'),15.7,'1,000 · 9,000'],['',q('ae','الإمارات'),12.5,'800'],['now',q('sa','المملكة',BY),7.8,'500']],'ثماني دول تسبقها، منها كوريا الجنوبية (4,000) وسنغافورة (3,000).','المصادر: [2] · حساب المثال من [31]'],
 ['المرتبة 3','الإدراجات في قائمة أفضل 50 خدمة، سنة الأساس · الترتيب اليوم: نحو 9',[['',q('sg','سنغافورة'),94,'12'],['',q('gb','المملكة المتحدة'),70.5,'9'],['tgt',q('sa','المملكة','2035'),62.7,'8'],['',q('ae','الإمارات'),31.3,'4'],['now',q('sa','المملكة',BY),15.7,'2']],'تسبقها دولتان: سنغافورة (12) والمملكة المتحدة (9).','المصدر: [3]']];
S('الترتيب المتوقع',hd('03 · المحاور الخمسة','بمستهدفات 2035 تتصدر المملكة <em>ثلاثة محاور</em> وتتقدم في محورين','','l')+
`<div class="ps">${PS.map((p,i)=>`<div class="g" data-e style="--c:${T[i].c}"><h3>${T[i].n}<u class="${i<3?'top':''}">${p[0]}</u></h3><div class="cap">${p[1]}</div>${p[2].map((b,j)=>br(b[0],b[1],b[2],b[3],j)).join('')}${p[3]?`<div class="nt">${p[3]}</div>`:''}<div class="sr">${p[4]}</div></div>`).join('')}
<div class="g sc" data-e="pop"><b class="swl">الخلاصة</b><p>بأرقام المثال: الصدارة في المعاملات الرقمية والإنجاز الذاتي والجهات المرتبطة، ونحو المرتبة التاسعة من 30 في واجهات الربط، والثالثة في قائمة أفضل 50 خدمة.</p>
<div class="key"><span><i></i>المقارنة المرجعية</span><span class="k2"><i></i>المملكة اليوم</span><span class="k3"><i></i>المملكة 2035 (مقترح)</span></div></div></div>
${refs('المراجع: [1] [2] [3] [4] [7] [11] [12] [18] [20] [26] [31]')}`);

/* 7 كيف نصل */
const PW=[['قناة رقمية موحدة لكل مستفيد',['40','%'],'من المعاملات تُنجز رقميًا، سنة الأساس [1]',['بوابة الخدمات الموحدة','تطبيق الجوال','مركز اتصال يعمل على مدار الساعة'],'إتاحة على مدار الساعة؛ ≥85% من المعاملات رقمية'],
 ['رحلة مستفيد بلا مراجعة فرع',['20','%'],'ينجزون معاملاتهم ذاتيًا، سنة الأساس [38]',['إعادة تصميم أكثر عشر رحلات طلبًا','مساعد رقمي للاستفسارات','أكشاك خدمة ذاتية في المواقع العامة'],'نصف المستفيدين [4]'],
 ['ربط الجهات على مراحل بحسب الطلب',['120',''],'جهة مرتبطة، سنة الأساس [7]',['حزمة ربط جاهزة للجهات','فريق مساندة ميداني','اتفاقيات مستوى الخدمة'],'كل جهة رئيسية بحلول 2033'],
 ['واجهات موثّقة، على نطاق واسع',['4,500',''],'واجهة ربط منشورة حتى الآن [7]',['دليل الواجهات ومعاييرها','بيئة اختبار للشركاء','فريق دعم للجهات المرتبطة'],'نصفها على الأقل مفتوح · 2× اليوم'],
 ['مسار لتطوير الخدمات النموذجية',['2',''],'في قائمة أفضل 50 خدمة، سنة الأساس [3]',['مختبر تجربة المستفيد','جائزة داخلية للخدمة النموذجية (مخطط لها)','تعاون مع مراكز تصميم الخدمات'],'في قائمة أفضل 50 خدمة']];
S('كيف نصل',hd('04 · الطريق إلى المستهدفات','كيف نصل: لكل محور برنامج يقوده')+
`<div class="pw"><div class="r h" data-e="fade"><span>المحور والبرنامج القائد</span><span>الوضع اليوم</span><span>البرامج التي توصلنا</span><span>المستهدف المقترح 2035</span></div>
${PW.map((r,i)=>`<div class="r b" data-e="side" style="--c:${T[i].c}"><div class="nm"><i class="no num">0${i+1}</i><span><b>${T[i].n}</b><small>${r[0]}</small></span></div>
<div class="td"><b class="num">${NV(r[1][0],r[1][1])}</b><span>${r[2]}</span></div>
<div class="pr">${r[3].map((x,j)=>`<span style="--j:${j}">${x}</span>`).join('')}</div>
<div class="tt"><b class="gold">${TV(T[i])}</b><span>${r[4]}</span></div></div>`).join('')}
<div class="rule" data-e><b>القاعدة المشتركة</b><span>القياس من سجلات الأنظمة مباشرة · لوحة قياس واحدة للمحاور الخمسة</span></div></div>
${sw('برنامج واحد يقود كل محور، وبقية البرامج تسانده.','s7')}
${refs('المراجع: [1] [3] [4] [7] [38]')}`);

/* صور الشخصيات (رسوم مسطّحة) */
const AV=(()=>{const SK='#E2B08C',EYE='<circle cx="53.5" cy="59" r="1.7" fill="#2a2030"/><circle cx="66.5" cy="59" r="1.7" fill="#2a2030"/><path d="M55 68q5 3.6 10 0" fill="none" stroke="#8a4b3a" stroke-width="1.6" stroke-linecap="round"/>',
 GL='<g fill="none" stroke="#1d2233" stroke-width="1.6"><circle cx="53.5" cy="59" r="5.6"/><circle cx="66.5" cy="59" r="5.6"/><path d="M59.1 59h1.8M47.9 58l-4-1.5M72.1 58l4-1.5"/></g>',
 woman=(hj,hj2,body,extra,gl)=>`<path d="M16 122c2-25 21-35 44-35s42 10 44 35z" fill="${body}"/>${extra}<path d="M60 24c-21 0-32 16-32 35 0 17 6 31 13 40h38c7-9 13-23 13-40 0-19-11-35-32-35z" fill="${hj}"/><ellipse cx="60" cy="60" rx="15" ry="18.5" fill="${SK}"/><path d="M43.5 64c2 16 8 25 16.5 25s14.5-9 16.5-25c-3 10-9 15.5-16.5 15.5S46.5 74 43.5 64z" fill="${hj2}"/><path d="M45 50c4-8 10-11 15-11s11 3 15 11c-3-4-9-6-15-6s-12 2-15 6z" fill="${hj2}"/>${EYE}${gl?GL:''}`,
 man=(cloth,pat,gl)=>`<path d="M16 122c2-25 21-35 44-35s42 10 44 35z" fill="#F3F5FA"/><path d="M60 88v34M52 88l8 9 8-9" fill="none" stroke="#c9d0de" stroke-width="1.6"/><rect x="54" y="74" width="12" height="15" fill="${SK}"/>
<path d="M60 22c-20 0-30 13-31 31l-5 44c8-5 15-7 22-7V58h28v32c7 0 14 2 22 7l-5-44c-1-18-11-31-31-31z" fill="${cloth}"/>${pat}<ellipse cx="60" cy="60" rx="15" ry="18.5" fill="${SK}"/>
<path d="M45 64c1 14 7 21 15 21s14-7 15-21c-3 9-8 12.5-15 12.5S48 73 45 64z" fill="#3b2a22"/><path d="M36 40c9-9 39-9 48 0M35 46c10-9 40-9 50 0" fill="none" stroke="#14161f" stroke-width="4.2" stroke-linecap="round"/>${EYE}${gl?GL:''}`;
 const P=[woman('#2E9C80','#237A64','#1a2748','<path d="M78 92l10 30" stroke="#F4C766" stroke-width="5" stroke-linecap="round"/>',0),
  man('url(#shm)','',0),
  woman('#1c2440','#121831','#0f1530','<path d="M60 90v32" stroke="#F4C766" stroke-width="1.8"/><circle cx="60" cy="96" r="2.6" fill="#F4C766"/>',0),
  man('#FBFCFE','',1),
  woman('#8E7CC8','#6f5eab','#F3F5FA','<path d="M60 90v32M50 88l10 12 10-12" fill="none" stroke="#c9d0de" stroke-width="1.6"/>',1)];
 return i=>`<span class="av" style="--c:${T[i].c}"><svg viewBox="0 0 120 120"><defs><clipPath id="avc${i}"><circle cx="60" cy="60" r="58"/></clipPath><pattern id="shm" width="7" height="7" patternUnits="userSpaceOnUse"><rect width="7" height="7" fill="#fff"/><path d="M0 0h3.5v3.5H0zM3.5 3.5H7V7H3.5z" fill="#C4473D"/></pattern></defs>
<circle cx="60" cy="60" r="58" fill="${T[i].c}" opacity=".3"/><g clip-path="url(#avc${i})">${P[i]}</g></svg></span>`})();

/* 8 الشخصيات */
const PZ=[['سارة، 27 عامًا','مستفيدة، مدينة متوسطة','إنهاء معاملتها مساءً بعد الدوام، دون انتظار فتح الفرع','بوابة موحدة وتطبيق جوال يعملان على مدار الساعة','تُنجَز معاملتها رقميًا من أولها إلى آخرها','إتاحة يومية لكل مستفيد بحلول 2035'],
 ['خالد','صاحب منشأة صغيرة','تجديد التراخيص ومتابعة الطلبات دون مراجعة أي فرع','رحلة ذاتية معاد تصميمها ومساعد رقمي للاستفسارات','يُنهي طلبه بنفسه دون تدخل موظف','مستفيد ينجزون معاملاتهم ذاتيًا بحلول 2035'],
 ['نورة','مديرة خدمة، جهة مرتبطة حديثًا','نقل خدمات جهتها إلى المنصة الموحدة دون توقف العمل','حزمة ربط جاهزة وفريق مساندة ميداني','تعمل خدمات جهتها عبر المنصة الموحدة','جهة مرتبطة بالمنصة الموحدة بحلول 2035'],
 ['عمر','مطوّر أنظمة، جهة شريكة','ربط نظام جهته بالخدمات وتبادل البيانات آليًا','دليل الواجهات وبيئة اختبار وفريق دعم','ينشر واجهة موثّقة تعمل في بيئة التشغيل','واجهة ربط بحلول 2035، نصفها على الأقل مفتوح للشركاء'],
 ['هند','مصممة خدمات، مختبر التجربة','اختبار الخدمات مع المستفيدين، ونشر ما تتعلمه، وتوجيه فرق التصميم','مختبر تجربة المستفيد وتعاون مع مراكز تصميم الخدمات','تُدرج خدمتها في قائمة أفضل 50 خدمة رقمية','خدمات في قائمة أفضل 50 خدمة رقمية بحلول 2035']];
S('الشخصيات',hd('04 · الطريق إلى المستهدفات','شخص واحد لكل محور: ماذا يحتاج وماذا يتغير له','الشخصيات والأسماء من نسج المثال.','l')+
`<div class="pz">${PZ.map((p,i)=>`<div class="g" data-e style="--c:${T[i].c}"><div class="tn2">${T[i].n}</div><div class="tp2">${AV(i)}<div><b>${p[0]}</b><span>${p[1]}</span></div></div>
<div class="sts">${[['الحاجة',p[2],'<path d="M12 3v3M12 18v3M3 12h3M18 12h3M6 6l2 2M16 16l2 2M18 6l-2 2M8 16l-2 2"/>'],['الحل الرقمي',p[3],'<path d="M2 9l10-5 10 5-10 5zM6 11.5V16c2 2 10 2 12 0v-4.5"/>'],['متى تُحتسب',p[4],'<path d="M5 12.5l4.5 4.5L19 7.5"/>']]
 .map((x,j)=>`<div class="st" style="--j:${j}"><i class="nd"><svg viewBox="0 0 24 24">${x[2]}</svg></i><div><b>${x[0]}</b><p>${x[1]}</p></div></div>`).join('')}</div>
<div class="ft"><b class="tint">${TV(T[i])}</b><span>${p[5]}</span></div></div>`).join('')}</div>
${sw('لكل محور طريقة خدمته: الجهات المرتبطة تحصل على حزمة ربط جاهزة لا على مشروع تقني جديد، ومطوّرو الأنظمة يحصلون على واجهات موثّقة وبيئة اختبار.','s8')}`);

/* 9 القرارات */
const DC=[['الموافقة على المحاور الخمسة','إطار واحد لقياس جاهزية الخدمات الرقمية، من الإتاحة إلى الخدمات النموذجية.'],
 ['تثبيت مستهدفات 2035','مستهدف واحد لكل محور، وثلاثة منها تتقدم على دول المقارنة.'],
 ['توحيد طريقة القياس','من سجلات الأنظمة مباشرة، وعلى لوحة قياس واحدة.'],
 ['إطلاق برنامج ربط الجهات في 2033','']];
S('القرارات المطلوبة',hd('القرارات المطلوبة','أربعة قرارات لبلوغ مستهدفات <em>2035</em>','المحاور والمستهدفات أمثلة توضيحية، وطريقة قياس واحدة تجمعها.')+
`<div class="dc">${DC.map((d,i)=>`<div class="g ${i===3?'open':''}" data-e="pop"><span class="n num">0${i+1}</span><h3>${d[0]}</h3>${d[1]?`<p>${d[1]}</p>`:''}</div>`).join('')}</div>
<div class="note" data-e style="top:700px">جاهزية الخدمات الرقمية: مقارنة مرجعية (مثال توضيحي) · اسم الجهة · بيانات افتراضية للتوضيح</div>`);

/* 10 المراجع (أسماء افتراضية؛ ضع أسماء مصادرك كما وردت) */
const RF=['Sample source 01 · Digital services index (illustrative)','Sample source 02 · Integration registry (illustrative)','Sample source 03 · Top 50 digital services list (illustrative)','Sample source 04 · Beneficiary register (illustrative)','Sample source 05 · Organisation weekly report (illustrative)','Sample source 06 · Service catalogue (illustrative)','Sample source 07 · National plan summary (illustrative)','Sample source 08 · Statistics bulletin (illustrative)','Sample source 09 · Annual report (illustrative)','Sample source 10 · Strategy document (illustrative)','Sample source 11 · Press release (illustrative)','Sample source 12 · Beneficiary survey (illustrative)','Sample source 13 · Programme page (illustrative)','Sample source 14 · Research note (illustrative)','Sample source 15 · Digital services index (illustrative)','Sample source 16 · Integration registry (illustrative)','Sample source 17 · Top 50 digital services list (illustrative)','Sample source 18 · Beneficiary register (illustrative)','Sample source 19 · Organisation weekly report (illustrative)','Sample source 20 · Service catalogue (illustrative)','Sample source 21 · National plan summary (illustrative)','Sample source 22 · Statistics bulletin (illustrative)','Sample source 23 · Annual report (illustrative)','Sample source 24 · Strategy document (illustrative)','Sample source 25 · Press release (illustrative)','Sample source 26 · Beneficiary survey (illustrative)','Sample source 27 · Programme page (illustrative)','Sample source 28 · Research note (illustrative)','Sample source 29 · Digital services index (illustrative)','Sample source 30 · Integration registry (illustrative)','Sample source 31 · Top 50 digital services list (illustrative)','Sample source 32 · Beneficiary register (illustrative)','Sample source 33 · Organisation weekly report (illustrative)','Sample source 34 · Service catalogue (illustrative)','Sample source 35 · National plan summary (illustrative)','Sample source 36 · Statistics bulletin (illustrative)','Sample source 37 · Annual report (illustrative)','Sample source 38 · Strategy document (illustrative)','Sample source 39 · Press release (illustrative)','Sample source 40 · Beneficiary survey (illustrative)','Sample source 41 · Programme page (illustrative)'];
S('المراجع',hd('05 · المراجع','المراجع')+`<div class="rf" data-e="fade">${RF.map((r,i)=>`<div style="--j:${i}"><b>[${i+1}]</b><span>${r}</span></div>`).join('')}</div>`);

/* مخرج المشاهد */
const XS=[1382,1091,800,509,218];
const DIR=[
 {logo:'hero',sec:'hidden',fx:{type:'globe',amb:.32}},
 {logo:'dock',sec:'dock',tr:'iris',fx:{type:'cols',a:.22,w:70,amb:.16}},
 {logo:'dock',sec:'dock',tr:'scan',fx:{type:'field',amb:.2}},
 {logo:'dock',sec:'dock',tr:'tilt',fx:{type:'wave',amb:.14}},
 {logo:'dock',sec:'dock',tr:'blades',fx:{type:'field',amb:.18}},
 {logo:'dock',sec:'dock',tr:'iris',lamps:1,fx:{type:'field',amb:.2}},
 {logo:'dock',sec:'dock',tr:'dolly',lamps:1,fx:{type:'wave',amb:.14}},
 {logo:'dock',sec:'dock',tr:'blades',lamps:1,fx:{type:'field',amb:.18}},
 {logo:'dock',sec:'dock',tr:'dolly',lamps:1,fx:{type:'wave',amb:.16}},
 {logo:'dock',sec:'dock',tr:'scan',lamps:1,fx:{type:'field',amb:.18}}];
