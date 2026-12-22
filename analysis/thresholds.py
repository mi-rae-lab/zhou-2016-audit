"""Within-ear associations, between-person sensitivity, cross-fitted site contrasts."""
from common import *
from integrity import check_print,bins
from scipy.stats import pearsonr,t,f
from itertools import combinations,product

def demean(a,g):
    return a-np.stack([a[g==k].mean(0) for k in g])

def glm(y,x,g):
    n=len(y); d=len(set(g)); df=n-d-1
    X=demean(x,g);Y=demean(y,g)
    b=X@Y/(X@X); sse=np.sum((Y-X*b)**2); tot=np.sum((y-y.mean())**2)
    r,p=pearsonr(x,y)
    r2=1-sse/tot; delta=(Y@Y-sse)/tot
    F=delta*tot/(sse/df); G=((1-r*r)*tot-sse)/(d-1)/(sse/df)
    M=r2/d/((1-r2)/df)
    se=np.sqrt(sse/df/(X@X)); radius=t.ppf(.975,df)*se
    return dict(coef=b,p_cov=f.sf(F,1,df),p_ear=f.sf(G,d-1,df),p_model=f.sf(M,d,df),
        r2=r2,adj_r2=1-(1-r2)*(n-1)/df,delta_r2=delta,base_r2=r2-delta,
        partial_r2=delta/(1-r2+delta),r_pooled=r,p_pooled=p,df=df,F_cov=F,F_ear=G,F_model=M,
        lo=b-radius,hi=b+radius,bonf6=min(1,6*f.sf(F,1,df)),bonf18=min(1,18*f.sf(F,1,df)))

def main():
    raw=rows('results/sites.csv')
    e=np.array([r[0] for r in raw]); pos=np.array([int(r[1]) for r in raw])
    g=np.array([a[:-1] for a in e]); people=np.unique(g)
    y,*z=np.array([r[2:] for r in raw],float).T
    x=np.stack(z,axis=1); X=demean(x,e);Y=demean(y,e)
    alm=[]; pair=[];loo=[];fold=[];assoc=[]
    one,tables=check_print()
    for group,q,v in [('ear',e,y),('person',g,y),('Fig4_y',e,y)]:
        Z=x if group!='Fig4_y' else np.array([float(r[9]) for r in rows('results/fig14_pixels.csv')]).reshape(-1,6)
        for j,label in enumerate(labels):
            model=glm(v,Z[:,j],q)
            alm.append([group,label,*model.values()])
    save('glm','intercept stim '+' '.join(model.keys()),alm)
    for idx,(j,k) in enumerate(combinations(range(6),2)):
        r,p=pearsonr(x[:,j],x[:,k])
        rr=one[19+idx][3]; a,b=map(float,bins(rr))
        test=lambda u:2*t.sf(u*np.sqrt(22/(1-u*u)),22)
        pair.append([labels[j],labels[k],rr,r,p,min(1,15*p),a<=r<=b,test(b),test(a),pearsonr(X[:,j],X[:,k])[0]])
    save('pearson','first second printed r p bonf15 in_print_bin p_min_print p_max_print r_within',pair)
    pairs=np.array([(i,k) for i,k in combinations(range(len(e)),2) if e[i]==e[k]])
    a,b=pairs.T
    directions=np.sign((x[a]-x[b])*(y[a]-y[b])[:,None])
    save('ordering','ear siteA siteB slope_difference '+' '.join(labels),
        [[e[i],pos[i],pos[k],y[i]-y[k],*d] for (i,k),d in zip(pairs,directions)])
    # Cluster sign-flips on ear-centered score contributions. Person is the unit.
    xs,ys,cs=[np.stack([m[g==u].sum(0) for u in people]) for m in (X*X,Y[:,None]**2,X*Y[:,None])]
    signs=np.array(list(product([-1,1],repeat=len(people))))
    den=np.sqrt(xs.sum(0)*ys.sum(0)); obs=cs.sum(0)/den; flips=np.abs(signs@cs/den)
    # Paired block bootstrap, including both ears and all conditions of selected people.
    rng=np.random.default_rng(20161031)
    counts=rng.multinomial(len(people),np.ones(len(people))/len(people),20000)
    rp=(counts@cs)/np.sqrt((counts@xs)*(counts@ys))
    win=(rp**2).argmax(1)
    fit=np.zeros_like(X); absolute=np.zeros_like(X); nested=np.zeros_like(y)
    for i,u in enumerate(people):
        keep=g!=u; val=~keep
        bet=(cs.sum(0)-cs[i])/(xs.sum(0)-xs[i])
        train_r=(cs.sum(0)-cs[i])/np.sqrt((xs.sum(0)-xs[i])*(ys.sum(0)-ys[i]))
        best=np.argmax(train_r**2)
        fit[val]=X[val]*bet
        nested[val]=fit[val,best]
        for j,label in enumerate(labels):
            slope,intercept=np.polyfit(x[keep,j],y[keep],1)
            absolute[val,j]=x[val,j]*slope+intercept
            stats=glm(y[keep],x[keep,j],e[keep])
            loo.append([u,label,bet[j],train_r[j],stats['adj_r2'],stats['p_cov'],labels[best],
                        np.mean((fit[val,j]-Y[val])**2)])
        for k in np.flatnonzero(val):
            fold.append([u,e[k],pos[k],Y[k],*fit[k],nested[k],labels[best]])
    save('loo','held_out stim coefficient r_within adj_r2 p_cov best heldout_mse',loo)
    save('predictions','person ear site target_centered '+' '.join(labels)+' chosen_fit train_winner',fold)
    for j,label in enumerate(labels):
        pflip=np.mean(flips[:,j]>=abs(obs[j])-1e-12)
        pmax=np.mean(flips.max(1)>=abs(obs[j])-1e-12)
        rmse=lambda v:np.sqrt(np.mean(v*v))
        # Site trend adjustment is an additional diagnostic.
        m=np.column_stack((np.eye(len(set(e)))[np.unique(e,return_inverse=True)[1]],pos))
        residual=lambda v:v-m@np.linalg.lstsq(m,v,rcond=None)[0]
        rpos=pearsonr(residual(x[:,j]),residual(y))[0]
        assoc.append([label,np.sum(directions[:,j]>0),len(a),obs[j],pflip,pmax,
            *np.quantile(rp[:,j],[.025,.975]),np.mean(win==j),
            *np.quantile(rp[:,1]**2-rp[:,j]**2,[.025,.975]),
            rmse(fit[:,j]-Y),1-np.sum((fit[:,j]-Y)**2)/(Y@Y),rmse(Y),rmse(nested-Y),
            rmse(absolute[:,j]-y),rpos,2*t.sf(abs(rpos)*np.sqrt(11/(1-rpos*rpos)),11)])
    save('validation','stim concordant pairs r_within p_flip p_max6 boot_lo boot_hi win_share gap_R2_lo gap_R2_hi cv_rmse cv_R2 zero_rmse nested_rmse absolute_rmse r_position p_position',assoc)
    # Repeated measurements change task. This is cross-method agreement, not repeatability.
    arr={(r[0],int(r[1])):(float(r[8]),int(r[6])) for r in rows('results/array.csv')}
    joined=[[a,b,x[i,1],*arr[a,b],y[i]] for i,(a,b) in enumerate(zip(e,pos)) if (a,b) in arr]
    save('bridge','ear site IFC80 MOA80 selected slope',joined)
    ee=np.array([r[0] for r in joined]); h,m,s,w=np.array([r[2:] for r in joined]).T
    save('bridge_stats','sites selected pooled_IFC_MOA within_IFC_MOA within_MOA_slope bias sd_diff',
        [[len(ee),s.sum(),pearsonr(h,m)[0],pearsonr(demean(h,ee),demean(m,ee))[0],
        pearsonr(demean(m,ee),demean(w,ee))[0],np.mean(m-h),np.std(m-h,ddof=1)]])
    # Coordinate sensitivity, not an additional sampling distribution
    n=5000
    noise_y=rng.uniform(-.006,.006,(n,len(y)))
    noise_x=rng.uniform(-.26,.26,(n,*x.shape))
    P=demean(np.eye(len(e)),e)
    yn=(noise_y+y)@P
    xn=P@(noise_x+x)
    r=((yn[:,:,None]*xn).sum(1)/np.sqrt((yn**2).sum(1)[:,None]*(xn**2).sum(1)))
    pp=2*t.sf(abs(r)*np.sqrt(12/(1-r*r)),12)
    save('coordinate_sensitivity','stim lower_p upper_p proportion_passing win_share',
        [[k,pp[:,i].min(),pp[:,i].max(),np.mean(pp[:,i]<.05/6),np.mean((r*r).argmax(1)==i)] for i,k in enumerate(labels)])

if __name__=='__main__':main()
