import hashlib,json,os,subprocess,sys
from pathlib import Path
from mplpb_work import Denied
from mplpb_work.api import request
from tests.test_current_output_report import CurrentOutputTests
import mplpb_work

output=Path(sys.argv[1]);output.mkdir()
ready_bytes=b'Public synthetic Juniper fixture output for casting batch 02.\n'
def sha(raw):
    return hashlib.sha256(raw).hexdigest()
def current(test, path):
    return {'store_sha256':sha(test.store.path.read_bytes()),
            'output_sha256':sha(path.read_bytes()) if path.exists() else None,
            'mtime_ns':path.stat().st_mtime_ns if path.exists() else None,
            'fixture_setup_calls':len(test.calls)}
expected={'ready':('ready',None),'absent':('withheld','output_unavailable'),
          'changed':('withheld','output_digest_mismatch'),'legacy':('unverified','readiness_binding_unavailable')}
for condition,(status,reason) in expected.items():
    test=CurrentOutputTests()
    test.setUp()
    try:
        test.prepare()
        execution=test.execute()
        path=test.store.directory/'artifacts'/'juniper.txt'
        path.parent.mkdir()
        path.write_bytes(ready_bytes)
        stored = test.store_output(execution,path)
        if condition=='absent':
            path.unlink()
        elif condition=='changed':
            path.write_bytes(b'Prepared changed Juniper fixture bytes.\n')
        elif condition=='legacy':
            stored=test.store.record_external_receipt(test.host,receipt=execution['receipt']['id'],
                kind='STORE',artifact='Synthetic historical description',expected_head=test.store.head(test.host)['hash'])
        data=test.parameters(execution,stored)
        before=current(test,path)
        if condition in ('ready','absent'):
            credential=test.base/'host.json'
            fd=os.open(credential,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
            with os.fdopen(fd,'w') as f:json.dump({'authority_credential':test.host},f)
            command=[sys.executable,'-B','-m','mplpb_work','request',str(test.store.directory),'--credential-file',str(credential)]
            env={k:v for k,v in os.environ.items() if k not in ('PYTHONPATH','MPLPB_WORK_TOKEN')}
            if os.environ.get('MPLPB_ACCEPTANCE_INSTALLED'):
                assert Path(sys.prefix).resolve() in Path(mplpb_work.__file__).resolve().parents
                cwd=test.base
            else:
                cwd=Path(mplpb_work.__file__).resolve().parent.parent
            result=subprocess.run(command,input=json.dumps(data),text=True,capture_output=True,env=env,cwd=cwd,timeout=20)
            (output/f'{condition}.stdout').write_text(result.stdout)
            (output/f'{condition}.stderr').write_text(result.stderr)
            (output/f'{condition}.exit').write_text(str(result.returncode)+'\n')
            assert result.returncode==0
            report=json.loads(result.stdout)
        else:
            report=request(test.store,test.host,data,host_operations=True)
        assert report['status']==status and report['historical_execution']['status']=='passed'
        assert report['execution_receipt_id']==execution['receipt']['id'] and report['storage_receipt_id']==stored['id']
        if reason:
            assert {'code':reason} in report['reasons']
        if condition=='ready':
            assert report['output']['raw_sha256']==report['output']['expected_raw_sha256']==sha(ready_bytes)
            support={row['record_id']:row for row in report['support']}
            assert set(support)=={'E1','C1'} and support['E1']['source']['source_hash']==test.source.hash
            try:
                request(test.store,test.tokens['builder'],data,host_operations=True)
            except Denied as e:
                assert 'Credential rejected' in str(e)
                (output/'seat-denial.json').write_text(json.dumps({'status':'denied','reason':str(e)})+'\n')
            else:
                raise AssertionError('Seat credential accepted unexpectedly')
        after=current(test,path)
        assert before==after
        (output/f'{condition}-observation.json').write_text(json.dumps({'runtime':str(Path(mplpb_work.__file__).resolve()),'request':data,
                'response':report,'before':before,'after':after},indent=2)+'\n')
    finally:
        test.doCleanups()
print(json.dumps({'states':list(expected),'seat':'denied','read_only':True,'prior_execution':'passed in all fixtures'}))
