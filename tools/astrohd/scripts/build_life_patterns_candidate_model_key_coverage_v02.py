#!/usr/bin/env python3
"""Static catalogue-level feature-key coverage audit for the v03 split."""
from __future__ import annotations
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
R=ROOT/'tools/astrohd/reference/research'
SPLIT=R/'life_patterns_two_form_split_candidate_v03.json'
PT=R/'ptolemy_iii13_planet_character_operational_v01.json'
LI=R/'lilly_cviii_planet_character_operational_v01.json'
HDA=R/'hd_complete_archetype_observable_v01.json'
HDS=R/'hd_specific_observable_block_v01.json'
OUT=R/'life_patterns_candidate_model_key_coverage_v02.json'
FAMILIES=('line_union','ordered_profile','channels','gate_conscious_defined','gate_defined','gate_any','profile_channel_union','union_conscious_defined','union_defined','union_any')
KIND_SETS={
 'line_union':{'line'},'ordered_profile':{'ordered_profile'},'channels':{'channel'},
 'gate_conscious_defined':{'gate'},'gate_defined':{'gate'},'gate_any':{'gate'},
 'profile_channel_union':{'ordered_profile','channel'},
 'union_conscious_defined':{'gate','channel','ordered_profile','line'},
 'union_defined':{'gate','channel','ordered_profile','line'},
 'union_any':{'gate','channel','ordered_profile','line'}
}

def signed_feature_sets(rows,available):
 out={}
 for mode in ('direct','with_proxies'):
  for family,kinds in KIND_SETS.items():
   features=set()
   for row in rows:
    if row['kind'] not in kinds:continue
    features.update(row['direct'])
    if mode=='with_proxies':features.update(row['proxy'])
   out[f'{family}|{mode}']=features&available
 return out

def profile_sets(rows,fields):
 out=[]
 for i,row in enumerate(rows,1):
  features=set()
  for field in fields:
   if isinstance(row.get(field),dict):features.update(row[field])
  out.append({'profile_id':i,'body':row.get('body'),'features':sorted(features)})
 return out

def count_row(model,arm,variant,features,A,B):
 return {'model_family':model,'arm':arm,'variant':variant,'form_a_features':len(features&A),'form_b_features':len(features&B),'total_feature_keys':len(features),'feature_ids':sorted(features)}

def build():
 split=json.loads(SPLIT.read_text());A=set(split['forms']['A']['feature_ids']);B=set(split['forms']['B']['feature_ids'])
 pt=json.loads(PT.read_text());li=json.loads(LI.read_text());hda=json.loads(HDA.read_text());hds=json.loads(HDS.read_text())
 hda_features=set().union(*(set(r['direct'])|set(r['proxy']) for r in hda['rules']))
 hds_features={x['id'] for x in hds['items']}
 hda_arms=signed_feature_sets(hda['rules'],hda_features)
 hds_arms=signed_feature_sets(hds['carriers'],hds_features)
 rows=[]
 for arm,features in hda_arms.items():
  for variant in ('archetype','structural_blend'):
   rows.append(count_row('HD archetype',arm,variant,features,A,B))
 for arm,features in hds_arms.items():
  for variant in ('specific','specific_structural'):
   rows.append(count_row('HD-specific',arm,variant,features,A,B))
  combined=features|hda_arms[arm]
  for variant in ('shared_specific','extended_blend'):
   rows.append(count_row('HD-specific',arm,variant,combined,A,B))
 low=[r for r in rows if r['form_a_features']<2 or r['form_b_features']<2]
 zero=[r for r in rows if r['form_a_features']==0 or r['form_b_features']==0]
 pt_profiles=profile_sets(pt['profiles'],['dignified','opposite'])
 li_profiles=profile_sets(li['profiles'],['strong','weak'])
 def profile_counts(profiles):
  out=[]
  for p in profiles:
   z=set(p['features'])& (A|B)
   out.append({'profile_id':p['profile_id'],'body':p['body'],'form_a_features':len(z&A),'form_b_features':len(z&B),'total_feature_keys':len(z)})
  return out
 hds_domains={}
 for item in hds['items']:
  hds_domains.setdefault(item['domain'],set()).add(item['id'])
 domain_counts={d:{'form_a':len(fs&A),'form_b':len(fs&B),'total':len(fs)} for d,fs in hds_domains.items()}

 # Exhaustively compare all whole-component 29/29 partitions that retain at
 # least two keys in every Western source profile and one key in each HD domain.
 components=[set(z['feature_ids']) for z in split['indivisible_components']]
 pt_used=set().union(*(set(r.get(k,{})) for r in pt['profiles'] for k in ('dignified','opposite')))-{'deception'}
 li_used=set().union(*(set(r.get(k,{})) for r in li['profiles'] for k in ('strong','weak')))-{'deception'}
 component_candidates=[]
 import itertools
 for bits in itertools.product((0,1),repeat=len(components)):
  dev=set().union(*(components[i] for i,b in enumerate(bits) if b))
  if len(dev)!=29:continue
  held=(A|B)-dev
  pc=[len(dev&set(z['features'])) for z in pt_profiles]+[len(held&set(z['features'])) for z in pt_profiles]
  lc=[len(dev&set(z['features'])) for z in li_profiles]+[len(held&set(z['features'])) for z in li_profiles]
  if min(pc+lc)<2:continue
  dc={d:(len(dev&ids),len(held&ids)) for d,ids in hds_domains.items()}
  if any(a<1 or b<1 for a,b in dc.values()):continue
  candidate_rows=[]
  for arm,features in hda_arms.items():
   for variant in ('archetype','structural_blend'):
    candidate_rows.append((features,dev,held))
  for arm,features in hds_arms.items():
   for variant in ('specific','specific_structural'):
    candidate_rows.append((features,dev,held))
   combined=features|hda_arms[arm]
   for variant in ('shared_specific','extended_blend'):
    candidate_rows.append((combined,dev,held))
  low_count=sum(len(fs&dev)<2 or len(fs&held)<2 for fs,dev,held in candidate_rows)
  shortfall=sum(max(0,2-len(fs&dev))+max(0,2-len(fs&held)) for fs,dev,held in candidate_rows)
  family_counts={
   'ptolemy':(len(dev&pt_used),len(held&pt_used)),
   'lilly':(len(dev&li_used),len(held&li_used)),
   'hd_archetype':(len(dev&hda_features),len(held&hda_features)),
   'hd_specific':(len(dev&hds_features),len(held&hds_features))
  }
  family_imbalance=sum(abs(a-b) for a,b in family_counts.values())
  domain_imbalance=sum(abs(a-b) for a,b in dc.values())
  component_candidates.append({'bits':list(bits),'form_a':sorted(dev),'form_b':sorted(held),'low_coverage_arm_count':low_count,'feature_shortfall':shortfall,'family_imbalance':family_imbalance,'domain_imbalance':domain_imbalance,'minimum_profile_features_per_form':min(pc+lc),'hd_domain_counts':dc,'family_counts':family_counts})
 component_candidates.sort(key=lambda z:(z['low_coverage_arm_count'],z['feature_shortfall'],z['family_imbalance'],z['domain_imbalance'],-z['minimum_profile_features_per_form'],z['bits']))
 current_rank=next((i+1 for i,z in enumerate(component_candidates) if set(z['form_a'])==A),None)
 if current_rank is None:raise ValueError('Current split not found among admissible whole-component partitions')
 best=component_candidates[0]
 optimization={
  'admissible_whole_component_partitions':len(component_candidates),
  'ranking':'minimum low-coverage model-arm count, then total feature shortfall, model-family balance, HD-domain balance, and profile minimum',
  'current_split_rank':current_rank,
  'best_possible_low_coverage_arm_count':best['low_coverage_arm_count'],
  'best_possible_feature_shortfall':best['feature_shortfall'],
  'current_split_is_best_on_low_coverage':best['low_coverage_arm_count']==len(low) and best['feature_shortfall']==sum(max(0,2-r['form_a_features'])+max(0,2-r['form_b_features']) for r in low),
  'best_candidate':best,
  'note':'This is exhaustive over the ten current reviewer-defined components and current feature maps; it is not an empirical correlation analysis and does not establish that the component boundaries are correct.'
 }
 obj={
  'schema':'life-patterns-candidate-model-key-coverage-v02',
  'status':'STATIC_CATALOGUE_UPPER_BOUND_NOT_FULL_GRID_NOT_SCORING',
  'split_path':str(SPLIT.relative_to(ROOT)),
  'method':'For each frozen carrier-family arm, union all signed feature keys present in its source carrier rows. Direct mode includes direct directions only; with_proxies includes direct and proxy directions. Count assigned keys in forms A and B. HD-specific combined variants union the specific block with the shared archetype block for the same carrier arm. This is a catalogue-level upper bound, not per-chart active-carrier coverage.',
  'candidate_grid_scope':{'HD_archetype_rows':40,'HD_specific_rows':80,'HD_contextual_baseline_rows':1,'total_HD_registry_rows':121,'western_behavior_rows':1152,'western_direct_sign_control_rows':1,'total_Western_registry_rows':1153},
  'coverage_floor_candidate':{'minimum_direct_feature_keys_per_form':2,'meaning':'A predeclared eligibility floor for a model arm to enter the confirmatory held-out comparison. It is not a psychometric reliability threshold and must be reviewed before preregistration.'},
  'hd_archetype_model_arms':[r for r in rows if r['model_family']=='HD archetype'],
  'hd_specific_model_arms':[r for r in rows if r['model_family']=='HD-specific'],
  'ptolemy_profile_coverage':profile_counts(pt_profiles),
  'lilly_profile_coverage':profile_counts(li_profiles),
  'hd_specific_domain_coverage':domain_counts,
  'partition_optimization':optimization,
  'summary':{
   'hd_archetype_arm_count':sum(r['model_family']=='HD archetype' for r in rows),
   'hd_specific_arm_count':sum(r['model_family']=='HD-specific' for r in rows),
   'total_behavior_arm_count':len(rows),
   'arms_with_less_than_two_keys_in_either_form':len(low),
   'arms_with_zero_keys_in_either_form':len(zero),
   'minimum_form_a_keys_any_arm':min(r['form_a_features'] for r in rows),
   'minimum_form_b_keys_any_arm':min(r['form_b_features'] for r in rows),
   'ptolemy_profile_minimum_per_form':min(min(r['form_a_features'],r['form_b_features']) for r in profile_counts(pt_profiles)),
   'lilly_profile_minimum_per_form':min(min(r['form_a_features'],r['form_b_features']) for r in profile_counts(li_profiles)),
   'low_coverage_arms':[{'model_family':r['model_family'],'arm':r['arm'],'variant':r['variant'],'form_a_features':r['form_a_features'],'form_b_features':r['form_b_features'],'feature_ids':r['feature_ids']} for r in low],
   'zero_coverage_arms':[{'model_family':r['model_family'],'arm':r['arm'],'variant':r['variant']} for r in zero]
  },
  'limits':['A carrier row may be inactive for a particular chart; actual per-chart matched feature counts can be lower than this static union.','The audit does not run the 3,506,400-row HD grid and does not certify per-chart full-grid coverage.','The 2-feature floor is a design eligibility rule only, not a validated reliability cutoff.','The HD-specific relationship domain has 3 features in A and 1 in B; equal-domain weighting would leave one held-out domain represented by a single item. Treat this as a material limitation.','The HD contextual/structural baseline and Western direct-sign control are not behavioral feature models and remain separate.','No participant answers, personal charts, birth data, scores or ranks are used.']
 }
 OUT.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
 print(json.dumps(obj['summary'],indent=2))

if __name__=='__main__':build()
