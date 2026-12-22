"""Read Zhou (2016) Figs 2 and 3. Run with Python from repository root."""
import csv
import hashlib
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import stats

DATA, OUT = Path('data'), Path('results')
OUT.mkdir(exist_ok=True)
HASH = {2: '098ac2c00c79b61a9df4b2a54f6196d7fe4e018dd65f70d87e263722895ef097',
        3: 'bf45fcde07bcc7a163eb65d4f8e59fe90c959ad9f6dcdccaabb8665e2a263e30'}
# X centers (pixels right of the left border) measured from marker columns.
XDELTA = [53, 153, 253, 359, 459, 559, 659]
HALF_COLS = ('m3','m2','m1','zero','p1','p2','p3')

def records(name):
    with (DATA / ('masking_' + name + '.csv')).open(newline='') as f:
        return list(csv.DictReader(f))

def save(name,rows):
    def fmt(v):
        if v is None: return ''
        if isinstance(v,(np.floating,float)): return f'{v:.9g}'
        return v
    with (OUT / ('masking_' + name + '.csv')).open('w', newline='') as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows({k:fmt(v) for k,v in row.items()} for row in rows)

def runs(mask):
    # Inclusive spans of ink.
    edge=np.flatnonzero(np.diff(np.r_[False,mask,False])).reshape(-1,2)
    edge[:,1]-=1
    return edge

def read_images():
    result={}
    for fig,sha in HASH.items():
        p=DATA / f'fig{fig}.jpg'
        assert hashlib.sha256(p.read_bytes()).hexdigest()==sha, str(p)
        result[fig]=np.array(Image.open(p).convert('L')) < 127
    return result

def calibrate(ims):
    axes={}
    diagnostics=[]
    for a in records('axes'):
        for fig,im in ims.items():
            x=int(a['fig2_left_x'])+50*(fig-2)
            top=int(a['top_y'])
            tick= float(a[f'fig{fig}_tick_step'])
            largest=float(a[f'fig{fig}_max_labeled_tick'])
            bottom={2:-4.,3:-1.}[fig]
            ys=runs(im[top-5:top+740,x+8:x+10].all(axis=1)).mean(axis=1)+top-5
            ys=ys[1:] # omit top border (occasionally merged with a tick)
            units=np.arange(bottom,largest+0.001,tick)[::-1]
            if len(ys) == len(units)-1: units=units[1:]
            assert len(ys)==len(units) and len(ys)>=4
            b,c=np.polyfit(ys,units,1)
            assert b<0
            rmax=np.max(np.abs((units-c)/b-ys))
            assert rmax<1
            axes[(a['ear'],fig)]=(x,b,c)
            for y,v in zip(ys,units):
                diagnostics.append(dict(ear=a['ear'],figure=fig,left_x=x,tick_y=y,
                     tick_value=v,slope_per_pixel=b,intercept=c,max_error_px=rmax))
    save('calibration',diagnostics)
    return axes

def marker(im,x,y,shape):
    # Half-scale manual y is the starting location. Use observed width to
    # refine the center of a single marker. Keep seeds for merged spans.
    coverage=im[y-45:y+45,x-15:x+16].sum(axis=1)
    spans=runs(coverage>=18)+y-45
    spans=[(a,z) for a,z in spans if a<=y<=z]
    assert len(spans)==1 and im[y,x]
    a,z=spans[0]
    expected=27 if shape=='triangle' else 33
    mid=(a+z)*.5
    use=abs(z-a+1-expected)<=3 and abs(mid-y)<=3
    return (mid if use else y),int(z-a+1),'width' if use else 'manual'

def digitize(ims,axes):
    points={}
    for row in records('seeds'):
        ear,probe,fig=row['ear'],int(row['probe']),int(row['figure'])
        xf,b,c=axes[(ear,fig)]
        for d,col in enumerate(HALF_COLS,-3):
            if not row[col]:
                assert not (1<=probe+d<=22)
                continue
            assert 1<=probe+d<=22
            y0=2*int(row[col])
            x=xf+XDELTA[d+3]
            y,span,method=marker(ims[fig],x,y0,row['marker'])
            points.setdefault((ear,probe,d),{})[fig]=dict(x=x,y=y,span=span,
                source=method,seed=y0,value=b*y+c)
    assert len(points)==141 and all(len(z)==2 for z in points.values()),len(points)
    for (ear,e,d),pair in points.items():
        for i,rec in pair.items():
            rec['nearby']=int(any(k==ear and u!=e and j==d and abs(other[i]['y']-rec['y'])<=40
                                  for (k,u,j),other in points.items()))
    return points

def compare(points,axes):
    rows=[]
    for (ear,e,d),z in points.items():
        numerator=z[2]['value']
        denominator=points[ear,e,0][2]['value']
        plotted=z[3]['value']
        assert denominator>0
        ratio=numerator/denominator
        r=dict(ear=ear,probe=e,offset=d,masker=e+d,raw_db=numerator,
               onsite_db=denominator,fig2_ratio=ratio,fig3_norm=plotted,
               residual=plotted-ratio)
        for i in (2,3):
            r.update({f'f{i}_{k}':v for k,v in z[i].items() if k!='value'})
        # Independent bounded pixel perturbations except for self-division.
        for w in (3,6,10):
            a,b=[w*abs(axes[(ear,f)][1]) for f in (2,3)]
            possibilities=([1.] if d==0 else [(numerator+i*a)/(denominator+j*a)
                          for i in [-1,1] for j in [-1,1]])
            r[f'gap_{w}px']=max(0,plotted-b-max(possibilities),min(possibilities)-plotted-b)
        rows.append(r)
    save('points',rows)
    return rows

def summarize(points):
    rows=[]
    for name,sub in [('all',points),('offsite',[p for p in points if p['offset']]),
                     ('onsite',[p for p in points if not p['offset']])]:
        eps=np.abs([p['residual'] for p in sub])
        largest=sub[int(np.argmax(eps))]
        rows.append(dict(subset=name,n=len(sub),mean_abs=np.mean(eps),median_abs=np.median(eps),
              rmse=np.mean(eps**2)**.5,max_abs=max(eps),max_ear=largest['ear'],
              max_probe=largest['probe'],max_offset=largest['offset'],
              **{f'disjoint_{w}px':sum(p[f'gap_{w}px']>1e-10 for p in sub) for w in (3,6,10)}))
    save('summary',rows)

def joint_check(points,axes):
    """Find raw on-site values that satisfy a whole curve under pixel bounds.

    With positive shared denominator D, raw X and plotted normalized Y, the
    intervals [X-a,X+a] and D*[Y-b,Y+b] must intersect at every offset.
    """
    out=[]
    for origin in points:
        if origin['offset']!=0: continue
        ear,e=origin['ear'],origin['probe']
        curve=[p for p in points if p['ear']==ear and p['probe']==e and p['offset']]
        for w in (3,6,10):
            a,b=[w*abs(axes[(ear,f)][1]) for f in (2,3)]
            lo,hi=origin['raw_db']-a,origin['raw_db']+a
            assert lo>0
            for p in curve:
                x,y=p['raw_db'],p['fig3_norm']
                # Each inequality is C*D >= L, including negative and zero C.
                for C,L in [(y+b,x-a),(b-y,-x-a)]:
                    if C>0: lo=max(lo,L/C)
                    elif C<0: hi=min(hi,L/C)
                    elif L>0: hi=-1
            zero_ok=abs(origin['fig3_norm']-1)<=b
            out.append(dict(ear=ear,probe=e,tolerance_px=w,
                lower_bound_db=lo,upper_bound_db=hi,offsite_ok=int(lo<=hi),
                onsite_ok=int(zero_ok),all_ok=int(lo<=hi and zero_ok)))
    save('joint',out)

def slopes(points):
    bysite={}
    for row in points: bysite.setdefault((row['ear'],row['probe']),[]).append(row)
    assert len(bysite)==24
    allfits=[]
    tests=[]
    for source in ['fig3_norm','fig2_ratio']:
        for minoff in (1,2,3):
            fit=[]
            for (ear,e),r in bysite.items():
                result=dict(source=source,min_offsite=minoff,ear=ear,probe=e)
                vals=[]
                for side,sign in [('basal',-1),('apical',1)]:
                    used=[p for p in r if sign*p['offset']>=0]
                    x=np.array([abs(p['offset']) for p in used])
                    y=np.array([1 if p['offset']==0 else p[source] for p in used])
                    result[side+'_n_offsite']=len(used)-1
                    result[side]=None
                    if len(used)-1 >= minoff:
                        beta=(x-x.mean())@y/np.sum((x-x.mean())**2)
                        result[side]=beta
                        vals.append(beta)
                result['site_mean']=np.mean(vals) if vals else None
                fit.append(result)
            allfits.extend(fit)
            for method in ('Welch','paired','paired_ear','paired_person'):
                sides=['basal','apical']
                both=[r for r in fit if all(r[s] is not None for s in sides)]
                if method=='Welch':
                    a,b=([r[s] for r in fit if r[s] is not None] for s in sides)
                    test=stats.ttest_ind(a,b,equal_var=False)
                else:
                    if method!='paired':
                        def key(r):
                            return r['ear'] if method=='paired_ear' else r['ear'][:-1]
                        both=[{s:np.mean([r[s] for r in both if key(r)==j]) for s in sides}
                              for j in sorted({key(r) for r in both})]
                    a,b=([r[s] for r in both] for s in sides)
                    test=stats.ttest_rel(a,b)
                ci=test.confidence_interval()
                tests.append(dict(source=source,min_offsite=minoff,method=method,
                    n_basal=len(a),n_apical=len(b),mean_basal=np.mean(a),mean_apical=np.mean(b),
                    difference=np.mean(a)-np.mean(b),ci95_lo=ci.low,ci95_hi=ci.high,
                    t=test.statistic,df=test.df,p=test.pvalue))
    save('slopes',allfits)
    save('tests',tests)

if __name__=='__main__':
    ims=read_images()
    axes=calibrate(ims)
    pts=compare(digitize(ims,axes),axes)
    summarize(pts)
    joint_check(pts,axes)
    slopes(pts)
