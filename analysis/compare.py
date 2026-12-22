"""Require agreement between all named checks. R sees shared digitized inputs only."""
from common import *
import math
def table(name):
    with open('results/'+name+'.csv') as h:return list(csv.DictReader(h))
def main():
    expected={}
    def add(key,r,cols):
        for field in cols.split():expected[key+'.'+field]=float(r[field])
    for r in table('glm'):
        if r['intercept']=='ear':add('GLM.'+r['stim'],r,'coef p_cov p_ear p_model r2 adj_r2 delta_r2')
    for r in table('pearson'):add('cor.'+r['first']+'.'+r['second'],r,'r p')
    for r in table('speech_summary'):
        if r['level']=='ears' and r['contrast']!='CH_other6':
            add('pair.'+r['unit']+'.'+r['contrast'],r,'n mean sd t df lo hi p dz')
    for r in table('omnibus'):
        if r['level']=='ears':add('rm.'+r['unit'],r,'F df1 df2 p')
    for r in table('df_grid'):
        code=r['id']; b=int(r['df2'])
        if code=='SD':
            if b!=11:continue
            key='sd.t'
        else:
            task,tag=code.split('_')
            if b not in {'all':[10],'H':[5,11],'R':[5]}[tag]: continue
            key=('dB' if task=='SRT' else 'pct')+'.'+dict(all='rm',H='CH',R='CR')[tag]
        for out,field in zip(['center','lower','upper'],['p_center','p_min','p_max']):
            expected[f'printed.{key}.df{b}.{out}']=float(r[field])
    a=rows('results/R.csv')
    assert len(expected)==len(a)==179 and {r[0] for r in a}==set(expected)
    errors=[]
    for k,v in a:
        x=float(v);y=expected[k]; errors.append(abs(x-y))
        assert math.isclose(x,y,rel_tol=2e-9,abs_tol=1e-14),(k,x,y)
    print('Python and R agree on 179 keys. Largest absolute error %.3g.'%max(errors))
if __name__=='__main__':main()
