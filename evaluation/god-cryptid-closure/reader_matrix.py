"""Run frozen synthetic operator inputs through the established isolated worker."""
import argparse
from pathlib import Path
from tools.cryptid_adapter_v5 import execute
from tools.cryptid_trial_v5 import read, save

parser = argparse.ArgumentParser(description=__doc__)
for name in ('inputs','runtime','output'):
    parser.add_argument(name,type=Path)
args = parser.parse_args()
args.output.mkdir()
packets=args.output/'operator'
packets.mkdir()
rows=[]
for case in read(args.inputs):
    packet=packets/case['id']
    packet.mkdir()
    save(packet/'case.json',case)
    try:
        raw=execute(args.runtime,packet,args.output/case['id'])
        rows.append({'id':case['id'],'execution':'completed','answer':raw['answer'],'records':raw['records']})
    except Exception as error:
        rows.append({'id':case['id'],'execution':'failed','error':str(error)})
save(args.output/'results.json',rows)
