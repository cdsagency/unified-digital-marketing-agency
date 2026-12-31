#!/usr/bin/env python3
"""Local-only agency control plane; Python 3.10+, standard library."""
from pathlib import Path
import argparse, json, re, sys, shutil, math
ROOT=Path(__file__).resolve().parent
CAT=ROOT/'catalog.json'
def catalog():
    return json.loads(CAT.read_text())
def client_dir(client):
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,62}",client):raise ValueError("client ID must be 1–63 lowercase alphanumeric/hyphen characters")
    base=ROOT/'clients'
    target=base/client
    if base.is_symlink() or target.is_symlink():raise ValueError("symlinked client paths are refused")
    if not target.resolve().is_relative_to(base.resolve()):raise ValueError("client path escapes workspace")
    return target
def init(client):
    p=client_dir(client)
    p.mkdir(parents=True,exist_ok=False)
    for name in ['brief','evidence','strategy','drafts','approvals','reports']:(p/name).mkdir()
    shutil.copyfile(ROOT/'templates/client-brief.json',p/'brief'/'client.json')
    return p
def route(query):
    rows=catalog()
    q=query.lower().strip()
    exact=[r for r in rows if r['id']==q]
    if exact:return exact
    group=[r for r in rows if r['group']==q]
    if group:return group
    tokens=set(re.findall(r'[a-z0-9]+',q))
    ranked=[(len(set(r['id'].split('-'))&tokens),r) for r in rows]
    return [r for n,r in sorted(ranked,key=lambda x:(-x[0],x[1]['id'])) if n>0][:12]
def score(items):
    """Separate observed performance from coverage. Missing checks never equal failures."""
    if not isinstance(items,list) or not items:raise ValueError("provide a nonempty list of checks")
    total=observed=earned=0.0; seen=set()
    for i in items:
        key=i['id']; weight=i['weight']; status=i['status']
        if not isinstance(key,str) or not key or key in seen or not isinstance(weight,(int,float)) or isinstance(weight,bool) or weight<=0 or not math.isfinite(weight):raise ValueError("invalid ID or weight")
        seen.add(key)
        if status not in ('pass','partial','fail','missing','na'):raise ValueError("invalid status")
        if status=='na':
            if not i.get('reason'):raise ValueError("na requires reason")
            continue
        total+=weight
        if status=='missing':continue
        if not i.get('evidence'):raise ValueError("observed check requires evidence")
        observed+=weight
        earned+=weight*{'pass':1,'partial':.5,'fail':0}[status]
    return {'observed_score':round(100*earned/observed,2) if observed else None,'coverage':round(100*observed/total,2) if total else None,'lower_bound':round(100*earned/total,2) if total else None,'upper_bound':round(100*(earned+total-observed)/total,2) if total else None,'observed_weight':observed,'applicable_weight':total}
def verify():
    rows=catalog(); errors=[]
    ids=[r['id'] for r in rows]
    if len(ids)!=len(set(ids)):errors.append('duplicate canonical IDs')
    def ref(p):
        if not p or not (ROOT/p).resolve().is_relative_to(ROOT) or not (ROOT/p).is_file():errors.append('invalid reference '+str(p))
    for r in rows:
        for p in [r['primary'],*r['complements']]:ref(p)
    for f in json.loads((ROOT/'provenance/file-disposition.json').read_text()):
        if f['destination']:ref(f['destination'])
        if f.get('additional_destination'):ref(f['additional_destination'])
    for s in json.loads((ROOT/'provenance/skill-disposition.json').read_text()):
        if s['canonical'] not in ids:errors.append('missing route '+s['canonical'])
    return errors
def install(host):
    """Install only original wrapper skills into this repository, not home or external dirs."""
    directory=ROOT/('.agents' if host=='codex' else '.claude')
    dest=directory/'skills'
    if directory.is_symlink() or dest.is_symlink():raise ValueError('symlinked install path')
    src=ROOT/'skills'
    conflicts=[x.name for x in src.iterdir() if (dest/x.name).exists() or (dest/x.name).is_symlink()]
    if conflicts:raise ValueError('existing skills; refusing overwrite: '+', '.join(conflicts))
    dest.mkdir(parents=True,exist_ok=True)
    for x in src.iterdir():
        if x.is_dir():shutil.copytree(x,dest/x.name)
    return dest
def cli():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='cmd',required=True)
    a=sub.add_parser('init');a.add_argument('client')
    a=sub.add_parser('route');a.add_argument('query')
    a=sub.add_parser('score');a.add_argument('checks',type=Path)
    a=sub.add_parser('install-local');a.add_argument('host',choices=['codex','claude'])
    sub.add_parser('verify')
    args=p.parse_args()
    try:
        if args.cmd=='init':print(init(args.client))
        elif args.cmd=='route':print(json.dumps(route(args.query),indent=2))
        elif args.cmd=='score':print(json.dumps(score(json.loads(args.checks.read_text())),indent=2))
        elif args.cmd=='install-local':print(install(args.host))
        elif args.cmd=='verify':
            errors=verify();print(json.dumps({'valid':not errors,'errors':errors},indent=2))
            return int(bool(errors))
    except (ValueError, KeyError, OSError, TypeError) as e:
        print(str(e),file=sys.stderr);return 2
    return 0
if __name__=='__main__':raise SystemExit(cli())
