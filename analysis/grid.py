"""Exact conditional checks of the SRT score lattice. See GRID.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, islice
from math import ceil, floor, prod
import csv
import numpy as np
from common import ears, save

# Coordinates and hand-coded zero from digitize.speech, before CSV float rounding.
def read_centers():
    with open('results/fig6_pixels.csv') as stream:
        scores = {}
        for r in csv.DictReader(stream):
            k = r['ear'], 'CHR'[int(r['map'])]
            if k[0] == 'Mean' or r['panel'] != '0':
                continue
            x = (Q('1005.4') - Q(r['center'])) / 24
            if k == ('S1R', 'H'):
                x = Q(0)
            assert abs(x - Q(r['estimate'])) < Q(1, 10**8)
            assert k not in scores
            scores[k] = x
    complete = [e for e in ears if (e, 'R') in scores]
    rest = [e for e in ears if (e, 'R') not in scores]
    keys = [(e, j) for e in complete for j in 'CHR'] + [(e, j) for e in rest for j in 'CH']
    assert len(complete) == len(rest) == 6 and set(keys) == set(scores)
    return keys, [scores[k] for k in keys]

def tests(z):
    """Rows of 18 integer grid units. Return F as three numerator/denominator columns."""
    w = z.reshape(-1, 6, 3)
    # All int64 intermediates are safe, including comparisons below. Even
    # 2000 * 5 * 3 * 3 * (6 * 500)^2 is below 10^12.
    assert np.abs(w).max() <= 500
    col = w.sum(1)
    total = col.sum(1)
    m = 3 * (col**2).sum(1) - total**2                 # 18 * SS_map
    e = 18 * (w**2).sum((1,2)) - 6 * (w.sum(2)**2).sum(1) - m  # 18 * SS_error
    diff = w[:, :, :1] - w[:, :, 1:]
    s = diff.sum(1)
    n = 5 * np.column_stack((m, s**2))
    d = np.column_stack((e, 6 * (diff**2).sum(1) - s**2))
    assert (d > 0).all()
    return n, d, s[:,0]

def inspect_bins(n, d, value, scale):
    """value/scale is printed, one unit is 1/scale. All comparisons are integral."""
    offset = n * scale - value * d
    nearest = 2 * abs(offset) <= d
    trunc = (offset >= 0) & (offset < d)
    return nearest, trunc, nearest | trunc

def grid_choices(x, den, px):
    return [range(ceil(den * (v - Q(px,24))), floor(den * (v + Q(px,24))) + 1) for v in x]

def enumerate_grid(x, den, px):
    opts = grid_choices(x, den, px)
    complete_n, other_n = [prod(map(len, a)) for a in (opts[:18],opts[18:])]
    # The other six ears enter only via their aggregate change.
    sums = Counter(sum(a[::2]) - sum(a[1::2]) for a in product(*opts[18:]))
    assert sum(sums.values()) == other_n
    count = np.zeros((3, 6), dtype=np.int64)
    it = product(*opts[:18])
    checked = 0
    while (batch := list(islice(it, 16384))):
        n, d, ch = tests(np.array(batch, dtype=np.int64))
        checked += len(batch)
        matches = inspect_bins(n, d, np.array([702, 1076, 943]), np.array([100, 100, 1000]))
        unique, inv = np.unique(ch, return_inverse=True)
        means = np.array([[sum(freq for v, freq in sums.items()
                          if inspect_bins(int(t)+v, 12*den, 401, 100)[i]) for t in unique]
                          for i in range(3)], dtype=np.int64)
        for i, ok in enumerate(matches):
            together = ok.all(1)
            count[i,:3] += ok.sum(0)
            count[i,3] += together.sum()
            weights = means[i,inv]
            count[i,4] += weights.sum()
            count[i,5] += weights[together].sum()
    assert checked == complete_n
    for rule, counts in zip(('nearest','truncate','union'),count):
        yield [den, px, rule, complete_n, other_n, complete_n * other_n, *counts]

def main():
    keys, x = read_centers()
    individual, summary, grids = [], [], []
    for den in range(2,13):
        # One closest candidate, breaking exact halves toward the even integer.
        snap = [round(v*den) for v in x]
        residual = [24 * (Q(t,den) - v) for t,v in zip(snap,x)]
        n,d,_ = tests(np.array([snap[:18]], dtype=np.int64))
        f = [Q(int(a),int(b)) for a,b in zip(n[0], d[0])]
        mean = Q(sum(t if j == 'C' else -t if j == 'H' else 0
                     for t,(_,j) in zip(snap,keys)), 12*den)
        summary.append([den, sum(abs(v)<=1 for v in residual), float(sum(map(abs,residual))/30),
                        float(max(map(abs,residual))), mean, *f, float(mean), *map(float,f)])
        if den in (6,7):
            for (ear,j),v,t,r in zip(keys,x,snap,residual):
                individual.append([den,ear,j,v,t,Q(t,den),float(r)])
            for px in range(1, 5 if den == 6 else 4):
                grids.extend(enumerate_grid(x,den,px))
    save('grid_snap','den within_1px mean_abs_px max_abs_px mean_exact F_map_exact F_CH_exact F_CR_exact mean F_map F_CH F_CR',summary)
    save('grid_cells','den ear map figure_dB exact_grid_index snapped_dB signed_delta_px',individual)
    save('grid_search','den px rule common_matrices other_matrices tables common_map common_CH common_CR common_all_F tables_mean tables_all_four',grids)

if __name__ == '__main__':
    main()
