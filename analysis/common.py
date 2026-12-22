import csv
from pathlib import Path
import numpy as np

labels = 'LR1 LR2 SD1 SD2 HR1 HR2'.split()
ears = 'S1L S1R S2L S2R S4L S5L S6R S7R S9L S10L S10R S12L'.split()

def save(name, header, vals):
    with Path('results',name+'.csv').open('w',newline='') as h:
        out=csv.writer(h,lineterminator='\n')
        out.writerow(header.split())
        for row in vals:
            assert len(row)==len(header.split()), (name,row)
            out.writerow(['' if isinstance(x,float) and np.isnan(x) else
                          f'{x:.11g}' if isinstance(x,float) else x for x in row])

def rows(file):
    with open(file) as h:
        return list(csv.reader(h))[1:]
