import csv, gzip, json, os, datetime as dt
from decimal import Decimal, ROUND_HALF_UP
from statistics import median
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(HERE, *a)
UTC = dt.timezone.utc
D0, D1 = dt.date(2009,1,3), dt.date(2010,12,31)
DAYS = [D0 + dt.timedelta(i) for i in range((D1-D0).days+1)]
N = len(DAYS); IDX = {d:i for i,d in enumerate(DAYS)}
END = int(dt.datetime(2011,1,1,tzinfo=UTC).timestamp())

pay=[0]*N; blk=[0]*N; hrs=[[0]*24 for _ in range(N)]
late_b=late_p=0; seen=0
with gzip.open(P('blocks.csv.gz'),'rt',newline='') as f:
    for r in csv.DictReader(f):
        h=int(r['height'])
        if not 1<=h<=100409: continue
        seen+=1
        t=int(r['time']); n=int(r['ntx'])-1
        if t>=END: late_b+=1; late_p+=n; t=END-1
        x=dt.datetime.fromtimestamp(t,UTC)
        i=IDX[x.date()]  # KeyError if outside the calendar
        pay[i]+=n; blk[i]+=1; hrs[i][x.hour]+=n
assert seen==100409

def blank(n): return None if 1<=n<=9 else n
def pct(a,b):
    """share in percent to a tenth; blank if either side is 1..9 or missing, or b is 0"""
    if a is None or b is None or b==0 or 1<=a<=9 or 1<=b<=9: return None
    return float((Decimal(100*a)/Decimal(b)).quantize(Decimal('0.1'),ROUND_HALF_UP))

def flags(k=3, mode='trailing'):
    f=[False]*N; M=[None]*N; undef=[]
    for i in range(N):
        if i==0: m=0
        else:
            prev=range(max(0,i-28),i)
            if mode=='trailing': vals=[pay[j] for j in prev]
            elif mode=='clean': vals=[pay[j] for j in prev if not f[j]]
            else: vals=[pay[j] for j in prev]+[pay[j] for j in range(i+1,min(N,i+29))]
            if not vals: undef.append(DAYS[i]); continue
            m=median(vals)
        M[i]=m
        f[i]= pay[i]>=k*m and pay[i]>=100
    return f,M,undef

def rng(a,b): return range(IDX[a],IDX[b]+1)
W={'W1':rng(D0,dt.date(2009,10,4)),'W2':rng(dt.date(2009,10,5),dt.date(2010,5,21)),'W3':rng(dt.date(2010,5,22),D1)}

def measures(f,w2,w3):
    c={}
    for name,w in (('w2',w2),('w3',w3)):
        b=sum(pay[i] for i in w if f[i]); o=sum(pay[i] for i in w if not f[i]); od=sum(not f[i] for i in w)
        c[name]=(b,o,od)
    b2,o2,d2=c['w2']; b3,o3,d3=c['w3']
    errors=[]
    C=b3/(b3+o3) if b3+o3 else None
    if C is None: errors.append('C: W3 has no payments')
    R=None
    if not d2 or not d3: errors.append('R: no other days in a window')
    elif o2==0: errors.append('R: W2 other-day payments are 0')
    else: R=(o3/d3)/(o2/d2)
    if C is None or R is None or b2+o2<100 or b3+o3<100: out='O5'
    else: out={(True,True):'O1',(True,False):'O2',(False,True):'O3',(False,False):'O4'}[(C>0.5,R>=2.0)]
    shownC = None if (1<=b3<=9 or 1<=b3+o3<=9) else C
    res={"burst_days_w3":sum(f[i] for i in w3),"C":shownC,"R":R,"outcome":out,
         "counts":{n:{"payments_burst_days":blank(v[0]),"payments_other_days":blank(v[1]),"other_days":v[2]} for n,v in c.items()}}
    if errors: res["errors"]=errors
    return res

head,Mh,_=flags(3)
rows={'headline':head,'S1':flags(2)[0],'S2':flags(5)[0]}
f3,_,undef3=flags(3,'clean'); rows['S3']=f3; rows['S4']=flags(3,'two')[0]

primary=measures(head,W['W2'],W['W3'])
sens={k:measures(rows[k],W['W2'],W['W3']) for k in ('S1','S2','S3','S4')}
s5w2=rng(dt.date(2009,10,12),dt.date(2010,5,21))
sens['S5']=measures(head,s5w2,W['W3'])
m2=median(pay[i] for i in W['W2']); m3=median(pay[i] for i in W['W3'])
tot=sum(pay[i] for i in W['W3']); acc=n=0
for v in sorted((pay[i] for i in W['W3']),reverse=True):
    if 2*acc>=tot: break
    acc+=v; n+=1
sens['S6']={"median_day_w2":m2,"median_day_w3":m3,"median_ratio":(m3/m2 if m2 else None),"days_holding_half_of_w3":n}

def row(name,ix):
    b=sum(pay[i] for i in ix if head[i]); o=sum(pay[i] for i in ix if not head[i])
    return [name,len(ix),sum(blk[i] for i in ix),blank(b+o),sum(head[i] for i in ix),blank(b),blank(o)]
months={}
for i,d in enumerate(DAYS): months.setdefault(d.strftime('%Y-%m'),[]).append(i)

detail=[]
for i in range(N):
    if head[i]:
        top=sum(sorted(hrs[i],reverse=True)[:3])
        detail.append([str(DAYS[i]),blank(pay[i]),Mh[i],pct(top,pay[i]),"yes" if 2*top>=pay[i] else "no"])
eps=[]; i=0
while i<N:
    if head[i]:
        j=i
        while j+1<N and head[j+1]: j+=1
        eps.append([str(DAYS[i]),str(DAYS[j]),j-i+1,blank(sum(pay[i:j+1]))]); i=j+1
    else: i+=1

def load(name,kind=None):
    out={}
    with open(P('node',name),newline='') as f:
        for r in csv.DictReader(f):
            if r['unit_type']=='month' and (kind is None or r['output_kind']==kind):
                out[(r['scope'],r['unit'])]=r
    return out
cnt=load('counts.csv'); mv=load('moved_on.csv','noncoinbase_all')
num=lambda s: None if s=='' else int(s)
X='excl_burst_2010-04-18'
table4=[]
for mo in range(1,13):
    u=f'2010-{mo:02d}'
    for sc in ('all',X) if mo==4 else ('all',):
        c=cnt[(sc,u)]; m=mv[(sc,u)]; g=lambda k:num(c[k])
        ix=months[u]
        if sc=='all': burst=pct(sum(pay[i] for i in ix if head[i]),sum(pay[i] for i in ix))
        else: burst=0.0
        no=g('noncoinbase_outputs')
        table4.append([u,sc,burst,None if no is None else blank(no),
            pct(g('out_0.01_to_lt_0.1'),no),pct(g('out_ge_50'),no),
            pct(g('noncoinbase_tx_with_new_script_output'),g('noncoinbase_tx')),
            pct(num(m['moved_on_1d']),num(m['observable_1d']))])

result={"late":{"late_blocks":late_b,"late_payments":blank(late_p)},"primary":primary,"sensitivity":sens,
 "burst_dates":{k:[str(DAYS[i]) for i in range(N) if rows[k][i]] for k in ('headline','S1','S2','S3','S4')},
 "windows":[row(k,list(v)) for k,v in W.items()],"months":[row(k,v) for k,v in months.items()],
 "burst_day_detail":detail,"episodes":eps,"table4":table4}
with open(P('second_results.json'),'w') as f: json.dump(result,f,indent=1)

if __name__=='__main__':
    print('late',late_b,late_p,'S3 undefined',undef3)
    print(json.dumps(primary)); 
    for k,v in sens.items(): print(k,json.dumps(v))
    for k in ('windows','months','burst_day_detail','episodes','table4'):
        print(k); [print(' ',r) for r in result[k]]
    print({k:len(v) for k,v in result['burst_dates'].items()})
