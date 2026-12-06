#!/usr/bin/env python3
"""Build a candidate, balanced two-form feature partition; never freezes or scores it."""
from __future__ import annotations
import json, random
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
R=ROOT/'tools/astrohd/reference/research'
X=R/'life_patterns_model_feature_question_crosswalk_v01.json'
PT=R/'ptolemy_iii13_planet_character_operational_v01.json'
LI=R/'lilly_cviii_planet_character_operational_v01.json'
HDA=R/'hd_complete_archetype_observable_v01.json'
BANK=R/'life_patterns_comprehensive_question_bank_v02.json'
OUT_ITEMS=R/'life_patterns_model_feature_candidate_items_v01.json'
OUT_SPLIT=R/'life_patterns_two_form_split_candidate_v01.json'
SEED=20261206
SENSITIVE={
 'anger','confrontation','harshness','trust_caution','self_restraint','lavish_spending',
 'boasting','faultfinding','modesty','risk','timidity','faith_practice','status_ladder',
 'resource_control','selective_disclosure','deception'
}

def feature_set(profile, fields):
    out=set()
    for field in fields:
        value=profile.get(field,{})
        if isinstance(value,dict): out.update(value)
    return out-{'deception'}

def build():
    x=json.loads(X.read_text()); pt=json.loads(PT.read_text()); li=json.loads(LI.read_text()); hda=json.loads(HDA.read_text()); bank=json.loads(BANK.read_text())
    shared={f['feature_id']:f for f in x['shared_features'] if f['feature_id']!='deception'}
    hd={f['feature_id']:f for f in x['hd_specific_features']}
    all_features={**shared,**hd}
    groups={}
    for fid,f in shared.items():
        if len(f['source_domains'])!=1: raise ValueError((fid,f['source_domains']))
        groups.setdefault('W_'+f['source_domains'][0],[]).append(fid)
    for fid,f in hd.items(): groups.setdefault('HD_'+f['source_domain'],[]).append(fid)
    targets={'W_rational':7,'W_sensory_affective':11,'HD_communication':3,'HD_work':3,'HD_motivation':3,'HD_relationship':2}
    if sum(targets.values())!=29 or sum(map(len,groups.values()))!=58: raise ValueError('Feature domain or target count drift')
    pt_profiles=[feature_set(r,['dignified','opposite']) for r in pt['profiles']]
    li_profiles=[feature_set(r,['strong','weak']) for r in li['profiles']]
    hda_features=set().union(*(set(r['direct'])|set(r['proxy']) for r in hda['rules']))-{'deception'}
    lilly_features=set().union(*li_profiles)
    rng=random.Random(SEED)
    dev=None; attempts=0
    for attempts in range(1,1_000_001):
        candidate=set()
        for group,ids in groups.items(): candidate.update(rng.sample(ids,targets[group]))
        if len(candidate & hda_features)!=13: continue
        if len(candidate & lilly_features)!=12: continue
        if any(len(candidate & p)<2 or len(p-candidate)<2 for p in pt_profiles): continue
        if any(len(candidate & p)<2 or len(p-candidate)<2 for p in li_profiles): continue
        dev=candidate; break
    if dev is None: raise RuntimeError('No balanced assignment found under declared coverage constraints')
    hold=set(all_features)-dev
    # One feature-specific prompt per construct. New prompts are candidates only.
    candidate_items=[]
    for fid,f in sorted(all_features.items()):
        prompt=f.get('candidate_new_question_not_validated')
        if fid=='low_consequence_correction':
            prompt='Over the past month, when you noticed a minor factual error with no practical consequence, how often did you feel pulled to correct it?'
        if not prompt: raise ValueError('Missing candidate wording: '+fid)
        prefix='MFW' if fid in shared else 'MHD'
        candidate_items.append({
            'question_id':prefix+'-'+fid.upper(),
            'feature_id':fid,
            'feature_definition':f.get('source_definition'),
            'source_domains':f.get('source_domains') or [f.get('source_domain')],
            'model_families':f.get('model_families') or ['hd_specific'],
            'candidate_question':prompt,
            'form': 'ALPHA' if fid in dev else 'BETA',
            'partition_role': 'DEVELOPMENT' if fid in dev else 'HELD_OUT',
            'sensitivity':'SENSITIVE_OPTIONAL' if fid in SENSITIVE else 'ORDINARY_OPTIONAL',
            'current_v2_coverage_status':f['coverage_status'],
            'existing_direct_question_ids':f['direct_question_ids'],
            'existing_adjacent_question_ids':f['adjacent_question_ids'],
            'candidate_status':'NEW_WORDING_NOT_COGNITIVELY_TESTED',
            'scoring_status':'NOT_OPERATIONALIZED_NOT_SCORABLE',
            'participant_sees_feature_id_or_partition':False,
            'participant_may_skip':True
        })
    # Exact profile-level coverage for Western source profiles.
    pt_coverage=[]
    for i,p in enumerate(pt_profiles,1):
        raw=pt['profiles'][i-1]
        pt_coverage.append({'profile_id':f'PT-{i:02d}','bodies':raw.get('bodies',[]),'feature_count':len(p),'alpha_count':len(p&dev),'beta_count':len(p&hold)})
    li_coverage=[]
    for i,p in enumerate(li_profiles,1):
        raw=li['profiles'][i-1]
        li_coverage.append({'profile_id':f'LI-{i:02d}','body':raw.get('body'),'feature_count':len(p),'alpha_count':len(p&dev),'beta_count':len(p&hold)})
    def counts(ids):
        return {'alpha':len(dev&ids),'beta':len(hold&ids),'total':len(ids)}
    split={
        'schema':'life-patterns-two-form-feature-split-candidate-v01',
        'status':'CANDIDATE_NOT_FROZEN_NOT_FOR_PARTICIPANT_USE',
        'assignment_seed':SEED,
        'search_attempt':attempts,
        'assignment_rule':'Randomized exact quotas by source domain, with minimum two features per Western source profile in each form; then checked 13/13 HD-archetype, 12/12 Lilly and 11/11 HD-specific coverage.',
        'feature_count':58,
        'excluded_features':[{'feature_id':'deception','reason':'Intentional misrepresentation for advantage is not admissible from self-report alone; requires a separate ethically obtained independent evidence design, and must remain unknown in this interview.'}],
        'forms':{
            'ALPHA':{'role':'DEVELOPMENT','feature_ids':sorted(dev),'item_count':len(dev)},
            'BETA':{'role':'HELD_OUT','feature_ids':sorted(hold),'item_count':len(hold)}
        },
        'model_family_coverage':{
            'western_shared_36':counts(set(shared)),
            'western_lilly_24':counts(lilly_features),
            'hd_archetype_26':counts(hda_features),
            'hd_specific_22':counts(set(hd)),
            'western_rational_15':counts({k for k,v in shared.items() if 'rational' in v['source_domains']}),
            'western_sensory_affective_21':counts({k for k,v in shared.items() if 'sensory_affective' in v['source_domains']}),
            'hd_specific_domains':{d:counts({k for k,v in hd.items() if v['source_domain']==d}) for d in sorted({v['source_domain'] for v in hd.values()})}
        },
        'western_profile_coverage':{'ptolemy':pt_coverage,'lilly':li_coverage,'minimum_per_profile_per_form':2},
        'requirements_before_freeze':[
            'Independent review of feature definitions and candidate question wording.',
            'Chart-blind cognitive pretesting and revision of every candidate item.',
            'A frozen blinded coding manual with explicit positive, negative, mixed, unknown, no-opportunity and refusal rules.',
            'Synthetic full-grid coverage simulation for each HD archetype and HD-specific arm under both feature masks; report per-candidate known-item counts and matched-item sensitivity.',
            'Implement partition-masked scorers that preserve the same candidate model IDs and fixed denominators; no held-out information may enter development selection.',
            'Confirm the special HD contextual baseline is harmonized or keep it outside the primary behavioral selection contest; keep the Western direct-sign baseline as a nonbehavioral control.',
            'Freeze the selector, tie tolerance, candidate grid, abstention rule and full-search permutation plan before recruitment.'
        ],
        'collection_protocol_candidate':{
            'two_separate_chats_or_interviewers':True,
            'interviewers_do_not_see_other_form_or_transcript':True,
            'participant_not_shown_feature_ids_model_names_or_partition_roles':True,
            'form_order':'Counterbalance ALPHA/BETA order across participants; any form collected before model selection is sealed and not exposed to the selector until the development selection receipt is frozen.',
            'participant_memory_limit':'Participants may remember prior sessions; record this limitation. The forms use different constructs and never repeat a scored construct for the same participant.',
            'followups':'Any follow-up inherits the form/partition of the question that triggered it. Do not use a development answer to choose a held-out probe.',
            'contamination':'If a response substantively supplies evidence for a feature assigned to the other form, mark that held-out feature contaminated and do not score it from that response.',
            'optional_sensitive_items':'Skip/refusal is valid. If a required feature is skipped or no opportunity occurred, it remains unknown and may make the corresponding model comparison indeterminate.'
        },
        'limits':[
            'This is a mathematical coverage-balanced candidate partition, not a validated questionnaire or proof of measurement independence.',
            'The 58 candidate prompts are new wording and have not undergone cognitive pretesting.',
            'The two forms each contain 29 candidate items; actual burden must be measured in pilot interviews.',
            'A model selected on development constructs and tested on held-out constructs is not validated across people until a sufficiently powered independent multi-person cohort is completed.',
            'Related but distinct constructs may be assigned to different forms; the same response or substantively duplicated construct may not be scored in both.'
        ]
    }
    OUT_ITEMS.write_text(json.dumps({'schema':'life-patterns-model-feature-candidate-items-v01','status':'DEVELOPMENT_CANDIDATES_NOT_COGNITIVELY_TESTED','items':candidate_items},indent=2,ensure_ascii=False)+'\n')
    OUT_SPLIT.write_text(json.dumps(split,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({'items_file':str(OUT_ITEMS),'split_file':str(OUT_SPLIT),'items':len(candidate_items),'assignment_attempt':attempts,'coverage':split['model_family_coverage'],'ptolemy_min':min(min(x['alpha_count'],x['beta_count']) for x in pt_coverage),'lilly_min':min(min(x['alpha_count'],x['beta_count']) for x in li_coverage)},indent=2))

if __name__=='__main__': build()
