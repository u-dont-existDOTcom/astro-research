#!/usr/bin/env python3
"""Build a 58-item candidate bank with whole related-construct components assigned to one form; not frozen."""
from __future__ import annotations
import json, itertools
from collections import defaultdict
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
R=ROOT/'tools/astrohd/reference/research'
X=R/'life_patterns_model_feature_question_crosswalk_v02.json'
SEM=R/'life_patterns_source_feature_semantic_equivalence_audit_v03.json'
PT=R/'ptolemy_iii13_planet_character_operational_v01.json'
LI=R/'lilly_cviii_planet_character_operational_v01.json'
HDA=R/'hd_complete_archetype_observable_v01.json'
OUT_ITEMS=R/'life_patterns_model_feature_candidate_items_v03.json'
OUT_SPLIT=R/'life_patterns_two_form_split_candidate_v03.json'

PROMPTS={
'inquiry':'When a question interests you but has no immediate practical importance, what do you usually do to explore it, if anything?',
'invention':'Can you recall a recent time you devised a new method for doing something rather than using an existing one? What prompted it?',
'learning':'Over the past six months, what subjects or skills, if any, have you deliberately pursued beyond immediate requirements?',
'detail':'When you complete a task with important small details, how do you check whether the details are correct?',
'practical':'Think of a recent ordinary task that involved several steps. How did you decide what to do first and what to do next?',
'work':'When a task matters to you but progress is slow, what usually determines whether you continue working on it?',
'firmness':'When someone challenges a view that matters to you, what do you usually do next?',
'change_mind':'Can you recall a view you changed in the past year after new information? What changed your mind? If none, say so.',
'deliberation':'Think of a recent decision with meaningful consequences. What did you consider before choosing?',
'discussion':'How often do you choose to discuss ideas with other people when no practical decision depends on it?',
'eloquence':'When you explain an unfamiliar idea, what tends to happen? Do listeners usually understand, ask for clarification, or something else?',
'talk':'In an ordinary conversation, what is your usual balance between speaking and listening?',
'aspiration':'What longer-term goals, if any, have you actively worked toward in recent years?',
'faith_practice':'What religious, spiritual or contemplative practices, if any, are part of your ordinary life?',
'reflection':'What kinds of important or abstract questions, if any, do you deliberately set aside time to think about?',
'leadership':'Think of a recent group situation where no one had been assigned to guide the work. What role, if any, did you take?',
'confrontation':'When a disagreement becomes tense, what do you typically do next?',
'anger':'In ordinary frustrating situations, how often do you become visibly angry, if at all?',
'harshness':'When someone makes a mistake that affects your work, how do you usually respond to them?',
'compassion':'When someone close to you is distressed, what do you usually do?',
'generosity':'When someone asks for help, what usually determines how much time or resources you offer?',
'sociability':'When you have free time and no plans, how often do you actively look for company?',
'solitude':'When you have free time and no plans, how often do you choose to spend it on your own?',
'trust_caution':'Before relying on someone you do not know well, what do you usually want to know or see?',
'frankness':'When you disagree with someone or have a preference, how directly do you usually express it?',
'self_restraint':'When an immediate desire conflicts with a commitment you have made, what do you usually do?',
'pleasure':'What kinds of enjoyable sensory experiences do you tend to seek out, if any?',
'aesthetic':'In the past month, how often have you deliberately made time for art, music or beauty simply because you enjoy it?',
'lavish_spending':'When you have discretionary resources, what kinds of purchases or experiences are you most willing to spend more on?',
'boasting':'In everyday conversation, how often do you mention your own achievements or status without being asked?',
'faultfinding':'When you notice a minor flaw in someone else’s work that does not affect the outcome, what do you usually do?',
'reliability':'Think of the most recent time a commitment became inconvenient. What did you do?',
'modesty':'When describing a success, what do you tend to say about your own contribution?',
'risk':'Think of a recent decision where one option involved a meaningful chance of loss or failure. How did you choose?',
'cheerfulness':'In ordinary interactions, how often do you express a cheerful or upbeat tone?',
'timidity':'When you want to speak or act but hesitate, what usually holds you back?',
'persuasion_capacity':'Think of a recent time you deliberately tried to change someone’s view. What happened afterward, and what makes you think your explanation influenced them?',
'persuasion_use':'When you want someone to agree with a point, how do you usually present it?',
'narrative_expression':'When explaining an important idea, how often do you use a personal story or experience to make the point?',
'projection_expectations':'In the past year, what kinds of help, if any, have people asked you for without you offering first?',
'unsolicited_recognition':'Have people ever identified an ability of yours and asked you to use it before you offered? What happened? None is a valid answer.',
'verbal_group_guidance':'In a group where you have no formal authority, what tends to happen when you suggest a course of action?',
'practice_perfection':'After you can perform a skill adequately, what do you usually do to improve it?',
'mastery_as_end':'Once a practical goal is met, do you tend to keep refining the skill? If so, what draws you to continue?',
'regular_rhythm':'What recurring routines, if any, do you maintain in a typical week?',
'burst_rest':'Over the past three months, how would you describe the rhythm of your activity: steady, in bursts with substantial rest, or something else?',
'completion_pull':'When a project is unfinished but has no deadline, what usually happens to it?',
'experiential_revision':'Think of the last time a method did not work as expected. What did you change, if anything, on the next attempt?',
'novelty_motive':'When two options are similarly useful and practical, what tends to influence your choice of the unfamiliar versus the familiar one?',
'status_ladder':'Have you actively pursued advancement in rank or formal responsibility in the past few years? What happened? None is valid.',
'competition_win':'When you compete with someone, what matters most to you about the outcome?',
'meaningful_struggle':'Think of a difficult pursuit you continued despite slow progress. What made you continue?',
'resource_control':'When a group has shared resources, how involved do you prefer to be in deciding how they are allocated?',
'low_consequence_correction':'When you notice a minor factual error that has no practical consequence, what do you usually do?',
'reciprocal_support':'In an ongoing relationship, how do you and the other person usually decide what support or contribution is fair?',
'selective_disclosure':'When deciding whether to share a personal experience, what influences what you tell different people?',
'notice_needs':'How often do you notice that someone may need practical or emotional support before they ask?',
'mood_social_expression':'In otherwise similar social settings, how does your willingness to talk or engage change when your mood changes?'
}
TIME_WINDOWS={
 'learning':'past_six_months','change_mind':'past_year','aesthetic':'past_month','anger':'past_month','boasting':'past_month','cheerfulness':'past_month','sociability':'past_month','solitude':'past_month','generosity':'past_month','faith_practice':'typical_month','reflection':'typical_week','regular_rhythm':'typical_week','burst_rest':'past_three_months','reliability':'past_six_months','aspiration':'past_three_years','status_ladder':'past_three_years','projection_expectations':'past_year','unsolicited_recognition':'past_three_years','novelty_motive':'past_six_months','notice_needs':'past_month','mood_social_expression':'past_month'
}
SENSITIVE={'faith_practice','anger','confrontation','harshness','generosity','compassion','trust_caution','lavish_spending','boasting','modesty','faultfinding','timidity','status_ladder','resource_control','selective_disclosure','competition_win','risk','reciprocal_support'}
SELF_PERCEPTION={'eloquence','talk','persuasion_capacity','projection_expectations','unsolicited_recognition','verbal_group_guidance','boasting','modesty','harshness','faultfinding'}

def feature_set(profile,fields):
    out=set()
    for field in fields:
        value=profile.get(field,{})
        if isinstance(value,dict):out.update(value)
    return out-{'deception'}

def build():
    x=json.loads(X.read_text());pt=json.loads(PT.read_text());li=json.loads(LI.read_text());hda=json.loads(HDA.read_text());sem=json.loads(SEM.read_text())
    shared_all={f['feature_id']:f for f in x['shared_features'] if f['feature_id']!='deception'}
    hd={f['feature_id']:f for f in x['hd_specific_features']}
    pt_used=set().union(*(set(r.get(k,{})) for r in pt['profiles'] for k in ('dignified','opposite')))-{'deception'}
    li_profiles=[feature_set(r,['strong','weak']) for r in li['profiles']]
    li_used=set().union(*li_profiles)
    hda_features=set().union(*(set(r['direct'])|set(r['proxy']) for r in hda['rules']))-{'deception'}
    pt_features={k:v for k,v in shared_all.items() if k in pt_used}
    hda_only={k:v for k,v in shared_all.items() if k in hda_features and k not in pt_used}
    lilly_only={k:v for k,v in shared_all.items() if k in li_used and k not in pt_used and k not in hda_only}
    shared={**pt_features,**hda_only,**lilly_only}
    features={**shared,**hd}
    if len(features)!=58 or set(PROMPTS)!=set(features):
        raise ValueError(f'Feature/prompt mismatch: features={len(features)} missing={set(features)-set(PROMPTS)} extra={set(PROMPTS)-set(features)}')
    # Join every feature that appears in the same reviewer-defined related-construct
    # cluster. A connected component is indivisible in this candidate partition.
    cluster_members=defaultdict(set)
    for fid,f in features.items():
        for name in f.get('related_construct_clusters',[]):
            cluster_members[name].add(fid)
    parent={fid:fid for fid in features}
    def find(fid):
        while parent[fid]!=fid:
            parent[fid]=parent[parent[fid]]
            fid=parent[fid]
        return fid
    def union(a,b):
        a,b=find(a),find(b)
        if a!=b: parent[b]=a
    for ids in cluster_members.values():
        ordered=sorted(ids)
        for fid in ordered[1:]: union(ordered[0],fid)
    component_map=defaultdict(set)
    for fid in features: component_map[find(fid)].add(fid)
    components=sorted(component_map.values(),key=lambda ids:(-len(ids),sorted(ids)[0]))
    if sum(map(len,components))!=58 or len(components)!=10:
        raise ValueError({'component_count':len(components),'sizes':[len(z) for z in components]})
    component_rows=[]
    for i,ids in enumerate(components,1):
        names=sorted(name for name,members in cluster_members.items() if members & ids)
        component_rows.append({'component_id':f'CC-{i:02d}','feature_ids':sorted(ids),'feature_count':len(ids),'cluster_names':names})

    pt_profiles=[feature_set(r,['dignified','opposite']) for r in pt['profiles']]
    li_profiles=[feature_set(r,['strong','weak']) for r in li['profiles']]
    pt_used=set().union(*pt_profiles)
    li_used=set().union(*li_profiles)
    # Enumerate every whole-component 29/29 split; rank by Western-profile
    # coverage first, then balance of the four actual model-family feature sets.
    candidates=[]
    for bits in itertools.product((0,1),repeat=len(components)):
        dev=set().union(*(components[i] for i,b in enumerate(bits) if b))
        if len(dev)!=29: continue
        hold=set(features)-dev
        profile_counts=[len(dev&p) for p in pt_profiles+li_profiles]+[len(hold&p) for p in pt_profiles+li_profiles]
        deficit=sum(max(0,2-n) for n in profile_counts)
        min_profile=min(profile_counts)
        family_counts={
            'ptolemy':(len(dev&pt_used),len(hold&pt_used)),
            'lilly':(len(dev&li_used),len(hold&li_used)),
            'hd_archetype':(len(dev&hda_features),len(hold&hda_features)),
            'hd_specific':(len(dev&set(hd)),len(hold&set(hd)))
        }
        family_imbalance=sum(abs(a-b) for a,b in family_counts.values())
        candidates.append((deficit,-min_profile,family_imbalance,tuple(bits),dev,hold,profile_counts,family_counts))
    if not candidates: raise RuntimeError('No exact 29/29 whole-component partition exists')
    candidates.sort(key=lambda z:(z[0],z[1],z[2],z[3]))
    deficit,neg_min,family_imbalance,bits,dev,hold,profile_counts,family_counts=candidates[0]
    if deficit: raise RuntimeError('No whole-component partition preserves at least two features per Western source profile')
    if len(dev)!=29 or len(hold)!=29 or dev&hold or dev|hold!=set(features):
        raise AssertionError('Partition invariant failed')
    # Every named semantic cluster must remain entirely within one form.
    cluster_assignments={}
    for name,ids in sorted(cluster_members.items()):
        a=ids&dev; b=ids&hold
        if a and b: raise AssertionError('Related-construct cluster crosses forms: '+name)
        cluster_assignments[name]={'form':'A' if a else 'B','feature_ids':sorted(ids)}
    if any(len(dev&p)<2 or len(hold&p)<2 for p in pt_profiles+li_profiles):
        raise AssertionError('Western source-profile coverage fell below two')
    sem_by={z['feature_id']:z for z in sem['items']}
    items=[]
    for fid,f in sorted(features.items()):
        eq=sem_by.get(fid)
        eq_status=eq['semantic_equivalence_status'] if eq else ('HD_SPECIFIC_SOURCE_FEATURE' if fid in hd else 'SOURCE_SPECIFIC_OR_SINGLE_FAMILY')
        items.append({
            'question_id':('MFW-' if fid in shared else 'MHD-')+fid.upper(),
            'feature_id':fid,'feature_definition':f.get('source_definition'),
            'source_domains':f.get('source_domains') or [f.get('source_domain')],
            'model_families':f.get('model_families') or ['hd_specific'],
            'feature_definition_source_family':'Ptolemy III.13 vocabulary key (source equivalence not yet adjudicated)' if fid in shared_all else 'HD-specific source map',
            'source_semantic_equivalence_status':eq_status,
            'candidate_question':PROMPTS[fid],
            'reference_period_candidate':TIME_WINDOWS.get(fid,'recent_relevant_opportunity_or_participant_defined_period'),
            'calibration':'Ask only the one clarification needed: reference period, opportunity denominator, frequency, intensity, context or counterexample. Do not force exact counts.',
            'form':'A' if fid in dev else 'B',
            'partition_role':'DEVELOPMENT' if fid in dev else 'HELD_OUT',
            'sensitivity':'SENSITIVE_OPTIONAL' if fid in SENSITIVE else 'ORDINARY_OPTIONAL',
            'self_report_quality':'SELF_PERCEPTION_ONLY_OR_RECALLED_OTHERS_REPORT' if fid in SELF_PERCEPTION else 'SELF_REPORT_BEHAVIORAL_CANDIDATE',
            'current_v2_coverage_status':f['coverage_status'],
            'existing_direct_question_ids':f['direct_question_ids'],
            'existing_adjacent_question_ids':f['adjacent_question_ids'],
            'related_construct_clusters':f.get('related_construct_clusters',[]),
            'candidate_status':'NEW_WORDING_NOT_COGNITIVELY_TESTED',
            'coding_status':'NO_FROZEN_POSITIVE_NEGATIVE_MIXED_UNKNOWN_RULE',
            'participant_sees_feature_id_or_partition':False,
            'participant_may_skip':True
        })
    ptcov=[]
    for i,p in enumerate(pt_profiles,1):
        raw=pt['profiles'][i-1]
        ptcov.append({'profile_id':f'PT-{i:02d}','bodies':raw.get('bodies',[]),'features':len(p),'form_a':len(p&dev),'form_b':len(p&hold)})
    licov=[]
    for i,p in enumerate(li_profiles,1):
        raw=li['profiles'][i-1]
        licov.append({'profile_id':f'LI-{i:02d}','body':raw.get('body'),'features':len(p),'form_a':len(p&dev),'form_b':len(p&hold)})
    def counts(ids):return {'form_a':len(dev&ids),'form_b':len(hold&ids),'total':len(ids)}
    clusters=defaultdict(lambda:{'form_a':[],'form_b':[]})
    for fid,f in features.items():
        for c in f.get('related_construct_clusters',[]):clusters[c]['form_a' if fid in dev else 'form_b'].append(fid)
    item_data={'schema':'life-patterns-model-feature-candidate-items-v03','status':'REVIEWED_NOT_READY_MATERIAL_REVISION_REQUIRED','item_count':58,'independent_review':'docs/astrohd/life_patterns_candidate_items_independent_review_20261206.md','review_summary':{'items':58,'material_revision_or_split':54,'minor_edits':3,'self_report_not_scored':1,'participant_use':'NOT_PERMITTED'},'items':items,'excluded_features':[{'feature_id':'deception','reason':'Intentional misrepresentation for advantage is not admissible from self-report alone; remains unknown unless a separate ethical independent-evidence design is approved.'}]}
    split={
      'schema':'life-patterns-two-form-feature-split-candidate-v03','status':'REJECTED_FOR_CONSTRUCT_HELDOUT_AFTER_INDEPENDENT_REVIEW','search_method':'exhaustive enumeration of all 2^10 whole-component partitions; ranked by source-profile coverage, then family balance', 'candidate_partition_count':len(candidates), 'selected_component_bits':list(bits),
      'assignment_rule':'All features connected through the first-pass reviewer-defined related-construct clusters remain in the same form. Exact 29/29 partition is selected by exhaustive search while preserving at least two features from every Ptolemy and Lilly source profile in each form; family balance is optimized second.',
      'independent_review':'docs/astrohd/life_patterns_candidate_items_independent_review_20261206.md',
      'construct_overlap_audit':'tools/astrohd/reference/research/life_patterns_construct_overlap_audit_v01.json',
      'rejection_reason':'The independent review identified 46 plausible cross-form feature links; when combined with the 11 first-pass clusters, all 58 features form one connected leakage component. It also identified domain segregation, one HD-specific relationship feature in form B, and 8/120 HD behavioral score arms with fewer than two static feature keys in one form. Do not call this construct-heldout validation or use the forms with participants.',
      'permitted_use':'Historical researcher-only code-key partition candidate; not a primary validation split and not participant-ready.',
      'form_counts':{'A_development':len(dev),'B_held_out':len(hold)},
      'forms':{'A':{'role':'DEVELOPMENT','feature_ids':sorted(dev)},'B':{'role':'HELD_OUT','feature_ids':sorted(hold)}},
      'coverage_is_code_key_balance_not_semantic_equivalence':True,
      'whole_related_construct_clusters_preserved':True,
      'related_construct_cluster_assignments':cluster_assignments,
      'indivisible_components':component_rows,
      'component_assignment':{row['component_id']:('A' if set(row['feature_ids'])<=dev else 'B') for row in component_rows},
      'profile_coverage_deficit':deficit,
      'minimum_source_profile_features_per_form':neg_min*-1,
      'source_semantic_equivalence_audit_counts':sem['counts'],
      'source_semantic_equivalence_audit':'life_patterns_source_feature_semantic_equivalence_audit_v03.json',
      'source_semantic_equivalence_status':'UNADJUDICATED_FOR_ALL_CROSS_FAMILY_OVERLAPS',
      'coverage':{
       'ptolemy_selector_used_features':counts(pt_used),
       'lilly_selector_used_features':counts(li_used),
       'hd_archetype_only_features':counts(set(hda_only)),
       'lilly_only_features':counts(set(lilly_only)),
       'hd_archetype_26':counts(hda_features),
       'hd_specific_22':counts(set(hd)),
       'ptolemy_rational_profile_features':counts({k for k,v in pt_features.items() if 'rational' in v['source_domains']}),
       'ptolemy_sensory_affective_profile_features':counts({k for k,v in pt_features.items() if 'sensory_affective' in v['source_domains']}),
       'hd_specific_domains':{d:counts({k for k,v in hd.items() if v['source_domain']==d}) for d in sorted({v['source_domain'] for v in hd.values()})},
       'family_balance_objective':{'sum_absolute_differences':family_imbalance,'counts':family_counts}
      },
      'western_profile_coverage':{'ptolemy':ptcov,'lilly':licov,'minimum_features_per_profile_per_form':2},
      'related_construct_clusters_crossing_forms':{},
      'collection_protocol':{
       'two_separate_chats_or_interviewers':True,
       'interviewers_do_not_see_other_form_or_transcript':True,
       'participant_not_shown_feature_ids_model_names_or_partition_roles':True,
       'form_order':'Counterbalance A/B order across participants; any form collected before selection is sealed and not exposed to the selector until the development receipt is frozen.',
       'followups':'A follow-up inherits the triggering item’s form. Do not use development answers to choose held-out probes.',
       'contamination':'If an answer substantively supplies evidence for a feature assigned to the other form, mark that held-out feature contaminated and do not score it from that response.',
       'prior_knowledge':'After both interviews and after behavioral coding is sealed, collect separate metadata on prior astrology/Human Design familiarity and whether the participant knows their own type/chart. Do not reveal or request chart values.',
       'skip':'Sensitive items may be skipped; skipped/no-opportunity/unknown/refusal are not negative evidence.'
      },
      'validation_distinctions':{
       'feature_key_heldout_candidate':'Each code feature key is assigned to one form only. This is not proof of construct independence: related-construct clusters may cross forms, and Ptolemy/Lilly/HD semantic equivalence is unadjudicated. If cognitive pretesting shows material cross-loading, move the whole related cluster to one form or exclude it from the primary held-out analysis. The development form selects one model (or preserves exact co-winners) per family; the held-out form evaluates only that frozen selection. No second search over all variants on held-out data.',
       'item_level_replication':'Not provided by this one-item-per-feature design. A separate measurement pretest with alternative indicators or independent informants is needed; it must not be conflated with construct-heldout validation.',
       'multi_person_validation':'Still requires a fresh independent participant cohort and a permutation test that repeats the full search over all candidate variants.'
      },
      'requirements_before_freeze':[
       'Independent review of all 58 candidate wordings and the source-feature definitions.',
       'Check that the ten connected related-construct components remain substantively coherent; revise the component graph if cognitive pretesting shows cross-component contamination.',
       'Chart-blind cognitive pretests and revision of every candidate item.',
       'A frozen blinded coding manual with positive, negative, mixed, unknown, no-opportunity and refusal rules.',
       'Independent adjudication of semantic equivalence for HD-archetype and Western shared feature keys.',
       'Synthetic full-grid coverage simulation for each HD archetype and HD-specific arm under both feature masks; report per-candidate known-item counts and matched-item sensitivity.',
       'Implement partition-masked scorers preserving model IDs, denominators, tie tolerance and abstention policy.',
       'Keep HD contextual/structural baseline separate unless harmonized; keep Western direct-sign baseline as a nonbehavioral control.',
       'Freeze the selector, held-out evaluator boundary, candidate grid and full-search permutation plan before recruitment.'
      ],
      'limits':['This is a whole-related-cluster code-key candidate partition, not a validated questionnaire or proof of construct independence.','The 58 prompts are new wording and have not been cognitively pretested.','Actual interview burden must be measured in pilot interviews.','The named semantic clusters are held intact, but their boundaries are human-authored hypotheses, not empirical correlation clusters; cognitive pretesting and pilot correlation analysis are still required before a construct-heldout claim.','The selector does not yet accept these feature masks; no scoring is executable from this manifest alone.']
    }
    OUT_ITEMS.write_text(json.dumps(item_data,indent=2,ensure_ascii=False)+'\n')
    OUT_SPLIT.write_text(json.dumps(split,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({'items':58,'form_counts':split['form_counts'],'coverage':split['coverage'],'ptolemy_min':min(min(z['form_a'],z['form_b']) for z in ptcov),'lilly_min':min(min(z['form_a'],z['form_b']) for z in licov),'crossing_clusters':len(split['related_construct_clusters_crossing_forms']),'components':len(component_rows),'candidate_partitions':len(candidates),'family_imbalance':family_imbalance},indent=2))
if __name__=='__main__':build()
