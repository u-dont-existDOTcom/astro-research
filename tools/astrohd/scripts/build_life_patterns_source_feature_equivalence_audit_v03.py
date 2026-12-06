#!/usr/bin/env python3
"""Separate source-vocabulary overlap from actual model-family usage; do not infer semantic equivalence."""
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
 vocab=fid in ptdefs
 families=[name for name,used in [('Ptolemy III.13 profiles',bool(p)),('Lilly CVIII profiles',bool(l)),('HD archetype rules',bool(h))] if used]
 active_overlaps=[]
 if p and l:active_overlaps.append({'pair':'Ptolemy-profile / Lilly-profile','status':'UNADJUDICATED'})
 if p and h:active_overlaps.append({'pair':'Ptolemy-profile / HD-archetype','status':'UNADJUDICATED'})
 if l and h:active_overlaps.append({'pair':'Lilly-profile / HD-archetype','status':'UNADJUDICATED'})
 vocab_overlaps=[]
 if vocab and l:vocab_overlaps.append({'pair':'Ptolemy-source-vocabulary / Lilly-profile','status':'UNADJUDICATED'})
 if vocab and h:vocab_overlaps.append({'pair':'Ptolemy-source-vocabulary / HD-archetype-operational-map','status':'UNADJUDICATED'})
 if l and h:vocab_overlaps.append({'pair':'Lilly-profile / HD-archetype-operational-map','status':'UNADJUDICATED'})
 status='UNADJUDICATED_SOURCE_VOCABULARY_CROSSOVER' if vocab_overlaps else 'SINGLE_FAMILY_OR_UNUSED_VOCABULARY_KEY'
 items.append({
  'feature_id':fid,
  'families_using_key':families,
  'ptolemy_source_vocabulary_present':vocab,
  'ptolemy_source_vocabulary':ptdefs.get(fid),
  'used_by_current_ptolemy_profiles':bool(p),
  'ptolemy_profile_indices':p,
  'lilly_profile_indices':l,
  'hd_archetype_rule_witnesses':h[:16],
  'active_model_family_overlaps':active_overlaps,
  'source_vocabulary_crossovers':vocab_overlaps,
  'semantic_equivalence_status':status,
  'interpretation':'This register distinguishes a feature key being present in the Ptolemy-derived source vocabulary from being used by a current Ptolemy profile. The HD map is a modern operational mapping from contemporary gate/channel/profile themes to that vocabulary; it is not a claim that Human Design is a historical Ptolemaic source. Lilly rows are historical clauses coded against the shared vocabulary. All such mappings remain hypotheses until the underlying source clauses and operational meanings are compared.',
  'admission_rule':'Same feature key, translation or question wording is not evidence that source meanings, positive/negative direction, scope, conditions or context are equivalent. A source specialist must compare the underlying clauses before these keys can be pooled.'
 })
obj={
 'schema':'astrohd-source-feature-semantic-equivalence-audit-v03',
 'status':'SOURCE_VOCABULARY_AND_ACTIVE_MODEL_OVERLAPS_NOT_ADJUDICATED',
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
  'keys_used_by_multiple_active_model_families':sum(bool(x['active_model_family_overlaps']) for x in items),
  'active_model_family_overlap_pairs':sum(len(x['active_model_family_overlaps']) for x in items),
  'keys_with_source_vocabulary_crossovers':sum(bool(x['source_vocabulary_crossovers']) for x in items),
  'source_vocabulary_crossover_pairs':sum(len(x['source_vocabulary_crossovers']) for x in items)
 },
 'items':items,
 'pairwise_policy':{
  'Ptolemy-Lilly':'UNADJUDICATED; Ptolemy-derived vocabulary keys are used to code Lilly CVIII clauses. This is a modern operational crosswalk, not proof that the two historical authors intended identical constructs.',
  'Ptolemy-HD-archetype':'UNADJUDICATED; contemporary HD gate/channel/profile themes are mapped to Ptolemy-derived behavior keys. This is an operational bridge, not historical equivalence.',
  'Lilly-HD-archetype':'UNADJUDICATED where both are used; compare the Lilly historical clause with the modern HD operational theme before pooling.'
 },
 'next_steps':['Trace each active Ptolemy/Lilly key to the exact historical source clause and translation/witness; trace each HD key to the modern source theme and operational paraphrase.','Compare construct scope, positive and negative direction, context, conditions and moral/technical meanings; distinguish historical equivalence from modern operational analogy.','Record whether the match is equivalent, narrower, broader, adjacent or non-equivalent.','Split a shared key into source-specific features where equivalence is not supported.','Revisit the item bank and two-form split after source-specific features are frozen.']
}
out=R/'life_patterns_source_feature_semantic_equivalence_audit_v03.json'
out.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'output':str(out),'counts':obj['counts']},indent=2))
