#!/usr/bin/env python3
"""Register source-feature overlaps without assuming cross-tradition equivalence."""
from __future__ import annotations
import json
from collections import defaultdict
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
R=ROOT/'tools/astrohd/reference/research'
PT=json.loads((R/'ptolemy_iii13_planet_character_operational_v01.json').read_text())
LI=json.loads((R/'lilly_cviii_planet_character_operational_v01.json').read_text())
HD=json.loads((R/'hd_complete_archetype_observable_v01.json').read_text())

def ptolemy_definitions():
 out={}
 for domain,entries in PT['domains'].items():
  for fid,definition in entries.items():out[fid]={'domain':domain,'definition':definition}
 return out

def profile_usage(profiles,fields):
 out=defaultdict(list)
 for i,p in enumerate(profiles,1):
  for field in fields:
   v=p.get(field,{})
   if isinstance(v,dict):
    for fid in v:out[fid].append(i)
 return {k:sorted(set(v)) for k,v in out.items()}

ptdefs=ptolemy_definitions()
pt_use=profile_usage(PT['profiles'],['dignified','opposite'])
li_use=profile_usage(LI['profiles'],['strong','weak'])
hd_use=defaultdict(list)
for r in HD['rules']:
 for polarity in ('direct','proxy'):
  for fid in r[polarity]:
   hd_use[fid].append({'rule_id':r.get('id'),'kind':r.get('kind'),'polarity':polarity,'basis':r.get('basis') or r.get('description') or ''})
all_ids=sorted(set(ptdefs)|set(pt_use)|set(li_use)|set(hd_use))
items=[]
for fid in all_ids:
 p=pt_use.get(fid,[]);l=li_use.get(fid,[]);h=hd_use.get(fid,[])
 families=[name for name,used in [('Ptolemy III.13',bool(p)),('Lilly CVIII',bool(l)),('HD archetype',bool(h))] if used]
 overlaps=[]
 if p and l:overlaps.append({'pair':'Ptolemy-Lilly','status':'UNADJUDICATED'})
 if p and h:overlaps.append({'pair':'Ptolemy-HD-archetype','status':'UNADJUDICATED'})
 if l and h:overlaps.append({'pair':'Lilly-HD-archetype','status':'UNADJUDICATED'})
 items.append({
  'feature_id':fid,
  'families_using_key':families,
  'ptolemy_source_vocabulary':ptdefs.get(fid),
  'ptolemy_profile_indices':p,
  'lilly_profile_indices':l,
  'hd_archetype_rule_witnesses':h[:16],
  'cross_family_overlaps':overlaps,
  'semantic_equivalence_status':'UNADJUDICATED' if overlaps else 'SINGLE_FAMILY_KEY_NO_CROSS_FAMILY_EQUIVALENCE_CLAIM',
  'admission_rule':'Same feature key, translation or question wording is not evidence that historical meanings, positive/negative direction, scope, conditions or context are equivalent. A source specialist must compare the underlying clauses before these keys can be pooled.'
 })
obj={
 'schema':'astrohd-source-feature-semantic-equivalence-audit-v02',
 'status':'CROSS_FAMILY_SEMANTIC_EQUIVALENCE_NOT_ADJUDICATED',
 'date_utc':'2026-12-06',
 'sources':{
  'ptolemy':'tools/astrohd/reference/research/ptolemy_iii13_planet_character_operational_v01.json',
  'lilly':'tools/astrohd/reference/research/lilly_cviii_planet_character_operational_v01.json',
  'hd':'tools/astrohd/reference/research/hd_complete_archetype_observable_v01.json'
 },
 'counts':{
  'all_feature_keys':len(all_ids),
  'ptolemy_vocabulary_keys':len(ptdefs),
  'ptolemy_profile_used_keys':len(pt_use),
  'lilly_profile_used_keys':len(li_use),
  'hd_archetype_used_keys':len(hd_use),
  'keys_used_by_multiple_families':sum(bool(x['cross_family_overlaps']) for x in items),
  'keys_with_unadjudicated_overlap_pairs':sum(len(x['cross_family_overlaps']) for x in items)
 },
 'items':items,
 'pairwise_policy':{
  'Ptolemy-Lilly':'UNADJUDICATED; do not treat a common key as a common construct until source clauses and polarity are compared.',
  'Ptolemy-HD-archetype':'UNADJUDICATED; HD archetype rules reuse a common vocabulary but the historical semantic bridge is not independently demonstrated.',
  'Lilly-HD-archetype':'UNADJUDICATED; do not pool until source-specific meanings and operational mappings are reviewed.'
 },
 'next_steps':['Trace each overlapping key to the exact historical source clause and translation/witness.','Compare construct scope, positive and negative direction, context, conditions and moral/technical meanings.','Record whether the match is equivalent, narrower, broader, adjacent or non-equivalent.','Split a shared key into source-specific features where equivalence is not supported.','Revisit the item bank and two-form split after source-specific features are frozen.']
}
out=R/'life_patterns_source_feature_semantic_equivalence_audit_v02.json'
out.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'output':str(out),'counts':obj['counts']},indent=2))
