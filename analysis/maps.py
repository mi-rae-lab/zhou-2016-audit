"""Reconstruct eligible sets and compare greedy selection to other rules."""
from common import *
from itertools import combinations
from scipy.stats import spearmanr
import re

def feasible(subset):
    return all(b-a>1 for a,b in zip(sorted(subset),sorted(subset)[1:]))
def greedy(order):
    result=[]
    for x in order:
        if all(abs(y-x)>1 for y in result): result.append(x)
        if len(result)==5: return sorted(result)
    raise ValueError('too few eligible sites')
def pack(a):return ' '.join(map(str,sorted(a)))

def main():
    summary=[];w=[];bridge=[];sam=[]
    readers=[Path(f'data/readers/{r}.md').read_text().replace(' ','') for r in 'AB']
    for ear in ears:
        a=[r for r in rows('results/array.csv') if r[0]==ear]
        lev={int(r[1]):float(r[8]) for r in a}
        y={int(r[1]):int(r[3]) for r in a}
        h={int(r[1]) for r in a if int(r[6])}
        r={int(r[1]) for r in a if int(r[7])}
        for txt in readers:
            fields=[ear,pack(h).replace(' ',','),pack(r).replace(' ',',') if r else '—']
            assert '|'.join(fields)+'|' in txt,(ear,fields)
        off=set(range(1,23))-set(lev)
        assert len(h)==5 and feasible(h) and len(r) in [0,5]
        g=greedy(sorted(lev,key=lambda j:(y[j],j)))
        # Witness for the recorded set: within a +/- 2 px box put gray markers
        # high and all others low. This is favorable compatibility, not validation.
        ystar={j:y[j]+(-2 if j in h else 2) for j in y}
        order=sorted(lev,key=lambda j:(ystar[j],j))
        witness=greedy(order)
        possible=[t for t in combinations(lev,5) if feasible(t)]
        score=lambda t:sum(lev[j] for j in t)
        best=max(possible,key=score)
        overlap=[len(set(t)&h) for t in possible]
        expected=np.mean(overlap)
        for i in range(6):
            sam.append([ear,i,overlap.count(i),len(possible),overlap.count(i)/len(possible)])
        for j in order:w.append([ear,j,y[j],ystar[j],order.index(j)+1,int(j in witness)])
        summary.append([ear,len(lev),pack(off),np.std(list(lev.values()),ddof=1),pack(h),pack(g),
              g==sorted(h),witness==sorted(h),pack(best),score(best)-score(h),pack(r),
              feasible(r) if r else '',pack(h&r),len(h&r) if r else '',expected,len(possible),
              feasible(h|off),np.mean(list(h)),sum(j>=12 for j in h),score(h)/5,score(r)/5 if r else ''])
    save('maps','ear n_active off_inferred sd observed greedy exact_set witness_match optimal gap_sum_dB random random_valid shared overlap uniform_expected possible_sets no_adjacencies_including_old mean_site upper_half high_avg random_avg',summary)
    save('map_witness','ear site y favorable_y rank picked',w)
    save('null_overlap','ear shared count total probability',sam)
    # Site-selection concordance at probes with both masking and speech testing.
    for ear in ears:
        a=[r for r in rows('results/bridge.csv') if r[0]==ear]
        if not a: continue
        sel=[float(r[-1]) for r in a if r[-2]=='1']; rest=[float(r[-1]) for r in a if r[-2]=='0']
        bridge.append([ear,len(sel),len(rest),np.mean(sel) if sel else '',np.mean(rest) if rest else '',
                       np.mean(sel)-np.mean(rest) if sel and rest else ''])
    save('probe_selection','ear selected unselected mean_slope_selected mean_slope_retained difference',bridge)
    region=[]
    for task in ('dB','pct'):
        v=np.array([float(r[3]) for r in rows('results/per_ear.csv') if r[0]==task and r[1]=='CH12'])
        ids=np.array([a[:-1] for a in ears])
        for index,metric in [(17,'mean_site'),(18,'number_above_11')]:
            m=np.array([r[index] for r in summary])
            for label in ['ears','people']:
                agg=lambda z: z if label=='ears' else np.array([z[ids==u].mean() for u in np.unique(ids)])
                region.append([task,metric,label,*spearmanr(agg(v),agg(m))])
    save('geography','unit predictor level rho p_asymptotic',region)

if __name__=='__main__':main()
