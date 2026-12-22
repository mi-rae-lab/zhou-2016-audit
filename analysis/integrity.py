"""Reconcile two extractions with JATS. Work with complete printed intervals."""
from common import *
from fractions import Fraction as Q
from scipy.stats import f, t
from flint import arb,ctx
from itertools import combinations
import xml.etree.ElementTree as ET
ctx.prec=256
def bins(s):
    d=Q(1,10**len(s.split('.')[1]))
    return Q(s)-d/2,Q(s)+d/2
def ball(q): return arb(int(q.numerator))/int(q.denominator)
def tail(x,a,b):
    z=arb(b)/(b+a*ball(x))
    return z.beta_lower(arb(b)/2,arb(a)/2,regularized=True)
def check_print():
    one,two=[rows('data/readers/'+i+'.csv') for i in 'AB']
    assert len(one)==len(two)==41
    assert [r[1:6] for r in one]==[r[1:6] for r in two]
    root=ET.parse('data/article.xml')
    tx=lambda el: ''.join(el.itertext()).strip()
    tables=[[[tx(c) for c in r] for r in tbl.findall('.//tr')] for tbl in root.findall('.//table-wrap')]
    assert len(tables)==4 and len(root.findall('.//fig'))==6
    assert [r[0] for r in tables[0][1:] if '2' in r[-1]]==ears
    s=rows('results/sites.csv')
    assert list(dict.fromkeys(r[0] for r in s))==[r[0] for r in tables[0][1:] if '1' in r[-1]]
    assert all(float(r[-3])*float(r[-2])/1000==int(r[-1]) for r in tables[1][1:])
    for i,rr in enumerate(tables[2][1:]):
        for j,cell in enumerate(rr[-5:-2]):
            r=one[1+3*i+j]
            assert cell.replace(' ','').rstrip('a')==('<' if r[4]=='<' else '')+r[5],(cell,r)
    for i,(j,k) in enumerate(combinations(range(6),2)):
        assert tables[3][1+j][1+k]==one[19+i][3]
    body=' '.join(tx(e) for e in root.findall('.//body//p'))
    for _,typ,df,x,op,p,_ in one[-7:]:
        assert f'{typ} ({df}) = {x}, p = {p}' in body
    assert 'p > 0.05' in body and 'all p values < 0.003' in body
    assert [r[3] for r in one[-6:]]==['7.02','6.22','10.76','0.943','9.18','0.733']
    return one,tables
def probability(one):
    tests=[]; scan=[]; exact=[]
    for id_,(_,typ,df,x,op,p,_) in zip(['SD','SRT_all','quiet_all','SRT_H','SRT_R','quiet_H','quiet_R'],one[-7:]):
        a=int(df) if typ=='F' else 1
        b0=int(df) if typ=='t' else 10 if a==2 else 5
        lo,hi=bins(x.lstrip('-'))
        y=Q(x)
        if typ=='t': lo,hi,y=lo**2,hi**2,y**2
        pl,ph=bins(p)
        for b in range(1,101):
            L,M,U=[tail(v,a,b) for v in (hi,y,lo)]
            assert abs(f.sf(float(y),a,b)-float(M))<2e-13
            def status(l,h):
                if U<ball(l) or L>ball(h): return 'none'
                if L>ball(l) and U<ball(h):return 'all'
                assert U>ball(l) and L<ball(h)
                return 'part'
            st=status(pl,ph); st2=status(Q(p),Q(p)+ph-pl)
            scan.append([id_,a,b,float(L),float(M),float(U),st,st2])
            if b==b0:
                tests.append([id_,typ,x,p,a,b,float(L),float(M),float(U),st,st2,
                              float(y*a/(y*a+b)),float(lo*a/(lo*a+b)),float(hi*a/(hi*a+b))])
                exact.append([id_,str(lo),str(hi),L.str(48),M.str(48),U.str(48)])
    save('tails','id statistic value p_printed F_df1 F_df2 p_min p_center p_max nearest truncate eta2p_implied eta_low eta_high',tests)
    save('arb','id F_low F_high p_low_ball p_center_ball p_high_ball',exact)
    save('df_grid','id df1 df2 p_min p_center p_max nearest truncate',scan)

def model_checks(tables):
    report=[];joint=[]
    for label,row in zip(labels,tables[2][1:]):
        ps,pg,pm,rs,adj=row[-5:]
        l,h=map(float,bins(rs)); al,ah=map(float,bins(adj))
        d=lambda r:1-(1-r)*23/12
        m=lambda r:f.sf(12*r/(11*(1-r)),11,12)
        p0,p1=map(float,bins(pm))
        inv=lambda p:11*f.isf(p,11,12)/(12+11*f.isf(p,11,12))
        invd=lambda u:1-(1-u)*12/23
        def feasible(neg):
            low,high=(-ah,-al) if neg else (al,ah)
            return max(l,invd(low),inv(p1)),min(h,invd(high),inv(p0))
        literal=feasible(False)
        ok=literal[0]<=literal[1]
        x,y=literal if ok else feasible(True)
        assert x<=y
        report.append([label,rs,adj,d(l),d(h),pm,m(h),m(l),int(ok),x,y])
        # Outer ranges use R² alone, no allowance needed for a guessed sign fix.
        for rule in ['nearest','truncate_p']:
            if ps.startswith('<'): a,b=0,.0001
            else:
                a,b=map(float,bins(ps))
                if rule=='truncate_p': a,b=float(ps),float(ps)+(b-a)
            base=lambda r,p:r-(1-r)*f.isf(p,1,12)/12 if p>0 else -np.inf
            u=max(0,base(l,a));v=base(h,b)
            joint.append([label,rule,ps,u,v,l-v,h-u])
    save('table3','stim R2 adj_printed adj_min adj_max p_model p_min p_max joint_literal joint_R2_min_if_sign_repaired joint_R2_max_if_sign_repaired',report)
    save('nested','stim rule site_printed base_R2_min base_R2_max delta_outer_low delta_outer_high',joint)
    # Rational bounds with a closed polynomial for F(1,12), independently of inverse CDF.
    for v in [Q(32),Q(5,2)]:
        q=tail(v,1,12)
        print('F(1,12)',v,q.str(19))
    df=[]
    for n in range(13,41):
        for k in range(1,n-1):
            matches=0;abs_matches=0
            for row in tables[2][1:]:
                l,h=map(float,bins(row[-2])); al,ah=map(float,bins(row[-1])); pl,ph=map(float,bins(row[-3]))
                den=n-k-1
                r=lambda p:1-den/(den+k*f.isf(p,k,den))
                dl,dh=[1-(1-t)*(n-1)/den for t in (max(l,r(ph)),min(h,r(pl)))]
                if max(dl,al)<=min(dh,ah):matches+=1
                if max(dl,al)<=min(dh,ah) or max(dl,-ah)<=min(dh,-al):abs_matches+=1
            if abs_matches>0:df.append([n,k,n-k-1,matches,abs_matches])
    save('glm_grid','observations model_df error_df rows_joint rows_allow_sign',df)

if __name__=='__main__':
    one,tables=check_print()
    probability(one); model_checks(tables)
