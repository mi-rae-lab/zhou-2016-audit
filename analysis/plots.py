"""Rebuild original audit visualizations in English from analysis tables."""
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MultipleLocator
from compare import table
from common import *

ink='#172f43';teal='#00796c';blue='#37669b';gold='#b44c20';gray='#637484';grid='#dae3e9'
plt.rcParams.update({'font.size':11,'font.family':'DejaVu Sans','text.color':ink,'axes.labelcolor':ink,
  'xtick.color':gray,'ytick.color':ink,'axes.titlecolor':ink,'axes.titleweight':'bold','axes.spines.top':False,
  'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':grid,'ytick.major.size':0})
def make(fig,title,subtitle,foot,out):
    fig.text(.03,.955,title,ha='left',va='top',fontsize=20,weight='bold')
    fig.text(.03,.885,subtitle,ha='left',va='top',fontsize=11.3,color=gray)
    fig.text(.03,.035,foot,ha='left',va='bottom',fontsize=9.6,color=gray)
    fig.savefig('figures/'+out+'.png',dpi=155,facecolor='white')
    plt.close(fig)

def forest():
    fig,axs=plt.subplots(1,2,figsize=(12,6.7))
    fig.subplots_adjust(left=.265,right=.975,top=.755,bottom=.18,wspace=.16)
    wanted=[('CH12','ears'),('CH12','people'),('CH6','ears'),('CH6','people'),
            ('CR6','ears'),('CR6','people'),('RH6','ears'),('RH6','people')]
    names=['High vs clinical   ·   12 ears','9 people','High vs clinical   ·     6 ears','5 people',
           'Random vs clinical   ·     6 ears','5 people','High vs random   ·     6 ears','5 people']
    yy=[10,9,7,6,4,3,1,0]
    for j,(task,ax) in enumerate(zip(['dB','pct'],axs)):
        ax.set_title(['CUNY in noise  /  dB','TIMIT in quiet  /  percentage points'][j],loc='left',pad=12,fontsize=12)
        ax.set_xlim([(-12,17),(-26,34)][j])
        ax.set_ylim(-.8,10.8)
        ax.set_yticks(yy,names if not j else ['']*8)
        ax.xaxis.set_major_locator(MultipleLocator([5,10][j]))
        ax.grid(axis='x',color=grid,lw=.8)
        ax.axvline(0,color=ink,lw=1.15)
        for i,(con,mode) in enumerate(wanted):
            d=next(r for r in table('speech_summary') if r['level']==mode and r['unit']==task and r['contrast']==con)
            m,l,h=[float(d[v]) for v in ['mean','lo','hi']]
            color=gold if con=='CR6' else blue if con=='RH6' else teal
            y=yy[i]
            ax.plot([l,h],[y,y],lw=2,color=color,solid_capstyle='round')
            ax.plot(m,y,'o' if i%2==0 else 'D',mec=color,mfc=color if not i%2 else 'white',ms=7,mew=1.7)
            for k in (2,5,8):ax.axhline(k,color=grid,lw=.2)
        ax.set_xlabel('Gain for first map →',labelpad=7)
    make(fig,'Acute speech gains depend on the comparison',
        'Means and 95% paired t intervals from Figure 6. Open diamonds give each person equal weight after averaging ears.',
        'High = five high-threshold sites off. Positive values favor the first map. The six-ear subset includes both ears of S10.\nSource   Zhou (2016), Figure 6  •  Digitized estimates, unadjusted intervals. Reading error is assessed separately.', 'speech')

def rank():
    fig,axs=plt.subplots(1,2,figsize=(12,6.4))
    fig.subplots_adjust(left=.09,right=.97,top=.735,bottom=.23,wspace=.38)
    ax=axs[0]
    x=np.array([[float(r[k]) for k in ('LR2','slope')] for r in table('sites')])
    e=np.array([r['ear'] for r in table('sites')])
    for i,u in enumerate(dict.fromkeys(e)):
        xy=x[e==u]-x[e==u].mean(0)
        xy=xy[np.argsort(xy[:,0])]
        ax.plot(*xy.T,'o-',color=blue if len(xy)>2 else '#89a6b6',ms=6,alpha=.88,lw=1.25)
    line=np.array([-5.5,5.5])
    ax.plot(line,line*float(table('glm')[1]['coef']),color=teal,lw=2.7)
    ax.axhline(0,color=grid,zorder=-1);ax.axvline(0,color=grid,zorder=-1)
    ax.set_xlabel('80 pps threshold, centered in ear (dB)',labelpad=10)
    ax.set_ylabel('Centered masking slope (per mm)')
    ax.set_title('24 sites in 11 ears',loc='left',pad=12)
    ax=axs[1]
    for i,r in enumerate(table('validation')):
        color=teal if i==1 else blue
        a,b,c=[float(r[q]) for q in ['boot_lo','r_within','boot_hi']]
        ax.plot([a,c],[5-i]*2,color=color,lw=2)
        ax.plot(b,5-i,'o',color=color,ms=8)
        ax.text(1.01,5-i,f'{b:.2f}',va='center',fontsize=10,color=color)
    ax.set_yticks(range(5,-1,-1),['40 / 250','80 / 250','640 / 15.625','640 / 31.25','640 / 250','900 / 500'])
    ax.set_ylim(-.55,5.55);ax.set_xlim(0,1.10)
    ax.grid(axis='x',color=grid,lw=.8)
    ax.set_xlabel('Correlation after centering in each ear',labelpad=10)
    ax.set_title('Rate (pps) / duration (ms)',loc='left',pad=12)
    make(fig,'Higher thresholds usually accompany shallower slopes',
         'Left, each line connects sites in one ear. Green shows the fitted common slope. Right, 95% person bootstrap intervals.',
         'Each interval resamples nine people with both ears retained where available. Each low rate orders 13 of 15 pairs in line with masking.\nSource   Zhou (2016), Figures 1 and 4  •  Digitized estimates. Overlapping intervals alone do not test differences.', 'thresholds')

def maps():
    fig,ax=plt.subplots(figsize=(12,6.6))
    fig.subplots_adjust(left=.09,right=.97,top=.755,bottom=.20)
    for i,r in enumerate(table('maps')):
        y=11-i
        for j in range(1,23):
            has=lambda col:str(j) in r[col].split()
            off=has('off_inferred');h=has('observed');rnd=has('random')
            if rnd:ax.plot(j,y,'s',ms=15,mec=gold,mew=1.8,mfc='white')
            ax.plot(j,y,'x' if off else 'o',ms=8 if h or off else 5,color=ink if off else teal if h else '#b7c8d2')
    ax.set_xticks(range(1,23));ax.set_xlim(.4,22.6)
    ax.set_yticks(range(11,-1,-1),ears);ax.set_ylim(-.55,11.55)
    ax.tick_params(axis='x',length=0,labeltop=True,labelbottom=False,pad=5)
    ax.axhspan(3.55,4.45,color='#fff1e6',zorder=-2)
    ax.set_frame_on(False)
    handles=[Line2D([],[],color=c,marker=m,ls='',mfc='white' if m=='s' else c,ms=9) for c,m in [(teal,'o'),(gold,'s'),(ink,'x'),('#b7c8d2','o')]]
    ax.legend(handles,['High-threshold removal','Random removal','No marker in source','Other measured site'],ncol=4,frameon=False,
              loc='upper center',bbox_to_anchor=(.5,-.035),fontsize=10)
    make(fig,'The maps share four removals across the six control ears',
         'Contact number increases from basal to apical. S7R has adjacent random symbols at 1 and 2, highlighted by row.',
         'Source   Zhou (2016), Figure 5  •  The symbols indicate reported site choices. Actual programming files were unavailable.', 'maps')
forest();rank();maps()
