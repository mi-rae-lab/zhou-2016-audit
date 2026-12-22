from common import *
from itertools import product
from scipy.stats import t,f,binomtest,spearmanr
from scipy.optimize import minimize
from scipy.special import logit

def signs(n):return np.asarray(list(product([-1,1],repeat=n)))
def summary(v):
    n=len(v);m=v.mean();sd=v.std(ddof=1);se=sd/np.sqrt(n);z=m/se
    r=se*t.ppf(.975,n-1)
    return dict(n=n,mean=m,sd=sd,t=z,df=n-1,lo=m-r,hi=m+r,p=t.sf(abs(z),n-1)*2,dz=m/sd,
        median=np.median(v),positive=(v>0).sum(),p_flip=np.mean(abs(signs(n)@v)>=abs(v.sum())-1e-8),
        p_sign=binomtest((v>0).sum(),n).pvalue,bonf2=min(1,t.sf(abs(z),n-1)*4),
        eta2p=z*z/(z*z+n-1),F=z*z)

def anova(z):
    n,k=z.shape; e=z-z.mean(0)-z.mean(1)[:,None]+z.mean()
    var=np.sum(e**2)/((n-1)*(k-1))
    om=n*np.var(z.mean(0),ddof=1)/var
    cov=e.T@e;eps=np.trace(cov)**2/((k-1)*(cov*cov).sum())
    return dict(F=om,df1=k-1,df2=(k-1)*(n-1),p=f.sf(om,k-1,(k-1)*(n-1)),epsilon=eps,
        p_GG=f.sf(om,(k-1)*eps,(k-1)*(n-1)*eps),p_lower_bound_df=f.sf(om,1,n-1),
        eta2p=om/(om+n-1),pooled_variance=var)
def fset(z):
    t2=lambda x:len(x)*x.mean()**2/x.var(ddof=1)
    return np.array([anova_fast(z),t2(z[:,0]-z[:,1]),t2(z[:,0]-z[:,2])])
def anova_fast(z):
    n,k=z.shape
    return n*(n-1)*np.sum((z.mean(0)-z.mean())**2)/np.sum((z-z.mean(0)-z.mean(1)[:,None]+z.mean())**2)
def by_person(a,v):
    ids=np.array([i[:-1] for i in a])
    return np.unique(ids),np.array([v[ids==j].mean(axis=0) for j in np.unique(ids)])
def main():
    raw=rows('results/speech.csv'); names=np.array([r[0] for r in raw])
    full=np.array([[float(x) if x else np.nan for x in r[1:]] for r in raw])
    complete=~np.isnan(full[:,2])
    assert np.array_equal(complete,~np.isnan(full[:,5]))
    person_ids=np.array([a[:-1] for a in names])
    pairs=[]; rm=[]; individual=[]; loo=[]; means=[]; changes=[]; regions=[]; box=[];alt=[];witness=[]
    arr=rows('results/array.csv')
    loc=np.array([np.mean([int(r[1]) for r in arr if r[0]==ear and int(r[6])]) for ear in names])
    for k,(unit,mult,scale,target) in enumerate([('dB',-1,24,4.01),('pct',1,1200/105,11.14)]):
        z=full[:,3*k:3*k+3];c=z[complete]
        for j in range(3):
            scores=z[:,j]; scores=scores[np.isfinite(scores)]
            fig=rows('results/fig6_group.csv')[k*3+j]
            means.append([unit,'CHR'[j],len(scores),scores.mean(),float(fig[2]),scores.std(ddof=1)/np.sqrt(len(scores)),float(fig[3]),c[:,j].mean()])
        pnames,pz=by_person(names[complete],c)
        for group,values in [('ears',c),('people',pz),('omit_S7R',c[names[complete]!='S7R'])]:
            stats=anova(values)
            rm.append([unit,group,*stats.values()])
        var=anova(c)['pooled_variance']
        for nm,i,j,subset in [('CH12',0,1,np.ones(12,bool)),('CH6',0,1,complete),('CR6',0,2,complete),('RH6',2,1,complete),('CH_other6',0,1,~complete)]:
            v=mult*(z[subset,j]-z[subset,i])
            a=names[subset]
            if nm=='CH12': regions.append([unit,*spearmanr(v,loc)])
            for u,d in zip(a,v):individual.append([unit,nm,u,d])
            ids,pv=by_person(a,v)
            for g,idx,w in [('ears',a,v),('people',ids,pv)]:
                sm=summary(w)
                pairs.append([unit,nm,g,*sm.values()])
                for ii in range(len(idx)):
                    q=summary(np.delete(w,ii))
                    loo.append([unit,nm,g,idx[ii],q['mean'],q['lo'],q['hi'],q['p'],q['p_flip']])
            if nm in ['CH6','CR6','RH6']:
                ff=len(v)*v.mean()**2/(2*var)
                alt.append([unit,nm,ff,f.sf(ff,1,10)])
            # Exact minimum t² on signed-mean boxes via vertices. Upper via norm inequality.
            for pixels in (1,3,6):
                n=len(v);d=2*pixels/scale
                corners=v+d*signs(n)
                tt=n*(corners.mean(1)/corners.std(axis=1,ddof=1))**2
                m=abs(v.mean());upper=n*((m+d)/(v.std(ddof=1)-d*np.sqrt(n/(n-1))))**2
                box.append([unit,nm,pixels,v.mean()-d,v.mean()+d,
                        tt.min() if m>d else 0,upper,tt.max()])
        # Joint feasibility sensitivity. Optimize max movement of any bar.
        goal=np.array([7.02,10.76,.943]) if k==0 else np.array([6.22,9.18,.733])
        nx=z[np.isfinite(z)]
        def unpack(d):
            w=z.copy();w[np.isfinite(z)]=nx+d[:-1];return w
        def eq(d):
            w=unpack(d)
            return np.r_[fset(w[complete])-goal,mult*(w[:,1]-w[:,0]).mean()-target]
        opt=minimize(lambda d:d[-1], np.r_[np.zeros(len(nx)),.5], method='SLSQP',
              bounds=[((-np.inf,np.inf) if k==0 else (-a,100-a)) for a in nx]+[(0,None)],
              constraints=[dict(type='eq',fun=eq),dict(type='ineq',fun=lambda d:np.r_[d[-1]-d[:-1],d[-1]+d[:-1]])],
              options={'ftol':1e-11,'maxiter':1500})
        assert np.max(abs(eq(opt.x)))<1e-7 and max(abs(opt.x[:-1]))<opt.x[-1]+1e-7
        for ear,row in zip(names,unpack(opt.x)):
            witness.append([unit,ear,*row,opt.x[-1],opt.x[-1]*scale])
        fun={'plotted':lambda a:a}
        if k==1:fun.update(angular=lambda a:np.arcsin(np.sqrt(a/100)),logit=lambda a:logit(a/100),integer=lambda a:np.round(a))
        for label,fn in fun.items(): changes.append([unit,label,*fset(fn(c))])
    for name,h,v in [('speech_summary','unit contrast level '+' '.join(sm),pairs),('omnibus','unit level '+' '.join(stats),rm),
        ('per_ear','unit contrast ear gain',individual),('omit_one','unit contrast level omitted mean lo hi p flip',loo),
        ('regions','unit rho_mean_contact p',regions),('pooled','unit contrast F p',alt),
        ('bar_bounds','unit contrast pixels mean_min mean_max F_min F_upper F_max_vertex',box),
        ('constructed','unit ear C H R max_shift pixels',witness),('alternatives','unit scale F_omnibus F_CH F_CR',changes),
        ('group_check','unit map n mean fig_mean se fig_se mean_in_six',means)]:save(name,h,v)
if __name__=='__main__':main()
