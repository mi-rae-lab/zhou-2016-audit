from common import *
from compare import table,main as compare
from integrity import check_print
from speech import fset
from maps import feasible,greedy
from scipy.stats import f
import re,json

def invariant():
    check_print()
    assert len(table('array'))==260
    maps=table('maps')
    assert sum(r['exact_set']=='True' for r in maps)==6
    assert all(r['witness_match']=='True' for r in maps)
    assert [r['ear'] for r in maps if r['random_valid']=='False']==['S7R']
    assert sum(int(r['overlap'] or 0) for r in maps)==4
    assert not feasible([1,2,10,16,18]) and greedy([2,1,3,4,6,8,10])==[2,4,6,8,10]
    assert len(table('masking_points'))==141 and len(table('sites'))==24
    assert [r['stim'] for r in table('glm')[:6] if float(r['bonf6'])<.05]==labels[:4]
    assert sum(r['nearest']=='none' for r in table('tails'))==3
    assert all(r['truncate']=='all' for r in table('tails'))
    assert max(float(r['bonf15']) for r in table('pearson'))<.05
    assert max(abs(float(r['r'])-float(r['printed'])) for r in table('pearson'))<.01
    assert all(abs(float(r['se'])-float(r['fig_se']))<.03 for r in table('group_check'))
    for u,goal,ff,px in [('dB',4.01,[7.02,10.76,.943],.07),('pct',11.14,[6.22,9.18,.733],4.18)]:
        a=[r for r in table('constructed') if r['unit']==u]
        val=np.array([[float(r[k] or 'nan') for k in 'CHR'] for r in a])
        orig=np.array([[float(r[k+'_'+u] or 'nan') for k in 'CHR'] for r in table('speech')])
        assert np.array_equal(np.isnan(val),np.isnan(orig))
        assert np.nanmax(abs(val-orig))*(24 if u=='dB' else 1200/105)<px
        assert np.max(abs(fset(val[np.isfinite(val[:,2])])-ff))<1e-6
        assert abs(abs(np.mean(val[:,0]-val[:,1]))-goal)<1e-7
        assert all(float(r['gain'])>0 for r in table('per_ear') if r['unit']==u and r['contrast']=='RH6')
    a=table('grid_search')
    assert any(r['den']=='6' and r['px']=='4' and r['rule']=='union' and int(r['common_matrices'])==262144 and int(r['common_all_F'])==0 for r in a)
    assert len(table('lien_pool'))==8
    print('Source checks and numerical controls passed.')
if __name__=='__main__':invariant();compare()
