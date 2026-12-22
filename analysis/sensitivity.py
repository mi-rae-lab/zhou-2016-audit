"""Post-protocol comparisons, separate from reported effects."""
from thresholds import glm
from compare import table
from common import *
from scipy.stats import f,pearsonr
from itertools import product
def main():
    sites=table('sites')
    e=np.array([r['ear'] for r in sites])
    z=np.array([[float(r[l]) for l in labels] for r in sites])
    results=[]
    for layout in ['CI512_all','S1L_075','omit_S1L']:
        for source in ['fig3_norm','fig2_ratio']:
            for n in (1,2,3):
                y={(r['ear'],r['probe']):float(r['mean_per_mm']) for r in table('spacing_slopes')
                    if (r['axis'],r['source'],int(r['min_offsite']))==(layout,source,n) and r['mean_per_mm']}
                v=np.array([y.get((r['ear'],r['site']),np.nan) for r in sites])
                ok=np.isfinite(v)
                for i,l in enumerate(labels):
                    m=glm(v[ok],z[ok,i],e[ok])
                    results.append([layout,source,n,l,ok.sum(),m['p_cov'],m['adj_r2'],m['partial_r2']])
    save('slope_models','layout source min_offsite stim n p adj_r2 partial_r2',results)
    scores=table('speech_summary')
    def mean(unit,contrast):
        return float(next(r['mean'] for r in scores if (r['level'],r['unit'],r['contrast'])==('ears',unit,contrast)))
    out=[]
    for unit,o,h,r,scale in [('dB',7.02,10.76,.943,24),('pct',6.22,9.18,.733,1200/105)]:
        a=mean(unit,'CH6'); b=mean(unit,'CR6')
        assert a>0>b
        var1=6*a*a/h; var2=6*b*b/r
        var3=6*(a*a+b*b+(a-b)**2)/o-var1-var2
        rho=(var1+var2-var3)/(2*np.sqrt(var1*var2))
        direct=6*(a-b)**2/var3
        # Outer range by interval arithmetic using monotonicity in w.
        for px in [0,3,6]:
            d=2*px/scale
            small=(a-d)/(a-b); big=(a+d)/(a-b)
            assert 0<small<1 and 0<big<1 and a>d and -b>d
            # 1 / direct F = (1 + w² + (1-w)²)/o - w²/h - (1-w)²/r.
            # Derivative positive for 0<w<1 and h>o>r.
            inv=lambda w,O,H,R:(1+w*w+(1-w)**2)/O-w*w/H-(1-w)**2/R
            low=inv(small,o+.005,h-.005,r-.0005)
            high=inv(big,o-.005,h+.005,r+.0005)
            out.append([unit,px,var1,var2,var3,rho,direct,1/high,1/low if low>0 else 'unbounded',f.sf(1/high,1,5)])
    save('implied_direct','unit pixels var_H_center var_R_center var_direct_center corr_center F_center F_lower F_upper p_upper',out)
    # Ear-level paired measurement of baseline dependence. Descriptive only.
    z=np.genfromtxt('results/speech.csv',delimiter=',',skip_header=1,usecols=range(1,7))
    out=[]
    for k,unit in enumerate(['dB','pct']):
        baseline=z[:,3*k];post=z[:,3*k+1]
        gain=(post-baseline)*(1 if k else -1)
        for label,x in [('baseline',baseline),('pair_average',(baseline+post)/2)]:
            out.append([unit,label,*pearsonr(x,gain)])
    save('baseline','unit predictor r p_naive',out)
if __name__=='__main__':main()
