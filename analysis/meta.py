"""Recalculate site-selection estimates from the Lien et al. supplement."""
from common import *
import openpyxl,hashlib,sys
from scipy.stats import t,f
def source(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='10140aadaaa25b307f3ec4ad3fa1482f3de7d2c95c952af6c679be9f30bb0900'
    ws=openpyxl.load_workbook(path,data_only=True)['Sheet1']
    return [[str(i),r[0],r[5]]+['' if x is None else str(x) for x in (r[13],r[16],r[17],r[20])]
              for i,r in enumerate(ws.values,1) if r[9]=='Site Selection' and r[12]==1]
def main():
    a=rows('data/lien.csv')
    if len(sys.argv)>1:assert a==source(Path(sys.argv[1]))
    vals=[]
    for j,name in [(3,'noise'),(5,'quiet')]:
        for omit in [(),(10,),(14,),(10,14)]:
            chosen=[r for r in a if r[j] and int(r[0]) not in omit]
            d,n=np.array([r[j:j+2] for r in chosen],float).T
            v=(2+d**2/4)/n;w=1/v
            q=w@((d-w@d/w.sum())**2)
            tau=(q-len(n)+1)/(w.sum()-w@w/w.sum())
            u=1/(v+tau)
            m=u@d/u.sum();e=1.96/np.sqrt(u.sum())
            vals.append([name,' '.join(map(str,omit)),len(n),n.sum(),q,tau,m,m-e,m+e])
            if j==3 and not omit:
                groups=np.array([r[2] for r in chosen])
                X=(groups[:,None]==np.unique(groups)).astype(float)
                # Separate fixed inverse-variance weights for regression as in supplement.
                g=np.linalg.inv(X.T@(w[:,None]*X));b=g@(X.T@(w*d))
                df=len(d)-len(b); res=w@((d-X@b)**2);se=np.sqrt(np.diag(g)*res/df)
                F=((q-res)/(len(b)-1))/(res/df)
                save('lien_wls','measure mean se t df p omnibus_F omnibus_p',
                  [[key,val,s,val/s,df,2*t.sf(abs(val/s),df),F,f.sf(F,len(b)-1,df)]
                    for key,val,s in zip(np.unique(groups),b,se)])
    save('lien_pool','endpoint omit_sheet_rows studies nominal_n Q tau2 gain lo hi',vals)
if __name__=='__main__':main()
