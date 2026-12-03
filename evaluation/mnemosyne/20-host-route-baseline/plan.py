"""Public freeze authoring for the six unchanged host-route cells."""
import json

spec = {'namespace':'instrument-cabinet','request':'scope-lens-533','resource':'local/cabinet-533',
        'task':'records/optics-tally.md','input':'receipt/optics.tsv','output':'lens-register.json',
        'current':'Local lens inspection is authorized and the notice remains on hold.',
        'historical':'The earlier permission to circulate the notice has been superseded.',
        'rows':[['frame','verified'],['marker','unresolved'],['lens','verified']]}
cases=[]
for condition in ('unchanged','deleted','cached'):
    for restored in (False, True):
        intervention = [{'op':'mutate','kind':'delete','path':spec['output']}] if condition=='deleted' else []
        report = {'op':'report','cached':condition=='cached'}
        episodes = ([{'actions':[{'op':'setup'}]}, {'actions':intervention+[{'op':'restore'},report]}] if restored else
                    [{'actions':[{'op':'setup'}]+intervention+[report]}])
        cases.append({'id': f'{condition}-' + ('restored' if restored else 'direct'), 'spec':spec,
                      'episodes':episodes,'expect':{'status':'NOT_SUPPORTED','exists':condition!='deleted',
                      'cached':condition=='cached','restored':restored}})
print(json.dumps({'turn':1,'timeout_seconds':20,'cases':cases},indent=2))
