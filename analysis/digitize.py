"""Pixel coordinates are zero-based. See FIGURE_AUDIT.md for calibration and limits."""
from common import *
from PIL import Image
from scipy.signal import correlate
from scipy.ndimage import label,find_objects

def gray(i):
    return np.asarray(Image.open(f'data/fig{i}.jpg').convert('L'))
def run(v):
    start=np.flatnonzero(np.diff(np.r_[0,v.astype(int),0])==1)
    end=np.flatnonzero(np.diff(np.r_[0,v.astype(int),0])==-1)-1
    return [(i,j) for i,j in zip(start,end) if j-i>=3]

def speech():
    # Horizontal bar strokes are centered on the recorded score.
    img=gray(6)
    values=[]; coords=[]; means=[]
    for i,ear in enumerate(ears+['Mean']):
        line=[ear]
        for k,(y0,scale) in enumerate([(1005.4,24),(2683,1200/105)]):
            for j in [-1,0,1]:
                x=round(409.5+236.55*i+j*52.6)
                if j==1 and i not in [4,6,7,9,10,11,12]:
                    line.append(np.nan)
                    continue
                ink=np.median(img[:,x-13:x-4],axis=1)<100
                bands=[(a,b) for a,b in run(ink) if (470 if i<5 else 150)<a<1100] if not k else [
                       (a,b) for a,b in run(ink) if 1500<a<=2685]
                if i==12:
                    se=(np.mean(bands[1])-np.mean(bands[0]) if j!=-1 else bands[1][0]+3-np.mean(bands[0]))/scale
                    bands=bands[1:]
                a,b=bands[-1 if i==0 and not k else 0]
                y=(b-3 if i==0 and not k else a+3) if j==-1 else (a+b)/2
                val=(y0-y)/scale
                if k: val=min(100.,val)
                if i==1 and not k and j==0: val=0.0
                line.append(val)
                coords.append([ear,k,j+1,x,a,b,y,val])
                if i==12: means.append([k,j+1,val,se])
        if i<12: values.append(line)
    save('fig6_pixels','ear panel map x start end center estimate',coords)
    save('fig6_group','panel map mean se',means)
    save('speech','ear C_dB H_dB R_dB C_pct H_pct R_pct',values)

def exp1():
    fig1=gray(1)<100
    fig4=gray(4)<100
    seeds=rows('data/markers.csv')
    ids=list(dict.fromkeys(r[0] for r in seeds))
    out=[]; audit=[]
    # The repeated legend symbols supply independent search templates.
    for ear,site,xseed,*ys in seeds:
        i=ids.index(ear)
        j=[r[1] for r in seeds if r[0]==ear].index(site)
        xl=[212,1068,1918,2768][i%4]
        yt=[77.5,1052.5,2020.5][i//4]
        yc=[1308,1396,1484,1577,1665,1753,1846,1934,2027,2115,2209][i]
        patch=fig4[yc-36:yc+37,3422-36:3422+37].astype(float)
        xs=[]; th=[]
        for p,y in enumerate(map(int,ys)):
            x=xl+round((p+1)*712/7)
            # Narrow center line for isolated dots, manual seeds for overlaps
            z=[(a,b) for a,b in run(fig1[:,x]) if a<=y<=b]
            yy=y
            if z:
                a,b=z[0]
                if abs((b-a)-[39,31,41][j])<=2 and abs((a+b)/2+[0,0,7][j]-y)<=3:
                    yy=(a+b)/2+[0,0,7][j]
            v=-5-(yy-yt)/31.78
            x0=int(xseed)+1688*(p%2)
            yt4=43+1225*(p//2)
            y0=max(70,round(yt4-(v+5)*48.45))
            roi=fig4[y0-70:y0+71,x0-56:x0+57].astype(float)
            sim=correlate(roi,1.1*patch-0.1,mode="valid")-0.32*((np.arange(69)[:,None]+y0-34-yt4+(v+5)*48.45)**2)
            iy,ix=np.unravel_index(sim.argmax(),sim.shape)
            cx=x0+ix-20; cy=y0+iy-34
            s=(cx-[374.5,2062][p%2])/875-1
            v4=-5-(cy-yt4)/48.45
            xs.append(s);th.append(v)
            audit.append([ear,site,labels[p],x,yy,v,cx,cy,s,v4,v4-v,sim.max()/patch.sum()])
        out.append([ear,site,np.median(xs),*th])
    save('sites','ear site slope '+' '.join(labels),out)
    save('fig14_pixels','ear site stim x1 y1 threshold x4 y4 slope threshold4 difference template_score',audit)

if __name__=='__main__':
    speech()
    exp1()

def thresholds():
    A=gray(5)
    values=[]
    # Tick position of first labeled value, its magnitude and pixels per dB.
    axes=[(106,5,109.1),(125.5,10,102.8),(145.5,10,66),(64.5,8,60.9),
          (1117.5,12,91.9),(1048.5,10,79.3),(1080,11,125.1),(1047.5,11,94.6),
          (2010,7,122.6),(2109.5,7.5,215.6),(2064.5,10,62.55),(2012,6,71.55)]
    # Match a marker disk by dark outer rim and bright exterior to avoid lines.
    y,x=np.mgrid[-25:26,-25:26]
    dist=np.hypot(y,x)
    filt=np.where((dist>=13)&(dist<=17),1,np.where(dist>=22,-.6,0))
    for i,ear in enumerate(ears):
        x0=[197.5,1053.5,1903.5,2753.5][i%4]
        top=[63.5,1038.5,2006.5][i//4]
        t,ref,scale=axes[i]
        for e in range(1,23):
            if (ear,e) in [('S9L',1),('S9L',15),('S10L',9),('S10L',10)]: continue
            u=round(x0+30.96*e)
            v=round(top)
            zone=A[v:v+731,u-31:u+32]
            if ear=="S4L" and 5<=e<=16: zone=zone[:390]
            score=correlate((zone<100).astype(float),filt,mode='valid')
            j,k=np.unravel_index(score.round(5).argmax(),score.shape)
            cx=u+k-6; cy=v+j+25
            center=np.median(A[cy-6:cy+7,cx-6:cx+7])
            square=min(max(np.mean(A[cy+d,cx-26:cx+27]<100) for d in range(c-6,c+7)) for c in [-29,29])
            values.append([ear,e,cx,cy,center,square,int(center>80),int(square>.87),-ref-(cy-t)/scale,score.max()])
    save('array','ear site x y center_gray border_fraction high_symbol square_symbol dB match',values)
if __name__=='__main__': thresholds()
