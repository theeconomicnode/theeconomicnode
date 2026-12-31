const D=window.DUSTX_DATA;
const S=[["taproot","Taproot, all coins",57.5,"The newest type in use. The control case."],["shrincs_stateful_548B","SHRINCS (first signature, lightest)",193,"SHRINCS, first signature, if a wallet keeps its signing state."],["falcon512","Falcon-512 (mid)",435.25,"Falcon-512."],["mldsa44","ML-DSA-44 (large)",977.5,"ML-DSA-44."],["shrincs_stateless_5777B","SHRINCS (no saved state)",1499.75,"SHRINCS without kept state."],["slhdsa128s","SLH-DSA-128s",2015.5,"SLH-DSA-128s."],["slhdsa128f","SLH-DSA-128f",4323.5,"SLH-DSA-128f."]];
const CUR={p2tr:57.5,p2wpkh:68,p2sh:91,p2wsh:104.5,p2pk:114,p2pkh:148},OTH=148;
const N=D.N,V=D.V;let sel=1;
const fb=(lo,hi,t)=>hi<=0?(t>0?1:0):t<=lo?0:t>=hi?1:(Math.log(t)-Math.log(lo))/(Math.log(hi)-Math.log(lo));
function share(vbOf,fee){let n=0,v=0;for(const r of D.rows){const t=vbOf(r[0])*fee,f=fb(r[1],r[2],t);n+=r[3]*f;v+=f===0?0:f===1?r[4]:(r[2]>r[1]?r[4]*(t-r[1])/(r[2]-r[1]):0)}return[n/N*100,v/V*100]}
const fmt=(x,d=2)=>x<0.001&&x>0?x.toExponential(1):x.toFixed(x>=10?1:d);
const feeOf=s=>Math.round(Math.pow(200,s/1000)*10)/10;
function pct(x){return x>=10?x.toFixed(1):x>=1?x.toFixed(2):x.toFixed(2)}
function supplyTxt(x){return x<0.0001?'under 0.0001%':x.toFixed(x<0.01?4:3)+'%'}
function render(){
 const fee=parseFloat(fn.value)>0?Math.min(200,Math.max(1,parseFloat(fn.value))):feeOf(+fe.value);document.getElementById('feeV').textContent=fee;
 const sc=S[sel],vb=sc[2];
 fe.setAttribute('aria-valuetext',fee+' satoshis per virtual byte');const [c,v]=share(()=>vb,fee),[c0,v0]=share(t=>CUR[t]||OTH,fee);
 document.getElementById('big').textContent=pct(c)+'%';
  const thr=Math.round(vb*fee);
 document.getElementById('sentence').textContent=`of coins in the snapshot would cost at least their own value in extra fees to add to a transaction. Together they hold ${supplyTxt(v)} of all bitcoin.`;document.getElementById('assume').textContent=`At ${fee} sat/vB · ${sc[1]} · a hypothetical signature size, not today's rule.`;
 document.getElementById('today').textContent=pct(c0)+'%';
 document.getElementById('supply').textContent=supplyTxt(v);
 document.getElementById('line').textContent=`Extra fee to add one coin at this setting: about ${thr.toLocaleString('en-US')} sats. A coin counts when that fee is at least its value.`;
 document.getElementById('schemeNote').textContent=`${vb} virtual bytes per coin spent. ${sc[3]}`;
 document.querySelectorAll('#schemes button').forEach((b,i)=>{b.setAttribute('aria-pressed',i===sel);b.textContent=(i===sel?'✓ ':'')+S[i][1]});
 chart(fee,vb,c);bars(fee);
}
function live(){document.getElementById('live').textContent=document.getElementById('big').textContent+' '+document.getElementById('sentence').textContent}
function chart(fee,vb,c){const W=520,H=330,L=48,R=16,T=14,B=52,pts=[],base=[];
 for(let i=0;i<=40;i++){const f=Math.pow(200,i/40);pts.push([f,share(()=>vb,f)[0]]);base.push([f,share(t=>CUR[t]||OTH,f)[0]])}
 const x=f=>L+(Math.log(f)/Math.log(200))*(W-L-R),y=p=>T+(1-p/100)*(H-T-B);
 const path=a=>a.map((p,i)=>(i?'L':'M')+x(p[0]).toFixed(1)+' '+y(p[1]).toFixed(1)).join('');
 let g='';for(const p of[0,25,50,75,100])g+=`<line class="axis" x1="${L}" x2="${W-R}" y1="${y(p)}" y2="${y(p)}"/><text class="t" x="${L-6}" y="${y(p)+4}" text-anchor="end">${p}%</text>`;
 for(const f of[1,5,20,100,200])g+=`<text class="t" x="${x(f)}" y="${H-30}" text-anchor="middle">${f}</text>`;
 g+=`<text class="t" x="${(L+W-R)/2}" y="${H-6}" text-anchor="middle">fee price, satoshis per virtual byte (log scale)</text>`;
 g+=`<text class="t" x="${x(Math.pow(200,31/40))}" y="${y(base[31][1])+28}" text-anchor="middle">coins as they are now</text><text class="t" x="${W-R-4}" y="${y(pts[40][1])-12}" text-anchor="end" style="fill:#c2410c;font-weight:600">your pick</text>`;g+=`<path d="${path(base)}" fill="none" stroke="#707070" stroke-width="2.5" stroke-dasharray="6 4"/><path d="${path(pts)}" fill="none" stroke="#f47230" stroke-width="3"/><circle cx="${x(fee)}" cy="${y(c)}" r="6" fill="#f47230" stroke="#fff" stroke-width="2"/>`;
 document.getElementById('c1').innerHTML=g}
function bars(fee){let h='';for(let i=0;i<S.length;i++){const c=share(()=>S[i][2],fee)[0];h+=`<div style="display:grid;grid-template-columns:110px 1fr 56px;gap:8px;align-items:center;margin:6px 0;font-size:14.5px"><span>${S[i][1]}</span><span style="background:var(--soft);border-radius:4px;height:16px"><span style="display:block;height:16px;border-radius:4px;background:${i===sel?'#f47230':'#b9b9b9'};width:${c}%"></span></span><span style="text-align:right">${pct(c)}%</span></div>`}document.getElementById('bars').innerHTML=h}
const sb=document.getElementById('schemes');S.forEach((s,i)=>{const b=document.createElement('button');b.type='button';b.textContent=s[1];b.onclick=()=>{sel=i;render();live()};sb.appendChild(b)});
const fe=document.getElementById('fee'),fn=document.getElementById('feeN');const setFee=f=>{f=Math.min(200,Math.max(1,f));fe.value=Math.round(Math.log(f)/Math.log(200)*1000);fn.value=f;render();live()};fe.oninput=()=>{fn.value=feeOf(+fe.value);render()};fe.onchange=live;fn.onchange=()=>{const f=parseFloat(fn.value);if(f>0)setFee(f)};document.querySelectorAll('#presets button').forEach(b=>b.onclick=()=>setFee(+b.dataset.f));
const ref={1:'45.93%',2:'51.83%',3:'55.46%'},tb=document.querySelector('#chk tbody');
[[1,'45.93'],[2,'51.83'],[3,'55.46'],[4,'58.59'],[5,'60.73'],[6,'66.80']].forEach(([i,s])=>{const c=share(()=>S[i][2],5)[0];tb.insertAdjacentHTML('beforeend',`<tr><td>${S[i][1]}, 5 sat/vB</td><td>${c.toFixed(2)}%</td><td>${s}%</td></tr>`)});
render();
