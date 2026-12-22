"""Optional. Compare the original publisher PDF to all six preserved JPEGs."""
import sys,hashlib,tempfile,subprocess
from pathlib import Path
pdf=Path(sys.argv[1]).resolve()
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a481e581dde57da5d721dbd9b2de7af99154f983357fa025b4a09c023645fbad'
with tempfile.TemporaryDirectory() as td:
    subprocess.run(['pdfimages','-j',pdf,Path(td)/'f'],check=True)
    for i in range(1,7):
        assert Path(td,f'f-{6+2*i:03}.jpg').read_bytes()==Path(f'data/fig{i}.jpg').read_bytes()
print('All six JPEGs match the pinned publisher PDF.')
