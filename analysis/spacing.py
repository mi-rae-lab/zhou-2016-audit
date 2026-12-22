"""Sensitivity of Zhou's Figure 3 slopes to a published CI512 contact layout.

Run from the repository root after masking.py and generation of sites.csv.
No participant-specific distances are claimed. See SPACING.md.
"""
import csv
from pathlib import Path
import numpy as np
from scipy import stats

ROOT = Path("results")
# Peters et al., Audiol Neurotol 2019, p. 41 Table 2. DOI 10.1159/000499154.
# Cumulative distance in mm from E1 center to E1, E2, ..., E22.
PETERS = np.array([0, .81, 1.54, 2.24, 2.93, 3.58, 4.21, 4.82, 5.41,
                   5.98, 6.55, 7.10, 7.62, 8.14, 8.63, 9.11, 9.59,
                   10.05, 10.51, 10.91, 11.31, 11.70])
# Cross-check against the adjacent contact intervals in the same table.
assert np.allclose(np.diff(PETERS), [.81,.73,.70,.69,.65,.63,.61,.59,.57,
                   .57,.55,.52,.52,.49,.48,.48,.46,.46,.40,.40,.39])
# Devices as listed for Experiment 1 in Zhou Table 1 (p. 4).
DEVICE = {"S1L":"CI24R(CS)", "S1R":"CI24RE(CA)", "S2L":"CI24RE(CA)",
          "S2R":"CI24RE(CA)", "S5L":"CI512", "S6R":"CI24RE(CS)",
          "S7R":"CI24RE(CS)", "S8R":"CI24RE(CS)", "S9L":"CI24RE(CS)",
          "S10R":"CI24RE(CS)", "S12L":"CI24RE(CS)"}

def read(name):
    with (ROOT / f"{name}.csv").open(newline="") as f:
        return list(csv.DictReader(f))

def write(name, rows):
    with (ROOT / f"spacing_{name}.csv").open("w",newline="") as f:
        wr = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        wr.writeheader()
        for row in rows:
            wr.writerow({k:(f"{v:.10g}" if isinstance(v,(np.floating,float)) else v)
                         for k,v in row.items()})

def fits(pts, published, axis, source, cutoff):
    result=[]
    for (ear,e),group in pts.items():
        if ear=="S1L" and axis=="omit_S1L":
            continue
        equal = ear=="S1L" and axis=="S1L_075"
        layout = np.arange(22)*.75 if equal else PETERS
        rec=dict(axis=axis, source=source, min_offsite=cutoff,ear=ear,probe=e,
                 device=DEVICE[ear],layout="uniform_075" if equal else "CI512",
                 fig4_per_mm=published[ear,e])
        keep=[]
        for side,sign in (("basal",-1),("apical",1)):
            selected=[p for p in group if sign*int(p["offset"])>=0]
            rec[side+"_offsite"]=len(selected)-1
            rec[side]=None
            if len(selected)<=cutoff:
                continue
            x=np.array([abs(layout[int(p['masker'])-1]-layout[e-1]) for p in selected])
            y=np.array([float(p[source]) if int(p["offset"]) else 1. for p in selected])
            # Intercept and slope fitted freely. No constraint to pass through (0,1).
            slope=np.linalg.lstsq(np.c_[np.ones(len(x)),x],y,rcond=None)[0][1]
            keep.append(slope)
            rec[side]=slope
        assert keep
        rec["mean_per_mm"]=np.mean(keep)
        rec["residual"]=rec["mean_per_mm"]-rec["fig4_per_mm"]
        result.append(rec)
    return result

def compare(rows):
    eps=np.array([r["residual"] for r in rows])
    w=rows[int(np.argmax(abs(eps)))]
    xy=np.array([[r["fig4_per_mm"],r["mean_per_mm"]] for r in rows])
    return dict(n=len(rows),mean_abs=np.mean(abs(eps)),median_abs=np.median(abs(eps)),
                rmse=np.mean(eps**2)**.5,max_abs=max(abs(eps)),max_ear=w["ear"],
                max_probe=w["probe"],r=np.corrcoef(xy.T)[0,1])

def contrast(rows,unit):
    sides=["basal","apical"]
    if unit=="Welch":
        a,b=([r[s] for r in rows if r[s] is not None] for s in sides)
        ans=stats.ttest_ind(a,b,equal_var=False)
    else:
        pairs={}
        for r in rows:
            if r["basal"] is None or r["apical"] is None: continue
            key={"site":(r["ear"],r["probe"]), "ear":r["ear"], "person":r["ear"][:-1]}[unit]
            pairs.setdefault(key,[]).append([r[s] for s in sides])
        a,b=np.array([np.mean(vals,axis=0) for vals in pairs.values()]).T
        ans=stats.ttest_rel(a,b)
    interval=ans.confidence_interval()
    return dict(unit=unit,n_basal=len(a),n_apical=len(b),mean_basal=np.mean(a),
                mean_apical=np.mean(b),delta=np.mean(a)-np.mean(b),
                ci_low=interval.low,ci_high=interval.high,t=ans.statistic,
                df=ans.df,p=ans.pvalue)

def main():
    pts={}
    for p in read("masking_points"):
        pts.setdefault((p["ear"],int(p["probe"])),[]).append(p)
    published={(p["ear"],int(p["site"])):float(p["slope"]) for p in read("sites")}
    assert pts.keys()==published.keys() and len(pts)==24
    assert set(ear for ear,e in pts)==set(DEVICE)
    rows, summaries, contrasts=[],[],[]
    for axis in ("CI512_all","omit_S1L","S1L_075"):
        for source in ("fig3_norm","fig2_ratio"):
            for cutoff in (1,2,3):
                head=dict(axis=axis,source=source,min_offsite=cutoff)
                sample=fits(pts,published,axis,source,cutoff)
                rows+=sample
                summaries.append({**head,**compare(sample)})
                for unit in ("Welch","site","ear","person"):
                    contrasts.append({**head,**contrast(sample,unit)})
    write("slopes",rows)
    write("summary",summaries)
    write("tests",contrasts)

if __name__=="__main__":
    main()
