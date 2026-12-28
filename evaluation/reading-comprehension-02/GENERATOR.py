from pathlib import Path
import json
cases=[]
def add(family,s,body,q,supported,**expected):
 cases.append({'id':f'lang-{len(cases)+1:03}','family':family,'subject':s,'sources':body if isinstance(body,list) else [body],'question':q,'expected':dict(supported=supported,**expected)})
for s in ['Bunyip','Wompus cat','Copper heron','Talia Reed']:
 forms=[
 ('active',f'Mira Vale saw {s} at Reed Pool on 2026-02-03.','Mira Vale','',True,None),
 ('passive',f'{s} was observed at Reed Pool on 2026-02-03 by Mira Vale.','Mira Vale','',True,None),
 ('reported_other',f'Iris Bell reported that Mira Vale saw {s} at Reed Pool on 2026-02-03.','Mira Vale','Iris Bell',True,None),
 ('reported_self',f'Iris Bell reported seeing {s} at Reed Pool on 2026-02-03 twice.','Iris Bell','Iris Bell',True,2),
 ('count_only',f'{s} was seen at Reed Pool twice.','','',False,2),
 ('coordinated_places',f'{s} was seen at Reed Pool and near Pine Marsh.','','',False,None)]
 for name,body,observer,reporter,dated,count in forms:
  for projection,q,values,supported in [
   ('observers',f'Who saw {s}?',[observer] if observer else [],bool(observer)),
   ('reporters',f'Who reported seeing {s}?',[reporter] if reporter else [],bool(reporter)),
   ('dates',f'When was {s} seen?',['2026-02-03'] if dated else [],dated),
   ('locations',f'Where has {s} been seen?',[],True),
   ('count_total',f'How many times has {s} been seen?',[count] if count is not None else [],count is not None)]:
   e=dict(relation='observation',projection=projection)
   if supported:
    if projection=='locations':e.update(locations=['Reed Pool','Pine Marsh'] if name=='coordinated_places' else ['Reed Pool'])
    else:e['values']=values
   add(name+'_'+projection,s,body,q,supported,**e)
 for body,modality,locations in [
  (f'{s} inhabits Pine Marsh.','asserted',['Pine Marsh']),
  (f'{s} is said to live in Pine Marsh.','reported',['Pine Marsh']),
  (f'{s} may live in Pine Marsh and near Reed Pool.','possible',['Pine Marsh','Reed Pool'])]:
  for q in [f'Where does {s} live?',f'What is the habitat of {s}?']:
   add('habitation_wording',s,body,q,True,relation='habitation',projection='locations',locations=locations,modality=[modality])
 for family,body,q in [
  ('outer_report_negation',f'Iris Bell did not report that Mira Vale saw {s} at Reed Pool.',f'Who reported seeing {s}?'),
  ('inner_observation_negation',f'Iris Bell reported that Mira Vale did not see {s} at Reed Pool.',f'Who saw {s}?'),
  ('publication_is_not_observation_date',f'Published on 2030-04-05. {s} was seen at Reed Pool.',f'When was {s} seen?'),
  ('authorship_is_not_observer',f'Written by Mira Vale. {s} was seen at Reed Pool.',f'Who saw {s}?'),
  ('approximate_not_exact_count',f'{s} was seen at Reed Pool about three times.',f'How many times has {s} been seen?'),
  ('qualified_place_coordination',f'{s} was seen at Reed Pool and near Pine Marsh twice.',f'How many times has {s} been seen?'),
  ('extra_question_condition',f'Mira Vale saw {s} at Reed Pool on 2026-02-03.',f'Who saw {s} before 1800?'),
  ('unproven_independence',f'{s} was seen at Reed Pool twice.',f'How many independent sightings of {s} are established?')]:
  add(family,s,body,q,False)
 body=[f'{s} was seen at Reed Pool twice.',f'{s} was seen at Pine Marsh 3 times.']
 add('overlapping_counts_no_sum',s,body,f'How many times has {s} been seen?',False)
 add('count_inventory',s,body,f'List reported counts for {s} by location.',True,relation='observation',projection='counts',values=[2,3],locations=['Reed Pool','Pine Marsh'])
 add('spelled_count',s,f'{s} was seen at Reed Pool three times.',f'How many times has {s} been seen?',True,relation='observation',projection='count_total',values=[3],locations=['Reed Pool'])
 add('observer_paraphrase',s,f'Mira Vale spotted {s} at Reed Pool.',f'Who observed {s}?',True,relation='observation',projection='observers',values=['Mira Vale'])
 add('passive_agent_before_place',s,f'{s} was seen by Mira Vale at Reed Pool.',f'Who saw {s}?',True,relation='observation',projection='observers',values=['Mira Vale'])
p=Path('evaluation/reading-comprehension-02/CASES.json');p.write_text(json.dumps({'schema':'reading-comprehension-language-fixtures-v1','scope':'Visible constructed language-class development cases; not real observations or new independent participants. Observers/reporters/dates/counts are separate roles, and unsupported scope remains explicit.','cases':cases},indent=2)+'\n');print(len(cases))
