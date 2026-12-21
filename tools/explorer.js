const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const nst=n=>n+(n==1?' study':' studies');
const cap=s=>s.charAt(0).toUpperCase()+s.slice(1);
let seed=11;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
// ---------- the tree: big questions > themes > studies, all from published studies (tools/explorer.py)
const T={};const add=n=>(T[n.id]=n,n);
const root=add({id:'root',type:'root',name:'All research',kids:[]});
DATA.themes.forEach((q,i)=>root.kids.push(add({id:'q'+i,type:'q',name:q,ci:i,parent:'root',kids:[],real:true}).id));
DATA.studies.forEach(s=>{const qi=DATA.themes.indexOf(s.theme),tn=cap(s.idea);const tid='t-'+tn;
 if(!T[tid]){add({id:tid,type:'t',name:tn,ci:qi,parent:'q'+qi,kids:[],real:true});T['q'+qi].kids.push(tid)}
 add({id:s.id,type:'s',name:s.title,ci:qi,parent:tid,real:true,s});T[tid].kids.push(s.id)});
root.kids=root.kids.filter(id=>T[id].kids.length);
const anc=(id,type)=>{let n=T[id];while(n&&n.type!=type)n=T[n.parent];return n};
// links: 'stated' = a relation a published study declares (solid); 'open' = a connection a study poses as an untested question (dotted)
const L=DATA.links.map(l=>({a:l.a,b:l.b,kind:l.kind,label:l.label,text:l.text,real:true}));
const count=id=>T[id].type=='s'?1:T[id].kids.reduce((a,k)=>a+count(k),0);
// ---------- state
let focus='root',sel=null,shown=20;
const svg=document.getElementById('g');
// map any study to its representative among the nodes on screen
function rep(sid,vis){let n=T[sid];while(n){if(vis.has(n.id))return n.id;n=T[n.parent]}return null}
function view(){
 const F=T[focus],vis=new Set(F.kids),E={},out={};
 L.forEach(l=>{const a=rep(l.a,vis),b=rep(l.b,vis);
  if(a&&b){if(a==b)return;const k=a<b?a+'|'+b:b+'|'+a;(E[k]=E[k]||{a,b,w:0,open:0,stated:0,ls:[]}).w++;E[k][l.kind]++;E[k].ls.push(l)}
  else if(a||b){const o=a?l.b:l.a;const tgt=F.type=='t'&&anc(o,'q').id==F.parent?anc(o,'t'):anc(o,'q');(out[tgt.id]=out[tgt.id]||{t:0,o:0,n:0});out[tgt.id][l.kind=='open'?'o':'t']++;out[tgt.id].n++}});
 return {nodes:F.kids.map(id=>T[id]),edges:Object.values(E),out};
}
// ---------- layout: circles with collision, pulled together by links
function layout(V,W,H){
 const N=V.nodes,lv=T[focus].type,phone=W<560;
 N.forEach(n=>n.rr=lv=='t'?(n.real?11:8):Math.sqrt(count(n.id)));
 if(lv!='t'){const area=N.reduce((a,n)=>a+Math.PI*n.rr*n.rr,0),k=Math.sqrt((phone?.24:.24)*W*H/area),mn=phone?Math.max(32,46-Math.max(0,N.length-6)*2.5):Math.max(44,56-Math.max(0,N.length-8)*2);N.forEach(n=>n.rr=Math.max(mn,n.rr*k))}
 else if(phone)N.forEach(n=>n.rr*=.9);
 const cx=W/2,cy=H/2+16;seed=7+focus.length;
 N.forEach((n,i)=>{const a=i/N.length*Math.PI*2;n.x=cx+Math.cos(a)*W*.25+rnd();n.y=cy+Math.sin(a)*H*.25+rnd()});
 const idx=Object.fromEntries(N.map((n,i)=>[n.id,i])),pad=lv=='t'?(phone?26:34):(phone?40:56);
 for(let k=0;k<360;k++){const al=1-k/360;
  V.edges.forEach(e=>{const a=N[idx[e.a]],b=N[idx[e.b]],dx=b.x-a.x,dy=b.y-a.y,d=Math.hypot(dx,dy)||1,f=.002*Math.min(e.w,6)*al*(d-(a.rr+b.rr+pad));a.x+=dx/d*f*d*.05;a.y+=dy/d*f*d*.05;b.x-=dx/d*f*d*.05;b.y-=dy/d*f*d*.05});
  N.forEach(n=>{n.x+=(cx-n.x)*.02*al;n.y+=(cy-n.y)*.02*al*(W/H)});
  if(lv=='t'){const k0=W*H/(N.length*(N.length>8?1.1:2.2));for(let i=0;i<N.length;i++)for(let j=i+1;j<N.length;j++){const a=N[i],b=N[j],dx=b.x-a.x,dy=b.y-a.y,d2=Math.max(dx*dx+dy*dy,100),f=k0/d2*al*.5,d=Math.sqrt(d2);a.x-=dx/d*f;a.y-=dy/d*f;b.x+=dx/d*f;b.y+=dy/d*f}}
  for(let i=0;i<N.length;i++)for(let j=i+1;j<N.length;j++){const a=N[i],b=N[j],dx=b.x-a.x,dy=b.y-a.y,d=Math.hypot(dx,dy)||.1,m=a.rr+b.rr+pad+(lv=='t'&&(a.real||b.real)?(phone?58:40):0);
   if(d<m){const s=(m-d)/2/d;a.x-=dx*s;a.y-=dy*s;b.x+=dx*s;b.y+=dy*s}}
  N.forEach(n=>{const mx=n.rr+(lv=='t'?6:4);n.x=Math.max(mx,Math.min(W-mx,n.x));n.y=Math.max(mx+60,Math.min(H-mx-(phone?(lv=='t'?150:104):(lv=='t'?60:24)),n.y))});}
}
function wrapT(t,max){const w=t.split(' '),R=[];let c='';w.forEach(x=>{if((c+' '+x).trim().length>max&&c){R.push(c);c=x}else c=(c+' '+x).trim()});R.push(c);return R}
// ---------- draw
let V=null,lastBox=null;
function draw(anim){
 const W=svg.clientWidth,H=svg.clientHeight;if(!W)return;svg.setAttribute('viewBox',`0 0 ${W} ${H}`);
 V=view();layout(V,W,H);const lv=T[focus].type,M=Object.fromEntries(V.nodes.map(n=>[n.id,n])),phone=W<560;
 const maxw=Math.max(...V.edges.map(e=>e.w),1);let h='';
 const keep=new Set([...V.edges].sort((x,y)=>y.w-x.w).slice(0,Math.max(10,V.nodes.length*2)));
 V.edges.forEach((e,i)=>{const a=M[e.a],b=M[e.b],sw=lv=='t'?2:1.5+7*Math.sqrt(e.w/maxw);
  const cls=lv=='t'?(e.stated?'':' open'):(e.stated>=e.open?'':' open');
  h+=`<path class="e${cls}${keep.has(e)?'':' faint'}" data-a="${e.a}" data-b="${e.b}" stroke-width="${sw}" d="M${a.x},${a.y} L${b.x},${b.y}"><title>${e.w} link${e.w>1?'s':''}</title></path>`});
 // labels: greedy, highest priority first, skip any that would collide
 const boxes=[];const free=(x0,y0,x1,y1)=>x0>2&&x1<W-2&&y0>2&&y1<H-26&&!boxes.some(b=>x0<b[2]&&x1>b[0]&&y0<b[3]&&y1>b[1])&&!V.nodes.some(n=>n.x+n.rr>x0&&n.x-n.rr<x1&&n.y+n.rr>y0&&n.y-n.rr<y1&&!(lv!='t'));
 const nb=new Set(sel?L.filter(l=>l.a==sel||l.b==sel).flatMap(l=>[l.a,l.b]):[]);
 const order=[...V.nodes].sort((a,b)=>(b.id==sel)-(a.id==sel)||nb.has(b.id)-nb.has(a.id)||(b.real?1:0)-(a.real?1:0)||b.rr-a.rr);
 const lab={};
 order.forEach(n=>{const max=lv=='t'?(phone?16:20):(phone?14:18),Ls=wrapT(n.name,max),lw=Math.max(...Ls.map(l=>l.length))*6.9,lh=Ls.length*15;
  if(lv!='t'){lab[n.id]={inside:true,Ls:wrapT(n.name,phone?11:15)};return}
  const rr=n.id==sel?n.rr*1.7+8:n.rr,y0=n.y+rr+4,y1=n.y-rr-4-lh;if(free(n.x-lw/2,y0,n.x+lw/2,y0+lh)||n.id==sel){boxes.push([n.x-lw/2,y0,n.x+lw/2,y0+lh]);lab[n.id]={Ls,y:y0+12}}else if(free(n.x-lw/2,y1,n.x+lw/2,y1+lh)){boxes.push([n.x-lw/2,y1,n.x+lw/2,y1+lh]);lab[n.id]={Ls,y:y1+12}}else{const xs=n.x+rr+6+lw/2,ym=n.y-lh/2;if(free(xs-lw/2,ym,xs+lw/2,ym+lh)){boxes.push([xs-lw/2,ym,xs+lw/2,ym+lh]);lab[n.id]={Ls,y:ym+12,x:xs}}else{const xl=n.x-rr-6-lw/2;if(free(xl-lw/2,ym,xl+lw/2,ym+lh)){boxes.push([xl-lw/2,ym,xl+lw/2,ym+lh]);lab[n.id]={Ls,y:ym+12,x:xl}}}}});
 V.nodes.forEach(n=>{const c=`var(--c${n.ci})`,lb=lab[n.id];
  if(lv!='t'){h+=`<g class="n c" tabindex="0" role="button" data-n="${n.id}" aria-label="${esc(n.name)}, ${nst(count(n.id))}. Open"><circle class="base" cx="${n.x}" cy="${n.y}" r="${n.rr}"/><circle cx="${n.x}" cy="${n.y}" r="${n.rr}" fill="${c}" stroke="${c}"/>`;
   if(lb&&lb.inside){const y0=n.y-(lb.Ls.length*15)/2+6;h+=lb.Ls.map((l,k)=>`<text class="ct" x="${n.x}" y="${y0+k*15}" text-anchor="middle">${esc(l)}</text>`).join('')+`<text class="cn" x="${n.x}" y="${y0+lb.Ls.length*15+2}" text-anchor="middle">${nst(count(n.id))}</text>`}
   else if(lb)h+=lb.Ls.map((l,k)=>`<text class="ct" x="${n.x}" y="${lb.y+k*15}" text-anchor="middle">${esc(l)}${k==lb.Ls.length-1?` (${count(n.id)})`:''}</text>`).join('');
   h+='</g>'}
  else{h+=`<g class="n s${n.real?'':' smp'}${n.id==sel?' on':''}" tabindex="0" role="button" data-n="${n.id}" aria-label="${esc(n.name)}"><circle class="hit" cx="${n.x}" cy="${n.y}" r="22"/>${n.id==sel?`<circle class="halo" cx="${n.x}" cy="${n.y}" r="${n.rr*1.7+6}"/>`:''}<circle class="dotc" cx="${n.x}" cy="${n.y}" r="${n.id==sel?n.rr*1.7:n.rr}" fill="${c}"/>`+
   (lb?lb.Ls.map((l,k)=>`<text x="${lb.x??n.x}" y="${lb.y+k*15}" text-anchor="middle">${esc(l)}</text>`).join(''):'')+`<title>${esc(n.name)}</title></g>`}});
 svg.innerHTML=`<g class="v${anim=='in'?' fade':''}">${h}</g>`;
 const g=svg.firstChild;
 if(anim=='in'&&lastBox){const {x,y,r}=lastBox,s=Math.max(.6,(r*2)/Math.min(W,H));g.style.transform=`translate(${x}px,${y}px) scale(${s}) translate(${-W/2}px,${-H/2}px)`;
  g.getBoundingClientRect();requestAnimationFrame(()=>{g.classList.remove('fade');g.style.transform=''})}
 else if(anim=='in')requestAnimationFrame(()=>g.classList.remove('fade'));
 svg.querySelectorAll('.n').forEach(el=>{const go=()=>tap(el.dataset.n);el.addEventListener('click',go);el.addEventListener('keydown',ev=>{if(ev.key=='Enter'||ev.key==' '){ev.preventDefault();go()}})});
 paint();
}
function paint(){
 if(!sel||T[focus].type!='t')return;
 const near=new Set([sel]);L.forEach(l=>{if(l.a==sel)near.add(l.b);if(l.b==sel)near.add(l.a)});
 svg.querySelectorAll('.n').forEach(el=>{el.classList.toggle('dim',!near.has(el.dataset.n));el.classList.toggle('near',near.has(el.dataset.n)&&el.dataset.n!=sel)});
 svg.querySelectorAll('.e').forEach(el=>{const on=el.dataset.a==sel||el.dataset.b==sel;el.classList.toggle('hi',on);el.classList.toggle('dim',!on)});
}
// ---------- navigation
function zoomTo(id,from){ // from: circle on screen to grow out of
 const g=svg.firstChild,W=svg.clientWidth,H=svg.clientHeight;
 const go=()=>{focus=id;shown=20;lastBox=from?{x:from.x,y:from.y,r:from.rr}:null;draw('in');side()};
 if(from&&g&&!matchMedia('(prefers-reduced-motion:reduce)').matches){const s=Math.min(2.2,Math.min(W,H)/(from.rr*2)*.9);
  g.style.transform=`translate(${W/2}px,${H/2}px) scale(${s}) translate(${-from.x}px,${-from.y}px)`;g.style.opacity='0';setTimeout(go,260)}
 else go();
}
function tap(id){const n=T[id];if(n.type=='s'){sel=sel==id?null:id;draw();side()}else{sel=null;zoomTo(id,V.nodes.find(x=>x.id==id))}}
function jump(sid){const t=T[sid].parent;sel=sid;if(focus!=t){focus=t;shown=20;lastBox=null;draw('in')}else draw();side();
 if(matchMedia('(max-width:900px)').matches)document.querySelector('.stage').scrollIntoView({behavior:'smooth',block:'start'})}
function up(id){sel=null;focus=id;shown=20;lastBox=null;draw('in');side()}
// ---------- side: breadcrumb, details, links leaving the view, list
function quick(){const q=document.getElementById('quick');if(!q)return;if(!sel||!matchMedia('(max-width:900px)').matches){q.hidden=true;return}const s=T[sel],lk=L.filter(l=>l.a==sel||l.b==sel),te=lk.filter(l=>l.kind!='open').length,op=lk.length-te;
 q.hidden=false;q.innerHTML=`<span class="dot d${s.ci}"></span><div><b>${esc(s.name)}</b><span class="muted small">${te} stated link${te==1?'':'s'} · ${op} possible</span></div><button class="qk" type="button">Details ↓</button>`;
 q.querySelector('.qk').onclick=()=>document.getElementById('panel').scrollIntoView({behavior:'smooth',block:'start'})}
function side(){quick();
 const path=[];let n=T[focus];while(n){path.unshift(n);n=T[n.parent]}
 document.querySelector('.stage').classList.toggle('root',focus=='root');
 document.getElementById('bc').innerHTML=(path.length>1?`<button class="back" data-up="${path[path.length-2].id}" aria-label="Back to ${esc(path[path.length-2].name)}">←</button>`:'<button class="back" disabled aria-label="Back (you are at the top)">←</button>')+
  (matchMedia('(max-width:600px)').matches&&path.length>2?[{...path[0],name:'…',short:1},...path.slice(-1)]:path).map((p,i,P)=>i==P.length-1?`<b>${esc(p.name)}</b>`:`<button data-up="${p.id}"${p.short?' aria-label="All research"':''}>${esc(p.name)}</button><span class="sep">›</span>`).join('')+`<span class="lvl">${({root:'Overview',q:'Big question',t:'Theme'})[T[focus].type]}</span>`;
 const F=T[focus],P=document.getElementById('panel');
 if(sel){const s=T[sel],lk=L.filter(l=>l.a==sel||l.b==sel);
  P.innerHTML=`<div class="th"><span class="dot d${s.ci}"></span>${esc(T['q'+s.ci].name)} › ${esc(T[s.parent].name)}</div><h2><a href="${s.s.url}">${esc(s.name)}</a></h2>`+
   `<p class="fs">${esc(s.s.finding)}</p>`+
   (()=>{const row=l=>{const o=T[l.a==sel?l.b:l.a],away=o.parent!=s.parent;return `<li><button class="lk" data-j="${o.id}">${esc(o.name)}</button>${away?` <span class="muted small">in ${esc(T[o.parent].name)}</span>`:''}${l.kind=='open'?'':`<br><span class="muted small">${esc(l.label||'Stated link')}</span>`}</li>`};
    const te=lk.filter(l=>l.kind!='open'),op=lk.filter(l=>l.kind=='open');
    if(!lk.length)return '<h3>No stated links or possible connections yet</h3>';
    return (te.length?`<h3 class="lt"><span class="ln"></span>Links stated in published studies (${te.length})</h3><ul class="lt-t">${te.map(row).join('')}</ul>`:'<h3 class="lt"><span class="ln"></span>No stated links yet</h3>')+
     (op.length?`<h3 class="lt"><span class="ln dash"></span>Possible connections, untested (${op.length})</h3><p class="muted small">Questions for future studies, not findings.</p><ul class="lt-o">${op.map(row).join('')}</ul>`:'')})()}
 else P.innerHTML=F.type=='root'?`<h2>All research</h2><p class="muted">${nst(count('root'))} under ${F.kids.length} big questions. Bigger circles hold more studies; thicker lines mean more links between them.</p>`:
  `<div class="th"><span class="dot d${F.ci}"></span>${F.type=='t'?esc(T[F.parent].name):'Big question'}</div><h2>${esc(F.name)}</h2><p class="muted">${nst(count(focus))}${F.type=='q'?` in ${F.kids.length} themes. Tap a theme to see its studies.`:'. Tap a circle or a name below to see how a study links.'}</p>`;
 const O=V?V.out:{},ks=Object.keys(O).sort((a,b)=>O[b].n-O[a].n);
 document.getElementById('out').innerHTML=ks.length?'<p>Links that lead out of here</p>'+ks.slice(0,6).map(k=>`<button class="ob" data-go="${k}"><span class="dot d${T[k].ci}"></span>${esc(T[k].name)} <span class="oc">${O[k].t?`<b>${O[k].t}</b> stated`:''}${O[k].t&&O[k].o?' · ':''}${O[k].o?`${O[k].o} possible`:''}</span></button>`).join(''):'';
 const kids=F.kids.map(id=>T[id]).sort((a,b)=>(b.real?1:0)-(a.real?1:0)||(F.type=='t'?0:count(b.id)-count(a.id)));
 document.getElementById('lh').textContent=F.type=='t'?`Studies in this theme (${kids.length})`:F.type=='q'?`Themes (${kids.length})`:`Big questions (${kids.length})`;
 document.getElementById('items').innerHTML=kids.slice(0,shown).map(k=>`<li><button data-i="${k.id}"${k.id==sel?' aria-current="true"':''}><span class="dot d${k.ci}"></span><span>${esc(k.name)}</span><span class="cnt">${k.type=='s'?(()=>{const m=L.filter(l=>l.a==k.id||l.b==k.id),t=m.filter(l=>l.kind!='open').length,o=m.length-t;return `${t} stated · ${o} possible`})():nst(count(k.id))}</span></button></li>`).join('');
 const mb=document.getElementById('moreb');mb.hidden=kids.length<=shown;mb.textContent=`Show ${Math.min(20,kids.length-shown)} more`;
}
document.getElementById('moreb').addEventListener('click',()=>{shown+=20;side()});
document.getElementById('bc').addEventListener('click',e=>{const b=e.target.closest('[data-up]');if(b)up(b.dataset.up)});
document.getElementById('side').addEventListener('click',e=>{const j=e.target.closest('[data-j]');if(j)return jump(j.dataset.j);
 const i=e.target.closest('[data-i]');if(i)return tap(i.dataset.i);const g=e.target.closest('[data-go]');if(g)return up(g.dataset.go)});
// ---------- search across all studies, themes and questions
const q=document.getElementById('q'),hits=document.getElementById('hits');
q.addEventListener('input',()=>{const s=q.value.trim().toLowerCase();if(!s){hits.hidden=true;return}
 const r=Object.values(T).filter(n=>n.type!='root'&&n.name.toLowerCase().includes(s)).sort((a,b)=>(b.real?1:0)-(a.real?1:0)).slice(0,8);
 hits.innerHTML=r.length?r.map(n=>`<li><button data-h="${n.id}">${esc(n.name)}<small>${n.type=='s'?esc(T[n.parent].name):n.type=='t'?'Theme · '+esc(T[n.parent].name):'Big question'}</small></button></li>`).join(''):'<li><button disabled>No match</button></li>';hits.hidden=false});
hits.addEventListener('click',e=>{const b=e.target.closest('[data-h]');if(!b)return;const n=T[b.dataset.h];hits.hidden=true;q.value='';n.type=='s'?jump(n.id):up(n.id)});
document.addEventListener('click',e=>{if(!e.target.closest('.find'))hits.hidden=true});
side();
const ro=new ResizeObserver(()=>{draw();side()});ro.observe(svg);
