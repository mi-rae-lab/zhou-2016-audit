"""Two fresh deployments, full proof payload replay, and a falsified statement."""
import hashlib,os,re,json,subprocess as sp,shutil,sys,tempfile
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
here=Path(__file__).resolve().parent
mods=['Design','Five','Laws','FiveBounds','Audit']
axioms=['Classical.choice','Quot.sound','propext']
programs=['leanchecker','leanchecker-paranoid','lean4lean','con-ron','con-leche','nanoda_bin']
rev='6be762c4573d467cf3159beda61a8e74cc269a36'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(o):return json.dumps(o,ensure_ascii=False,sort_keys=True,indent=2)+'\n'
def require(ok,msg):
    if not ok: raise RuntimeError(msg)
def sources():
    index={}
    for mod in mods+['Inventory']:
        path=here/(mod+'.lean')
        body=path.read_text()
        require(not re.search(r'\b(sorry|admit|axiom|opaque|native_decide|unsafe|extern)\b',body),mod)
        for match in re.finditer(r'^theorem (\w+)',body,re.M):
            index['Zhou.'+match[1]]=dict(source=path.name,line=body[:match.start()].count('\n')+1)
    return index

def build(folder,full):
    env=os.environ.copy()
    lock=json.loads((here/'lake-manifest.json').read_bytes())['packages']
    require(lock[0]['rev']=='58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf','mathlib version')
    if root:=env.get('AUDIT_LEAN_DEPS'):
        root=Path(root).resolve()
        sysroot=root/'lean-4.37.1-linux'
        lib=root/'mathlib4-4.37.1'
        dirs=[d/'.lake/build/lib/lean' for d in [lib,*sorted((root/'packages').iterdir())]]
        upstream=json.loads((lib/'lake-manifest.json').read_bytes())['packages']
        require({m['name']:m['rev'] for m in upstream}=={m['name']:m['rev'] for m in lock[1:]},'dependency mismatch')
    else:
        sysroot=Path(sp.check_output(['lean','--print-prefix'],text=True,cwd=here).strip())
        dirs=[(here/p).resolve() for p in sp.check_output(['lake','env','printenv','LEAN_PATH'],text=True,cwd=here).strip().split(':') if p]
        lib=here/'.lake/packages/mathlib'
        require(sp.check_output(['git','rev-parse','HEAD'],cwd=lib,text=True).strip()==lock[0]['rev'],'mathlib checkout')
    env.update(LEAN_PATH=os.pathsep.join(['.',*map(str,dirs)]),LEAN_SYSROOT=str(sysroot),
               LEAN_NUM_THREADS='3',RAYON_NUM_THREADS='2',PATH=str(sysroot/'bin')+os.pathsep+env['PATH'])
    folder.mkdir()
    log=[]
    def cmd(*args,output=None,negative=False):
        p=sp.run(args,env=env,cwd=folder,text=True,stdout=output or sp.PIPE,stderr=sp.PIPE)
        msg=((p.stdout or '')+p.stderr).replace(str(folder),'<build>').strip()
        require((p.returncode!=0)==negative,(args,p.returncode,msg[-1600:]))
        return dict(command=' '.join(args),exit=p.returncode,log=msg)
    require(cmd('lean','--githash')['log']==rev,'Lean version')
    for m in mods+['Inventory']:
        shutil.copy(here/(m+'.lean'),folder)
    for m in mods:
        log.append(cmd('lean','-DwarningAsError=true','-o',m+'.olean',m+'.lean'))
        print(folder.name,m,'OK',flush=True)
    data=sources()
    registry={}
    for line in cmd('lean','-DwarningAsError=true','Inventory.lean')['log'].splitlines():
        r=json.loads(line); name=r.pop('name')
        require(set(r['axioms'])<=set(axioms),name)
        registry[name]={**data[name],**r}
    require(data.keys()==registry.keys(),'missing theorem')
    log.append(cmd('leanchecker','--verbose','Audit'))
    bad=(folder/'Laws.lean').read_text().replace('0.01753 < tenTail x','0.01853 < tenTail x')
    (folder/'FalseBound.lean').write_text(bad)
    test=cmd('lean','-DwarningAsError=true','FalseBound.lean',negative=True)
    require('unsolved goals' in test['log'] and 'FalseBound.lean:' in test['log'],'mutation was not rejected at a proof')
    log.append(test)
    record={'lean':rev,'mathlib_lock':lock[0]['rev'],'theorems':len(data),'compile':log,
        'sources':{p.name:digest(p) for p in here.glob('*.lean')}}
    if full:
        export=folder/'proof.ndjson'
        with export.open('wb') as fd:
            log.append(cmd('leanexport','Audit','--',*sorted(data),output=fd))
        (folder/'options.json').write_text(dump(dict(use_stdin=False,export_file_path=str(export),
             num_threads=2,permitted_axioms=axioms,unpermitted_axiom_hard_error=True,
             nat_extension=True,string_extension=True)))
        jobs=[(p,'--from-export',export.name) for p in programs[:2]]+[
             ('lean4lean','--import',export.name),('con-ron','--jobs=2',export.name),
             ('con-leche','--jobs=2',export.name),('nanoda_bin','options.json')]
        with ThreadPoolExecutor(2) as pool:checks=list(pool.map(lambda job:cmd(*job),jobs))
        print(folder.name,'six export replays passed',flush=True)
        fingerprints=[]
        for n in sorted((folder/'modules.txt').read_text().splitlines()):
            if n in mods:continue
            rel=n.replace('.','/')+'.olean'
            file=next(d/rel for d in [*dirs,sysroot/'lib/lean'] if (d/rel).is_file())
            fingerprints.append(n+' '+digest(file))
        record.update(checkers=checks,export_sha256=digest(export),bytes=export.stat().st_size,
            binaries={p:digest(Path(shutil.which(p,path=env['PATH']))) for p in programs+['lean','leanexport']},
            imports=len(fingerprints),imports_sha256=hashlib.sha256('\n'.join(fingerprints).encode()).hexdigest())
    return registry,record

def archived():
    reg=json.loads((here.parent/'proof_status.json').read_bytes())
    log=json.loads((here/'replay.json').read_bytes())
    index=sources()
    require(index.keys()==reg.keys() and len(log)==2,'theorem inventory')
    for name,d in reg.items():
        require(set(d['axioms'])<=set(axioms) and all(d[k]==v for k,v in index[name].items()) and d['type'],name)
    for r in log:
        require(r['lean']==rev and r['sources']=={p.name:digest(p) for p in here.glob('*.lean')},'stale evidence')
        require([o['command'].split()[0] for o in r['checkers'] if o['exit']==0]==programs,'replay')
        require([o['exit'] for o in r['compile']]==[0]*6+[1,0],'build')
    require(log[0]['export_sha256']==log[1]['export_sha256'],'unequal exports')
    print('Archived Lean evidence:',len(reg),'theorems, 2 builds and 6 replays each')

if __name__=='__main__':
    if '--quick' in sys.argv:archived();sys.exit()
    full='--compile-only' not in sys.argv
    with tempfile.TemporaryDirectory() as t:
        with ThreadPoolExecutor(2) as pool:
            runs=list(pool.map(lambda x:build(Path(t)/x,full),'AB'))
    require(runs[0][0]==runs[1][0],'unstable registry')
    if full:require(runs[0][1]['export_sha256']==runs[1][1]['export_sha256'],'unstable export')
    if '--record' in sys.argv and full:
        (here.parent/'proof_status.json').write_text(dump(runs[0][0]))
        (here/'replay.json').write_text(dump([r[1] for r in runs]))
    else:
        require(runs[0][0]==json.loads((here.parent/'proof_status.json').read_bytes()),'registry changed')
        if full:require(runs[0][1]['export_sha256']==json.loads((here/'replay.json').read_text())[0]['export_sha256'],'export differs')
    archived()
