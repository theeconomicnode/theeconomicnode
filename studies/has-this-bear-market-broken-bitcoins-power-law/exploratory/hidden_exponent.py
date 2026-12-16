"""Exploratory check (v2): is the growth exponent that addresses lost "hidden" in realized price?
Splits realized cap (realized price x circulating supply) into addresses x recorded value per address and compares
their growth exponents (slope of log value on log days since 2009-01-03) before and after 2020; also fits
price and realized price on hash rate and address count together (2011-19) and compares later values.
Bitview month-end data (CC BY 4.0). Standard library only. MIT licence.
Run: python3 -I exploratory/hidden_exponent.py data/mechanism/bitview_month1.csv
"""
import csv,math,datetime as dt,sys
G=dt.date(2009,1,3)
rows=[r for r in csv.DictReader(open(sys.argv[1]))]
D=[];
for r in rows:
    d=dt.date.fromisoformat(r['month_end']); 
    if float(r['price_close'])>0 and float(r['realized_price'])>0: D.append(dict(d=d,t=(d-G).days,N=float(r['funded_addresses']),P=float(r['price_close']),R=float(r['realized_price']),H=float(r['hashrate_sma_1m']),S=float(r['circulating_supply'])))
# supply from issuance schedule by block height approx: use days -> height ~ blocks; simpler: supply(t) from halvings by date
for x in D: x['RC']=x['R']*x['S']; x['V']=x['RC']/x['N']
def ols(cols,y):
    # multiple regression via normal equations on logs
    import itertools
    X=[[1]+[math.log10(c) for c in row] for row in cols]; Y=[math.log10(v) for v in y]
    k=len(X[0]); A=[[sum(X[n][i]*X[n][j] for n in range(len(X))) for j in range(k)] for i in range(k)]; bvec=[sum(X[n][i]*Y[n] for n in range(len(X))) for i in range(k)]
    # gauss
    M=[A[i]+[bvec[i]] for i in range(k)]
    for i in range(k):
        p=max(range(i,k),key=lambda r:abs(M[r][i])); M[i],M[p]=M[p],M[i]
        for r in range(k):
            if r!=i:
                f=M[r][i]/M[i][i]; M[r]=[a-f*c for a,c in zip(M[r],M[i])]
    beta=[M[i][k]/M[i][i] for i in range(k)]
    res=[Y[n]-sum(b*x for b,x in zip(beta,X[n])) for n in range(len(X))]
    return beta,(sum(e*e for e in res)/(len(X)-k))**.5
print('local 3y slopes in log time: addresses N, value per address V, realized cap RC (=N*V), realized price R, price P, hash H')
for e in range(2013,2027):
    w=[x for x in D if e-2<=x['d'].year<=e]
    sl=lambda k: ols([[x['t']] for x in w],[x[k] for x in w])[0][1]
    print(e, *['%s %.2f'%(k,sl(k)) for k in ('N','V','RC','R','P','H')])
for a,b in ((2012,2019),(2020,2026)):
    w=[x for x in D if a<=x['d'].year<=b]
    sl=lambda k: ols([[x['t']] for x in w],[x[k] for x in w])[0][1]
    print('era',a,b, *['%s %.2f'%(k,sl(k)) for k in ('N','V','RC','R','P','H')])
# hash x metcalfe: log P = c + a log H + b log N fitted 2011-2019, predict after
for yk in ('P','R'):
    w=[x for x in D if dt.date(2011,1,1)<=x['d']<dt.date(2020,1,1)]
    beta,sd=ols([[x['H'],x['N']] for x in w],[x[yk] for x in w])
    print('\n%s = H^%.2f * N^%.2f (fit 2011-19, sd %.2f dex)'%(yk,beta[1],beta[2],sd))
    for x in D:
        if x['d'].month==12 and x['d'].year>=2018 or x is D[-1]:
            pred=10**(beta[0]+beta[1]*math.log10(x['H'])+beta[2]*math.log10(x['N']))
            print('  ',x['d'],'actual/pred %.2f'%(x[yk]/pred))
print('\nera slopes, sensitivity to start/end:')
for a,b in ((2012,2019),(2013,2019),(2012,2020),(2020,2025),(2020,2026),(2021,2026),(2020,2024)):
    w=[x for x in D if a<=x['d'].year<=b]
    sl=lambda k: ols([[x['t']] for x in w],[x[k] for x in w])[0][1]
    print(' ',a,b, *['%s %.2f'%(k,sl(k)) for k in ('N','V','RC','R','P')])
