"""Optional intake only. No normalization of unaudited cells or invented schema."""
from pathlib import Path
import hashlib,json,sys,openpyxl

def inspect(p):
    info=json.loads(Path('data/dryad_files.json').read_bytes())['_embedded']['stash:files'][0]
    if p.stat().st_size!=info['size'] or hashlib.md5(p.read_bytes(),usedforsecurity=False).hexdigest()!=info['digest']:
        raise ValueError('File differs from Dryad 58090 metadata')
    val=openpyxl.load_workbook(p,data_only=True)
    src=openpyxl.load_workbook(p,data_only=False)
    if len(src.sheetnames)!=2 or src.sheetnames!=val.sheetnames:raise ValueError('Check sheet names and count')
    print('Intake only. No cell alignment or scientific validation implied.')
    print(hashlib.sha256(p.read_bytes()).hexdigest())
    for s in src:
        cells=[c for row in s for c in row if c.value is not None]
        forms=[c for c in cells if c.data_type=='f']
        print(s.title,s.calculate_dimension(),s.sheet_state,len(cells),'nonempty,',len(forms),'formulas')
        print('Uncached formulas:',[c.coordinate for c in forms if val[s.title][c.coordinate].value is None])
        print('Error cells:',[c.coordinate for c in cells if val[s.title][c.coordinate].data_type=='e'])
if __name__=='__main__':inspect(Path(sys.argv[1]))
