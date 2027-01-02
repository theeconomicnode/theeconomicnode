// The research map: every study is a dot on one ring, grouped by theme (research director, December 28, 2026: layout "A, the ring
// that opens"). While the names fit (FIT studies) they stand beside the dots; above that the ring shows dots and theme
// names, and a theme opens into a named view. DATA comes from tools/explorer.py.
const FIT=26,$=i=>document.getElementById(i),E=s=>String(s??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
// every word on the map comes from DATA.t (tools/explorer.py, UI), so a translated page only carries other data
const T=DATA.t,put=(t,n)=>t.replace('{n}',n),nst=n=>n==1?T.one:put(T.many,n),phone=()=>matchMedia('(max-width:900px)').matches;
const S=DATA.studies.map(s=>({...s,q:DATA.themes.indexOf(s.theme),l:[]})),by=Object.fromEntries(S.map(s=>[s.id,s]));
DATA.links.forEach(l=>{by[l.a].l.push(l);by[l.b].l.push(l)});
const TH=[];S.forEach(s=>{let t=TH.find(t=>t.n==s.idea);if(!t)TH.push(t={n:s.idea,q:s.q,s:[]});t.s.push(s)});
TH.sort((a,b)=>a.q-b.q||b.s.length-a.s.length||a.n.localeCompare(b.n));
const tb=Object.fromEntries(TH.map(t=>[t.n,t])),ALL=TH.flatMap(t=>t.s),small=S.length<=FIT;
// one line per linked pair; solid if any of its links is stated
const U=Object.values(DATA.links.reduce((m,l)=>{const k=[l.a,l.b].sort().join('|');if(!m[k]||l.kind=='stated')m[k]=l;return m},{}));
const oth=(l,id)=>l.a==id?l.b:l.a,nb=s=>[...new Set(s.l.map(l=>oth(l,s.id)))].map(i=>by[i]),col=q=>`var(--c${q})`;
const svg=$('g'),P=$('panel'),C=$('bc'),tip=$('tip'),hits=$('hits');
let th=null,sel=null;const all=put(T.all,S.length);
// Chinese and Japanese have no spaces: break between words there, never before closing punctuation, and count a character as two (Korean has spaces, but wide letters)
const CJK=/[\u3000-\u30ff\u3400-\u9fff\uff00-\uffef]/,wide=t=>[...t].reduce((n,c)=>n+(CJK.test(c)?1.9:c>='가'&&c<='힣'?1.7:1),0);
function parts(t){if(!CJK.test(t))return t.split(/(?<= )/);const L=document.documentElement.lang,o=[];
 (Intl.Segmenter?[...new Intl.Segmenter(L,{granularity:'word'}).segment(t)].map(x=>x.segment):[...t]).forEach(w=>{const p=o[o.length-1];if(p!=null&&(/^[\s、。，．：；？！」』）】〉》・ー,.:;?!)%]/.test(w)||/[「『（【〈《($]$/.test(p)))o[o.length-1]+=w;else o.push(w)});return o}
function wrap(t,m,max){const R=[];let c='';parts(t).forEach(w=>{if(c&&wide((c+w).trimEnd())>m){R.push(c.trim());c=w}else c+=w});R.push(c.trim());if(max&&R.length>max){R.length=max;R[max-1]=R[max-1].replace(/[\s\p{P}]+$/u,'')+'…'}return R}
const txt=(L,x,y,anc,cls)=>L.map((w,i)=>`<text class="${cls||''}" x="${x.toFixed(1)}" y="${(y+15*i).toFixed(1)}" text-anchor="${anc}">${E(w)}</text>`).join('');
const dot=(s,x,y,r,hit,extra,cls)=>`<g class="n ${cls||''}" data-id="${E(s.id)}" tabindex="0" role="button" aria-label="${E(s.title)}"${s.id==sel?' aria-pressed="true"':''}><circle cx="${x}" cy="${y}" r="${hit}" fill="transparent"/><circle class="d" cx="${x}" cy="${y}" r="${r}" style="fill:${col(s.q)}"/>${extra||''}</g>`;
const curve=(a,b,cx,cy,k,cls,st)=>`<path class="l ${cls}" style="${st||''}" d="M${a.x},${a.y} Q${(a.x+b.x)/2*(1-k)+cx*k},${(a.y+b.y)/2*(1-k)+cy*k} ${b.x},${b.y}"/>`;
const near=()=>sel?new Set([sel,...nb(by[sel]).map(s=>s.id)]):null;
// two evenly spaced columns that follow an oval, clockwise from the top, so names never overlap
function oval(L,W,H){const n=L.length,ph=phone(),cx=W/2,rx=ph?W*.37:Math.min(W/2-158,205),ry=H/2-(ph?30:44),R=Math.ceil(n/2),pos={};
 L.forEach((s,i)=>{const right=i<R,m=right?R:n-R,k=right?i:n-1-i,v=(m==1?0:-1+2*k/(m-1))*.94;pos[s.id]={x:cx+(right?1:-1)*rx*Math.sqrt(1-v*v*.86),y:H/2+v*ry,right,gap:m>1?2*ry*.94/(m-1):200}});return pos}
function named(L,pos,W,H,dim){const hot=near(),ph=phone();let h='';
 U.forEach(l=>{const a=pos[l.a],b=pos[l.b];if(a&&b)h+=curve(a,b,W/2,H/2,.5,(l.kind=='open'?'open ':'')+(sel?(l.a==sel||l.b==sel?'on':'dim'):dim&&(dim(l.a)&&dim(l.b))?'dim':'big'))});
 L.forEach(s=>{const p=pos[s.id],T=ph?[]:wrap(s.title,21,Math.max(1,Math.min(6,Math.floor(p.gap/15.5)))),off=hot?!hot.has(s.id):dim&&dim(s.id);
  h+=dot(s,p.x,p.y,ph?8:9,ph?18:20,txt(T,p.x+(p.right?17:-17),p.y+4-7.5*(T.length-1),p.right?'start':'end'),s.id==sel?'on':off?'dim':'')});return h}
// a theme's studies in link order, so linked ones sit together
function chain(L){const o=[],left=new Set(L);let c=L.slice().sort((a,b)=>nb(b).length-nb(a).length)[0];while(left.size){o.push(c);left.delete(c);c=nb(c).find(s=>left.has(s))||[...left][0]}return o}
// a theme too big for readable names: the map keeps its most linked studies (and the chosen one), the panel lists them all
const shown=L=>L.length<=FIT?L:L.slice().sort((a,b)=>(b.id==sel)-(a.id==sel)||nb(b).length-nb(a).length).slice(0,FIT);
function ringNamed(W,H){const pos=oval(ALL,W,H);let h='';
 TH.forEach(t=>{const p=t.s.map(s=>pos[s.id]);h+=`<path class="band${th&&th!=t.n?' dim':''}" data-t="${E(t.n)}" style="stroke:${col(t.q)}" d="M${p.map(a=>a.x+','+a.y).join(' L')}${p.length==1?` l.01,0`:''}"/>`});
 return h+named(ALL,pos,W,H,th&&(id=>by[id].idea!=th))}
function ringDots(W,H){const ph=phone(),cx=W/2,cy=H/2,r=ph?Math.min(W,H)/2-34:Math.min(W/2-140,H/2-62),gap=Math.min(.045,1.5/TH.length),tot=2*Math.PI-gap*TH.length,pos={},hot=near();let a=-Math.PI/2,h='',arcs='';
 TH.forEach(t=>{const w=tot*t.s.length/S.length,a0=a+gap/2,a1=a0+w,pt=q=>`${cx+(r+14)*Math.cos(q)},${cy+(r+14)*Math.sin(q)}`,m=(a0+a1)/2,c=Math.cos(m),L=wrap(t.n,15),k=r+27,anc=Math.abs(c)<.18?'middle':c>0?'start':'end',y=cy+k*Math.sin(m)+11-15*(L.length+1)*(1-Math.sin(m))/2;
  t.s.forEach((s,i)=>{const q=a0+w*(i+.5)/t.s.length;pos[s.id]={x:cx+r*Math.cos(q),y:cy+r*Math.sin(q)}});
  arcs+=`<g class="arc" data-t="${E(t.n)}" tabindex="0" role="button" aria-label="${E(t.n)}, ${nst(t.s.length)}"><path d="M${pt(a0)} A${r+14},${r+14} 0 ${w>Math.PI?1:0} 1 ${pt(a1)}" fill="none" style="stroke:${col(t.q)}" stroke-width="${ph?14:9}"/>${ph?'':txt(L,cx+k*c,y,anc,'t')+txt([nst(t.s.length)],cx+k*c,y+15*L.length,anc,'c')}</g>`;a=a1+gap/2});
 [...U].sort((x,y)=>(x.a==sel||x.b==sel)-(y.a==sel||y.b==sel)).forEach(l=>{const on=l.a==sel||l.b==sel;h+=curve(pos[l.a],pos[l.b],cx,cy,.72,(l.kind=='open'?'open ':'')+(on?'on':sel?'dim':''),on||sel?'':`stroke:${col(by[l.a].q)};opacity:.32`)});
 return h+arcs+ALL.map(s=>dot(s,pos[s.id].x,pos[s.id].y,s.id==sel?6:ph?2.6:3.6,ph?5:6,'',s.id==sel?'on':hot&&!hot.has(s.id)?'dim':'')).join('')}
function draw(){const W=svg.clientWidth,H=svg.clientHeight;if(!W)return;svg.setAttribute('viewBox',`0 0 ${W} ${H}`);
 if(small)svg.innerHTML=ringNamed(W,H);else if(th){const L=chain(shown(tb[th].s));svg.innerHTML=named(L,oval(L,W,H),W,H)}else svg.innerHTML=ringDots(W,H)}
const item=(at,q,name,n)=>`<li><button ${at}><i class="dot d${q}"></i><span>${E(name)}</span>${n?`<b>${n}</b>`:''}</button></li>`;
const list=L=>`<ul class="all">${L.map(s=>item(`data-id="${E(s.id)}"`,s.q,s.title)).join('')}</ul>`;
const themes=()=>`<h3>${E(T.themes)}</h3><ul class="all">${TH.map(t=>item(`data-t="${E(t.n)}"`,t.q,t.n,nst(t.s.length))).join('')}</ul>`;
function study(s){const sec=(k,h)=>{const x=s.l.filter(l=>l.kind==k);return x.length?`<h3><span class="ln${k=='open'?' dash':''}"></span>${h}</h3>`+x.map(l=>{const o=by[oth(l,s.id)];return `<div class="why"><button class="lk" data-id="${E(o.id)}">${E(o.title)}</button><p>${k=='stated'&&l.b==s.id?`<b>${E(T.from)}</b> `:''}${E(l.text)}</p></div>`}).join(''):''};
 return `<p class="th"><i class="dot d${s.q}"></i><button class="lk" data-t="${E(s.idea)}">${E(s.idea)}</button></p><h2>${E(s.title)}</h2><p class="fs">${E(s.finding)}</p><p><a href="${E(s.url)}"${s.en?' hreflang="en"':''}>${E(T.read)}${s.page_title!=s.title?`: ${E(s.page_title)}`:''}</a>${s.en?` <span class="muted">${E(T.en)}</span>`:''}</p>${sec('stated',E(T.links))}${sec('open',E(T.open))}${s.l.length?'':`<p class="muted">${E(T.none)}</p>`}`}
function show(){draw();const s=sel&&by[sel];
 P.innerHTML=s?study(s):th?`<h2>${E(th)}</h2><p class="muted">${nst(tb[th].s.length)}${T.stop}${!small&&tb[th].s.length>FIT?E(put(T.most,FIT))+' ':''}${E(T.tap)}</p>${list(tb[th].s)}`:`<h2>${nst(S.length)}</h2><p class="muted">${E(T.intro)}</p>${themes()}`;
 P.scrollTop=0;C.innerHTML=th||sel?`<button class="lk" data-home>${E(all)}</button><span>›</span>${th&&sel?`<button class="lk" data-t="${E(th)}">${E(th)}</button>`:`<b>${E(th||by[sel].idea)}</b>`}`+(phone()&&sel?`<b class="pick">${E(by[sel].title)}</b>`:''):`<b>${E(all)}</b>`}
function go(id,list){if(sel==id&&!list)sel=null;else{sel=id;if(th)th=by[id].idea}show();
 if(phone()&&list)document.querySelector('.rx .stage').scrollIntoView({block:'start'})}
document.querySelector('.rx').addEventListener('click',e=>{const b=e.target.closest('[data-id],[data-t],[data-home]');
 if(!b){if(e.target==svg&&(sel||small&&th)){if(!sel)th=null;sel=null;show()}return}
 hits.hidden=true;if('home' in b.dataset){sel=th=null;show()}else if(b.dataset.t){th=b.dataset.t;sel=null;show()}else if(!small&&!th&&phone()&&svg.contains(b)){th=by[b.dataset.id].idea;show()}   // dots too close for a finger: open the theme
 else go(b.dataset.id,!svg.contains(b))});
svg.addEventListener('keydown',e=>{const b=e.target.closest('[data-id],[data-t]');if(b&&(e.key=='Enter'||e.key==' ')){e.preventDefault();const {id,t}=b.dataset;b.dispatchEvent(new MouseEvent('click',{bubbles:true}));
 const f=[...svg.querySelectorAll('[tabindex]')];(f.find(x=>id&&x.dataset.id==id||t&&x.dataset.t==t)||f[0])?.focus()}});
svg.addEventListener('pointermove',e=>{const b=e.pointerType!='touch'&&e.target.closest('[data-id]');if(!b||(small||th)&&!phone()){tip.hidden=true;return}const r=svg.parentNode.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;tip.hidden=false;tip.textContent=by[b.dataset.id].title;tip.style.left=Math.min(x+14,r.width-240)+'px';tip.style.top=y+16+'px'});
svg.addEventListener('pointerleave',()=>tip.hidden=true);
$('q').addEventListener('input',e=>{const v=e.target.value.trim().toLowerCase(),H=v?S.filter(s=>(s.title+' '+s.page_title+' '+s.idea).toLowerCase().includes(v)).slice(0,8):[];hits.hidden=!v;hits.innerHTML=H.map(s=>`<li><button data-id="${E(s.id)}">${E(s.title)}<small>${E(s.idea)}</small></button></li>`).join('')||`<li><button disabled>${E(T.nomatch)}</button></li>`});
document.addEventListener('click',e=>{if(!e.target.closest('.find'))hits.hidden=true});
let rw=0;new ResizeObserver(()=>{if(svg.clientWidth!=rw){rw=svg.clientWidth;show()}}).observe(svg);show();
