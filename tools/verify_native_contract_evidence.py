"""Verify a standalone native34 evidence packet against an external SHA-256 pin.

This checks transport/inventory integrity only. It does not replay behavior or
close any original research study. No archive member is extracted or executed.
"""
import argparse
import hashlib
import json
from pathlib import Path,PurePosixPath
import re
import zipfile


def sha(raw):return hashlib.sha256(raw).hexdigest()


def verify(path,expected):
    if not isinstance(expected,str) or not re.fullmatch('[0-9a-f]{64}',expected):raise ValueError('Require the published complete SHA-256')
    path=Path(path)
    if path.stat().st_size>256*1024*1024:raise ValueError('Evidence archive exceeds 256 MiB transport limit')
    digest=hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b''):digest.update(chunk)
    if digest.hexdigest()!=expected:raise ValueError('Outer SHA-256 mismatch')
    with zipfile.ZipFile(path) as archive:
        infos=archive.infolist();names=[i.filename for i in infos]
        if len(names)!=len(set(names)):raise ValueError('Duplicate archive member')
        if sum(i.file_size for i in infos)>1024*1024*1024:raise ValueError('Evidence exceeds 1 GiB expanded read budget')
        for name in names:
            if not name or '\\' in name or PurePosixPath(name).is_absolute() or '..' in PurePosixPath(name).parts:
                raise ValueError('Unsafe archive member')
        if archive.testzip() is not None:raise ValueError('CRC failure')
        def unique(pairs):
            result={}
            for key,value in pairs:
                if key in result:raise ValueError('Duplicate manifest key')
                result[key]=value
            return result
        manifest=json.loads(archive.read('MANIFEST.json'),object_pairs_hook=unique)
        if manifest['schema']!='native34-evidence-manifest-v1':raise ValueError('Unknown evidence schema')
        inventory=manifest['members']
        if set(names)!=set(inventory)|{'MANIFEST.json'}:raise ValueError('Inventory mismatch')
        for name,pin in inventory.items():
            if not isinstance(pin,str) or not re.fullmatch('[0-9a-f]{64}',pin) or sha(archive.read(name))!=pin:
                raise ValueError('Member SHA-256 mismatch: '+name)
    return dict(status='PASS',outer_sha256=expected,members_verified=len(inventory),crc='PASS',behavior_replayed=False,original_research_protocols_executed=0)


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('archive',type=Path);parser.add_argument('--sha256',required=True)
    args=parser.parse_args()
    try:result=verify(args.archive,args.sha256)
    except (ValueError,OSError,KeyError,zipfile.BadZipFile) as exc:
        print(json.dumps({'status':'FAIL','error':str(exc),'behavior_replayed':False}));return 1
    print(json.dumps(result,sort_keys=True));return 0


if __name__=='__main__':raise SystemExit(main())
