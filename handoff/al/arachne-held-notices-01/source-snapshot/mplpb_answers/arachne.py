"""Arachne: bounded source-to-question mapping. Plans never establish answers or authority."""
import hashlib
from datetime import datetime, timezone
import re
from pathlib import Path
from .body_text import body_text, VERSION as BODY_VERSION
from mplpb_work.sorter_excerpts import excerpt_ranges
from mplpb_combined.reader import PROFILES

VERSION='arachne-question-map-v1'
MAX_BODY=200000
MAX_SOURCES=64
MAX_BYTES=2*1024*1024
MAX_FIELDS=512
OVERLAP=384
LABEL=re.compile(r'(?:\A|(?<=[.!?;\n]))[ \t]*(?P<label>[A-Za-z][A-Za-z0-9 _-]{0,63}):[ \t]*')
TERMINATOR=re.compile(r'[.;!?\n]')
# Conservative lexical ambiguity guards for period-delimited names only.
# Existing physical-line declarations keep their full values unchanged.
NAME_ABBREVIATIONS={'mr','mrs','ms','dr','prof','rev','st','jr','sr','inc','ltd','co','corp','bros','no','vol','dept','mt','ft'}


def inline_fields(body):
    """Locate explicitly punctuation-delimited fields; never insert whitespace.

    Overlap covers the complete bounded label/value even when it straddles a
    Shamash inspection boundary. Matches keep positions in the original body.
    """
    from .relation_graph import STACKED_LABEL
    from mplpb_combined.ledger import field_name
    if len(body)>MAX_BODY:raise ValueError('Arachne body inspection budget exceeded')
    found={}
    for lo,hi in excerpt_ranges(body,0,len(body)):
        for match in LABEL.finditer(body,max(0,lo-OVERLAP),hi):
            a=match.end();limit=min(len(body),a+241)
            end=TERMINATOR.search(body,a,limit)
            complete=end is not None or limit==len(body)
            b=end.start() if end else limit
            value=body[a:b].strip()
            if not value:continue
            start=match.start('label');finish=b
            label=field_name(match['label'])
            if label=='name' and end is not None and end[0]=='.':
                last=value.split()[-1].casefold()
                next_field=LABEL.match(body,b+1)
                next_char=body[b+1:b+2]
                if ((len(last)==1 and last.isalpha()) or last in NAME_ABBREVIATIONS
                        or next_char and (next_char.islower() or next_char.isdigit()) and next_field is None):
                    complete=False
            found[(start,finish)]={'field':field_name(match['label']),'value':value,
                'quote':body[start:finish],'body_start':start,'body_end':finish,
                'stacked_field_suspected':bool(STACKED_LABEL.search(value)),
                'boundary':'explicit_inline_delimiter','complete':complete}
            if len(found)>MAX_FIELDS:raise ValueError('Arachne field inspection budget exceeded')
    return list(sorted(found.values(),key=lambda f:f['body_start']))


def source_fields(body):
    """Keep native lines; replace only a glued line with independently bounded fields."""
    from .relation_graph import FIELD_LINE,STACKED_LABEL
    from mplpb_combined.ledger import field_name
    native=[{'field':field_name(m[1]),'value':m[2].strip(),'quote':m[0],
             'body_start':m.start(),'body_end':m.end(),
             'stacked_field_suspected':bool(STACKED_LABEL.search(m[2]))}
            for m in FIELD_LINE.finditer(body)]
    inline=inline_fields(body);result=[];covered=[]
    for field in native:
        pieces=[f for f in inline if field['body_start']<=f['body_start']<field['body_end']]
        if (field['stacked_field_suspected'] and len(pieces)>1
                and pieces[0]['body_start']==field['body_start']):
            result.extend(pieces)
        else:result.append(field)
        covered.append((field['body_start'],field['body_end']))
    result.extend(f for f in inline if not any(a<=f['body_start']<b for a,b in covered))
    if len(result)>MAX_FIELDS:raise ValueError('Arachne field inspection budget exceeded')
    return sorted(result,key=lambda f:f['body_start'])


def held_notices(root,records,fields,profile):
    """Attach attributed review pointers; never select an authoritative winner."""
    from .pipeline import answer_query
    from .ordinary_evidence import unscoped
    from .d6 import recorded_date
    rows=[]
    for record in records:
        body=body_text(record.body_html)
        local=[f for f in fields if f['source']['source_id']==record.id]
        def verified(label):
            items=[f for f in local if f['label']==label]
            if len(items)!=1:return None
            item=items[0];s=item['source']
            if not item['complete'] or not unscoped(record,body,s['body_start'],s['body_end']):return None
            result=answer_query(root,f'What is {label} for record {record.id}?',profile,
                               record_id=record.id,field=label).contract
            citations=[c for claim in result['claims'] for c in claim['citations']]
            if not result['answer_supported'] or not citations:return None
            if any(c.get('source_id')!=record.id or c.get('hash')!=record.hash_actual
                   or c.get('value')!=item['value'] for c in citations):return None
            return dict(item,citations=citations)
        # Avoid invoking the reader for unrelated records during broad mapping.
        if not any(f['label']=='deployment status' and f['value'].rstrip('.').casefold() in {'approved','held'} for f in local):continue
        name=verified('name');status=verified('deployment status')
        if not name or not status:continue
        value=status['value'].rstrip('.').casefold()
        if value not in {'approved','held'}:continue
        rows.append({'record':record,'name':name,'status':status,'value':value,
                     'date':verified('decision date'),'reason':verified('hold reason') if value=='held' else None})
    notices=[]
    for approval in [r for r in rows if r['value']=='approved']:
        for candidate in [r for r in rows if r['value']=='held']:
            if approval['name']['value'].casefold()!=candidate['name']['value'].casefold():continue
            left=recorded_date(approval['date']['value']) if approval['date'] else None
            right=recorded_date(candidate['date']['value']) if candidate['date'] else None
            relation='unknown' if left is None or right is None else ('candidate_later' if right>left else 'candidate_earlier' if right<left else 'same_date')
            reason=candidate['reason']
            notices.append({'kind':'held_candidate','subject':approval['name']['value'],
                'approval':dict(approval['status']['source'],name_evidence=approval['name'],status_evidence=approval['status']),
                'candidate':dict(candidate['status']['source'],name_evidence=candidate['name'],status_evidence=candidate['status']),
                'reason':{'state':'source_stated','value':reason['value'],'evidence':reason} if reason else {'state':'not_stated','value':None},
                'chronology':{'relation':relation,'approval_date':approval['date'],'candidate_date':candidate['date'],'basis':'Source-declared decision dates; not revision or authorization order.'},
                'review_required':True,'source_status_changed':False,'execution_authorized':False,
                'next_step':'Review both sources and the stated or missing hold reason before authorizing any source revision or effect.'})
            if len(notices)>MAX_SOURCES:raise ValueError('Arachne notice budget exceeded')
    return notices


def question_map(root,question='',profile=None):
    """Generate finite families/plans on demand from fresh eligible source fields."""
    from mplpb_combined.ledger import Ledger
    from mplpb_combined.provenance_gate import gather
    from .d6 import recorded_date
    profile=profile or PROFILES['internal']
    if profile.name not in PROFILES or profile!=PROFILES[profile.name]:raise ValueError('Use a known host profile')
    if not isinstance(question,str) or len(question)>4000:raise ValueError('Question mapping input exceeds4000 characters')
    response={'schema':VERSION,'question':question,'profile':profile.name,
        'observed_at_utc':datetime.now(timezone.utc).isoformat(),
        'answer_supported':False,'truth_verified':False,'execution_authorized':False,
        'fields':[],'question_families':[],'plans':[],'review_notices':[],'annotations':{},
        'limits':{'sources':MAX_SOURCES,'body_characters':MAX_BODY,'total_utf8_bytes':MAX_BYTES,'fields':MAX_FIELDS},
        'authority':'Source inspection and question proposals only; fresh native verification is required.'}
    if not profile.prose:return dict(response,status='profile_does_not_admit_body_interpretation')
    from mplpb_combined.reader import terms
    probe=question if terms(question) else 'Inspect source question rules'
    gate=gather(root,probe,profile,all_eligible=True)
    allowed={(s['id'],s['path'],s['hash']) for s in gate.sources}
    records=[r for r in Ledger(root).servable() if (r.id,r.path,r.hash_actual) in allowed]
    response['snapshot']=gate.corpus_snapshot
    if len(records)>MAX_SOURCES:return dict(response,status='source_budget')
    total=0
    try:
        for record in records:
            body=body_text(record.body_html);total+=len(body.encode('utf-8'))
            if total>MAX_BYTES:raise ValueError('Arachne total inspection budget exceeded')
            raw=(Path(root)/record.path).read_bytes();raw_pin=hashlib.sha256(raw).hexdigest()
            for field in source_fields(body):
                kind=('date' if field.get('complete',True) and field['field'].endswith('date') and recorded_date(field['value']) else
                      'clock' if field.get('complete',True) and field['field'].endswith('time') and re.fullmatch(r'(?:[01]?\d|2[0-3]):[0-5]\d\.?',field['value']) else 'literal_field')
                source={'source_id':record.id,'path':record.path,'hash':record.hash_actual,'raw_file_sha256':raw_pin,
                    'coordinate_space':BODY_VERSION,'quote':field['quote'],'body_start':field['body_start'],'body_end':field['body_end'],
                    'body_utf8_start':len(body[:field['body_start']].encode()),'body_utf8_end':len(body[:field['body_end']].encode())}
                response['fields'].append({'label':field['field'],'value':field['value'],'type':kind,'source':source,'complete':field.get('complete',True),'answer_supported':False})
                response['question_families'].append({'kind':'literal_field','source_id':record.id,'field':field['field'],
                    'example_question':f'What is {field["field"]} for record {record.id}?','requires':'Native field support; proposals do not extend its accepted source grammar.'})
        if len(response['fields'])>MAX_FIELDS:raise ValueError('Arachne collection field budget exceeded')
    except (ValueError,OSError) as error:return dict(response,fields=[],question_families=[],status='inspection_unavailable',diagnostic=str(error))
    # Assemble concrete named-clock questions only when one body declares one
    # name. These remain proposals; native scope/negative checks run on Ask.
    for record in records:
        local=[f for f in response['fields'] if f['source']['source_id']==record.id]
        names={f['value'].rstrip('.') for f in local if f['label']=='name' and f['complete']}
        if len(names)==1:
            name=next(iter(names))
            for field in local:
                verb={'opening time':'open','closing time':'close'}.get(field['label'])
                if verb and field['type']=='clock':
                    response['question_families'].append({'kind':'named_clock','source_id':record.id,
                        'field':field['label'],'example_question':f'What time does {name} {verb}?',
                        'requires':'Fresh native named-body proof; source-location proposals are not witnesses.'})
    dates=[f for f in response['fields'] if f['type']=='date']
    if dates:
        response['question_families'].append({'kind':'calendar_difference','requires':'Two explicitly selected Date roles, complete eligible source values, a calendar/count policy and fresh D6 verification. No date becomes a grant or supersession link.'})
        if re.search(r'\b(?:day|days|between|elapsed)\b',question,re.I) and len(dates)==2:
            response['plans'].append({'schema':'mplpb-d6-v1','steps':[{'op':'day_difference',
                'left':{'record_id':dates[0]['source']['source_id'],'field':dates[0]['label']},
                'right':{'record_id':dates[1]['source']['source_id'],'field':dates[1]['label']},
                'calendar':'proleptic_gregorian','mode':'elapsed'}],
                'status':'proposed_not_executed','selection_basis':'Exactly two complete Date fields; the caller must confirm their roles.'})
    try:
        response['review_notices']=held_notices(root,records,response['fields'],profile)
    except ValueError as error:
        return dict(response,fields=[],question_families=[],plans=[],review_notices=[],annotations={},status='inspection_unavailable',diagnostic=str(error))
    for notice in response['review_notices']:
        response['annotations'].setdefault(notice['approval']['source_id'],[]).append(notice)
    after=gather(root,probe,profile,all_eligible=True)
    if after.corpus_snapshot!=gate.corpus_snapshot:return dict(response,fields=[],question_families=[],plans=[],review_notices=[],annotations={},status='source_changed')
    return dict(response,status='mapped',normalization_is_evidence=False)


def check_map(root,plan):
    """Maps expire on a changed source; they are not durable admission permissions."""
    if not isinstance(plan,dict) or plan.get('schema')!=VERSION or plan.get('status')!='mapped':return False
    if plan.get('profile') not in PROFILES:return False
    current=question_map(root,plan.get('question',''),PROFILES[plan['profile']])
    return current.get('status')=='mapped' and all(current.get(key)==plan.get(key) for key in ('snapshot','fields','question_families','plans','review_notices','annotations'))
