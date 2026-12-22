"""Offline rebuild in a temporary directory. Fail closed on changed results."""
from pathlib import Path
import hashlib,os,shutil,tempfile,subprocess as sp,sys,re,importlib.metadata as meta
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
if not __debug__ or os.environ.get('PYTHONOPTIMIZE'):raise SystemExit('Disable Python optimization.')
def run(*a,cwd=ROOT,env=None):
    sp.run(a,cwd=cwd,env=env,check=True)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def files():
    return sorted(p for p in Path('.').rglob('*') if p.is_file() and
        not set(p.parts)&{'.git','.venv','__pycache__','.lake','SHA256SUMS'})
def manifest():
    return ''.join(f'{digest(p)}  {p}\n' for p in files())
def verify():
    assert Path('SHA256SUMS').read_text()==manifest(),'unexpected, missing or modified file'
    for p in files():
        if p.suffix!='.md':continue
        for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            if link.startswith(('https://','http://','#')):continue
            assert (p.parent/link.split('#')[0]).exists(),(p,link)
    for line in Path('requirements.txt').read_text().splitlines():
        package,pin=line.split('==')
        assert meta.version(package)==pin,package
    print('File inventory, local links and package versions match.',flush=True)
def challenge(temp,env):
    for name,old,new,script in [
      ('data/readers/A.csv','10.76','10.77','integrity'),
      ('results/R.csv','GLM.LR1.coef','GLM.LR1.coefX','compare'),
      ('results/maps.csv','False','BROKEN','validate'),
      ('results/constructed.csv','12.56089','11.56089','validate')]:
        p=temp/name
        original=p.read_bytes()
        assert old.encode() in original
        p.write_bytes(original.replace(old.encode(),new.encode()))
        r=sp.run([sys.executable,'-B',f'analysis/{script}.py'],cwd=temp,env=env,capture_output=True)
        assert r.returncode!=0 and b'AssertionError' in r.stderr, name
        p.write_bytes(original)
    run(sys.executable,'-B','analysis/validate.py',cwd=temp,env=env)
    print('Four changed records rejected. Restored controls passed.',flush=True)
def main():
    if '--seal' in sys.argv:
        Path('SHA256SUMS').write_text(manifest());return
    verify()
    run(sys.executable,'-B','formal/replay.py','--quick')
    with tempfile.TemporaryDirectory() as td:
        t=Path(td);env=dict(os.environ,MPLCONFIGDIR=str(t/'mpl'),PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='0')
        for part in ['analysis','data']:shutil.copytree(part,t/part)
        run('bash','analysis/run.sh',cwd=t,env=env)
        for sub in ['results','figures']:
            expected={p.name:digest(p) for p in Path(sub).iterdir()}
            got={p.name:digest(p) for p in (t/sub).iterdir()}
            assert expected==got,[k for k in set(expected)|set(got) if expected.get(k)!=got.get(k)]
            print(f'{len(got)} {sub} files identical byte for byte.',flush=True)
        if '--challenge' in sys.argv:challenge(t,env)
    if '--full' in sys.argv:run(sys.executable,'-B','formal/replay.py')
    elif '--compile-only' in sys.argv:run(sys.executable,'-B','formal/replay.py','--compile-only')
    verify()
    print('All requested checks passed.',flush=True)
if __name__=='__main__':main()
