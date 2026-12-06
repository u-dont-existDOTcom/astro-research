#!/usr/bin/env python3
"""Adjudicate v01 model-feature/question mappings after independent review."""
from __future__ import annotations
import json, hashlib
from collections import defaultdict
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
R=ROOT/'tools/astrohd/reference/research'
SRC=R/'life_patterns_model_feature_question_crosswalk_v01.json'
BANK=R/'life_patterns_comprehensive_question_bank_v02.json'
PT=R/'ptolemy_iii13_planet_character_operational_v01.json'
LI=R/'lilly_cviii_planet_character_operational_v01.json'
HDA=R/'hd_complete_archetype_observable_v01.json'
OUT=R/'life_patterns_model_feature_question_crosswalk_v02.json'

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def set_map(f,direct,adjacent,limit,status,**extra):
    f['direct_question_ids']=direct; f['adjacent_question_ids']=adjacent
    f['measurement_limit']=limit; f['coverage_status']=status
    for k,v in extra.items(): f[k]=v

def build():
    d=json.loads(SRC.read_text()); bank=json.loads(BANK.read_text())
    shared={x['feature_id']:x for x in d['shared_features']}; hd={x['feature_id']:x for x in d['hd_specific_features']}
    # Western / shared source vocabulary: direct is intentionally conservative.
    set_map(shared['reflection'],[],['EP-CHOSEN-REFLECTION'],'The prompt combines contemplation, studying and enjoyable activities; it does not isolate deliberate reflection on abstract or important questions.','PARTIAL_OR_ADJACENT')
    set_map(shared['pleasure'],[],['SENSORY_ENJOYMENT'],'The prompt identifies sensory pleasures but does not measure prioritization of pleasure over practical considerations.','PARTIAL_OR_ADJACENT')
    set_map(shared['reliability'],[],['TF1-M03','EP-PROJECT-FOLLOWTHROUGH'],'Small voluntary commitments and personal project follow-through do not directly measure keeping important promises to other people when inconvenient.','PARTIAL_OR_ADJACENT')
    set_map(shared['sociability'],['TF1-A0'],['TF1-G18'],'TF1-A0 is one bipolar free-time preference item shared with solitude; it is not two independent indicators and does not quantify social engagement across settings.','DIRECT_BUT_LIMITED',direct_indicator_group='SOCIALITY_SOLITUDE_BIPOLAR',independent_indicator_count=1)
    set_map(shared['solitude'],['TF1-A0'],['EP-CHOSEN-REFLECTION'],'TF1-A0 is one bipolar free-time preference item shared with sociability; EP-CHOSEN-REFLECTION mixes solitude with contemplation, study and enjoyment.','DIRECT_BUT_LIMITED',direct_indicator_group='SOCIALITY_SOLITUDE_BIPOLAR',independent_indicator_count=1)
    set_map(shared['aesthetic'],['ART'],['SENSORY_ENJOYMENT'],'ART contains two distinct subquestions; only the second (appreciation of art/beauty) is relevant. It must be split into an atomic item before scoring.','DIRECT_BUT_LIMITED',direct_subitem='ART appreciation only; ART production is not this feature')
    set_map(shared['faith_practice'],['BELIEF'],[],'BELIEF combines religious observance, meditation, philosophical reflection and secular worldview; only the practice options are relevant, and frequency/duration are not isolated.','DIRECT_BUT_LIMITED',direct_subitem='religious/spiritual practice options only; do not score worldview')
    set_map(shared['inquiry'],[],['TF1-G01','TF1-G04','EP-EVIDENCE-REASON'],'Problem-solving and evidence use are adjacent to sustained curiosity but do not measure investigation beyond immediate necessity. MYSTERY is a composite item that mixes divination with science/philosophy and is not used.','PARTIAL_OR_ADJACENT')
    set_map(shared['invention'],[],['TF1-G04','ART'],'Troubleshooting and creative production do not directly establish a repeated tendency to devise new methods; ART is also a two-part item.','PARTIAL_OR_ADJACENT')
    set_map(shared['learning'],['LEARNING_HISTORY'],['S01','TF1-G01'],'The optional life-history item directly asks about actual learning, but does not measure a bounded recent rate of sustained study.','DIRECT_BUT_LIMITED')
    set_map(shared['detail'],[],['TF1-D0','S01'],'Practice refinement is adjacent; TF1-G17 measures correcting factual errors, not painstaking detail checking.','PARTIAL_OR_ADJACENT')
    set_map(shared['practical'],[],['TF1-G04','S02','S03','EP-PROJECT-FOLLOWTHROUGH'],'Troubleshooting and self-initiated projects do not establish a general tendency to organize and implement practical affairs. S02/S03 may describe one linked episode, not independent examples.','PARTIAL_OR_ADJACENT',shared_episode_group='S02-S03')
    set_map(shared['work'],[],['S15','S12','S13','TF1-G16'],'Persistence on selected projects and workload recovery do not establish ordinary sustained effort across meaningful tasks; vocational biography is contextual, not a trait score.','PARTIAL_OR_ADJACENT')
    set_map(shared['firmness'],[],['BELIEF_CHANGE','S20'],'Belief stability and changed priorities are adjacent to maintaining a settled position under opposition; keep distinct from change_mind and do not count one answer twice.','PARTIAL_OR_ADJACENT',related_construct_cluster='BELIEF_CHANGE_FIRMNESS')
    set_map(shared['change_mind'],['BELIEF_CHANGE'],['S20'],'BELIEF_CHANGE directly asks about changes in important beliefs/convictions but not practical purposes; the item is optional and lifetime retrospective.','DIRECT_BUT_LIMITED',related_construct_cluster='BELIEF_CHANGE_FIRMNESS')
    set_map(shared['deliberation'],[],['S03','TF1-G01'],'The current questions do not directly measure deliberate consideration of consequences before consequential decisions; S03 may share an episode with S02.','PARTIAL_OR_ADJACENT',shared_episode_group='S02-S03')
    set_map(shared['discussion'],[],['TF1-G02','EP-EVIDENCE-REASON'],'Explaining or making a case in disagreement is not the same as regularly seeking reasoned discussion. MYSTERY is excluded because it bundles unrelated interests.','PARTIAL_OR_ADJACENT')
    set_map(shared['eloquence'],[],['TF1-G02','S08'],'Tailoring explanations and narrative content do not independently measure fluent/effective communication; self-report is perceived fluency, not listener-rated performance.','PARTIAL_OR_ADJACENT')
    set_map(shared['aspiration'],[],['TF1-G16'],'Meaningful effort is adjacent to long-range aspiration; vocational/public-status history is contextual biography, not evidence of ambition.','PARTIAL_OR_ADJACENT')
    set_map(shared['leadership'],[],['EP-LEADERSHIP-HISTORY','S09','S10','TF1-G06'],'Coordination and informal influence do not necessarily mean taking command when a group needs direction.','PARTIAL_OR_ADJACENT')
    set_map(shared['anger'],[],[],'ANGER_REPAIR measures duration of grievance, not frequency, onset or outward expression of anger. S18/S19 concern another person’s distress.','NOT_COVERED')
    set_map(shared['confrontation'],[],[],'Reasoned disagreement and error correction do not measure initiating or sustaining confrontations or quarrels.','NOT_COVERED')
    set_map(shared['harshness'],[],[],'The current bank does not directly measure stern or harsh treatment of others; correcting an error is not equivalent.','NOT_COVERED')
    set_map(shared['compassion'],['S19'],['S18'],'S19 asks about the respondent’s action after distress in a close relationship; this is direct but narrow and socially desirable self-report, not independent observation.','DIRECT_BUT_LIMITED',direct_subitem='reported behavior after close other is distressed')
    set_map(shared['generosity'],[],['RECIPROCITY','TF1-G19','S17'],'Helping/receiving support and fair contributions are adjacent but do not directly measure voluntary giving beyond obligation; self-report is socially desirable.','PARTIAL_OR_ADJACENT')
    set_map(shared['sociability'],['TF1-A0'],['TF1-G18'],'TF1-A0 is one bipolar free-time preference item shared with solitude; it is not two independent indicators and does not quantify social engagement across settings.','DIRECT_BUT_LIMITED',direct_indicator_group='SOCIALITY_SOLITUDE_BIPOLAR',independent_indicator_count=1)
    set_map(shared['solitude'],['TF1-A0'],['EP-CHOSEN-REFLECTION'],'TF1-A0 is one bipolar free-time preference item shared with sociability; EP-CHOSEN-REFLECTION mixes solitude with contemplation, study and enjoyment.','DIRECT_BUT_LIMITED',direct_indicator_group='SOCIALITY_SOLITUDE_BIPOLAR',independent_indicator_count=1)
    set_map(shared['trust_caution'],[],[],'Evidence-seeking and independent feedback do not establish interpersonal suspicion or caution before clear evidence.','NOT_COVERED')
    set_map(shared['frankness'],[],['TF1-F0','S08','PRIVACY'],'Audience adaptation, narrative expression and general privacy do not directly measure openly stating one’s intentions or opinions.','PARTIAL_OR_ADJACENT')
    set_map(shared['self_restraint'],[],['TF1-G19','TF1-M03'],'Commitment follow-through and balancing requests do not directly measure restraint of immediate desires when they conflict with commitments.','PARTIAL_OR_ADJACENT')
    set_map(shared['lavish_spending'],[],[],'RESOURCES and desired uses of extra money are not actual spending behavior; no amounts or account details are requested.','NOT_COVERED')
    set_map(shared['boasting'],[],[],'Recognition preference and actual public status do not measure unprompted self-promotion; self-report would also be socially desirable.','NOT_COVERED')
    set_map(shared['faultfinding'],[],[],'Correcting factual errors is not equivalent to criticizing faults in other people or their conduct.','NOT_COVERED')
    set_map(shared['modesty'],[],[],'Recognition preference and privacy do not directly measure how someone presents their own achievements; self-report may be socially desirable.','NOT_COVERED')
    set_map(shared['risk'],[],[],'Starting projects and choosing novelty do not measure choosing options with meaningful uncertainty or potential loss.','NOT_COVERED')
    set_map(shared['cheerfulness'],[],[],'Playfulness and awe are not equivalent to ordinary cheerful expression or mood.','NOT_COVERED')
    set_map(shared['timidity'],[],[],'Quietness or solitude does not establish fear-based inhibition; the current bank does not ask about this directly.','NOT_COVERED')
    # HD-specific mappings: direct only where the actual question directly elicits the feature.
    set_map(hd['persuasion_capacity'],['TF1-G05'],['S07'],'TF1-G05 asks how an actual attempt to persuade tends to go. S05 concerns strategy/use; S07 is a recalled success indicator, not a separate direct capacity measure.','DIRECT_BUT_LIMITED')
    set_map(hd['persuasion_use'],[],['S05','S06','TF1-G05'],'Existing prompts do not quantify deliberate use of persuasive framing with a defined opportunity denominator; keep distinct from persuasion capacity.','PARTIAL_OR_ADJACENT')
    set_map(hd['narrative_expression'],[],['TF1-G02','S08'],'Explanation tailoring and general storytelling are adjacent; no direct bounded measure of using personal narratives to communicate lessons.','PARTIAL_OR_ADJACENT')
    set_map(hd['projection_expectations'],[],[],'Current prompts do not establish what problems others repeatedly expect the participant to solve; self-report of others’ expectations would need source qualification.','NOT_COVERED')
    set_map(hd['unsolicited_recognition'],[],[],'Recognition preference or status history is not evidence that others independently identified an aptitude and sought it out.','NOT_COVERED')
    set_map(hd['verbal_group_guidance'],[],['S09','S10','TF1-G06','TF1-G23'],'Coordination and noticing group needs are adjacent; uptake of verbal suggestions in groups is not directly measured.','PARTIAL_OR_ADJACENT')
    set_map(hd['practice_perfection'],[],['TF1-D0','S01'],'Fine-grained practice is adjacent but not a direct measure of deliberate repetition to perfect execution after basic competence.','PARTIAL_OR_ADJACENT')
    set_map(hd['mastery_as_end'],[],['TF1-G16','S01','S15'],'Meaningful effort and practice do not directly establish continued refinement after a practical goal is already met.','PARTIAL_OR_ADJACENT')
    set_map(hd['regular_rhythm'],[],['S14'],'Novelty/familiarity preference does not measure actual recurring daily or weekly rhythms.','PARTIAL_OR_ADJACENT')
    set_map(hd['burst_rest'],[],['TF1-G15','S12','S13'],'Energy and workload recovery are adjacent; the current questions do not establish a recurring burst/rest activity pattern. S12/S13 may be chained within one episode.','PARTIAL_OR_ADJACENT',shared_episode_group='S12-S13')
    set_map(hd['completion_pull'],[],['TF1-M03','TF1-G22','S15'],'Commitment, attention resumption and project follow-through do not directly measure the mental pull of unfinished work when no deadline exists.','PARTIAL_OR_ADJACENT')
    set_map(hd['experiential_revision'],[],['TF1-G04','TF1-G01','S01'],'Troubleshooting and learning from practice are adjacent but do not directly establish revising a method based on observed outcomes.','PARTIAL_OR_ADJACENT')
    set_map(hd['novelty_motive'],[],['TF1-ROUTINE-CHANGE','S14'],'Preference for new experiences is adjacent but does not isolate novelty as a motive when practical value is held constant.','PARTIAL_OR_ADJACENT')
    set_map(hd['status_ladder'],[],[],'Recognition preferences and biography about public status do not establish active pursuit of advancement in rank or hierarchy.','NOT_COVERED')
    set_map(hd['competition_win'],[],[],'The current bank does not distinguish desire to outperform others from self-improvement or shared achievement.','NOT_COVERED')
    set_map(hd['meaningful_struggle'],[],['TF1-G16','S15','S12'],'Meaningful effort and project persistence are adjacent; S12/S15 may refer to the same selected project and are not independent examples.','PARTIAL_OR_ADJACENT',shared_episode_group='S12-S15')
    set_map(hd['resource_control'],[],['TF1-M11','S17'],'Fair shared contributions are adjacent but do not establish preference for controlling resource allocation.','PARTIAL_OR_ADJACENT')
    set_map(hd['low_consequence_correction'],['TF1-G17'],['S16'],'TF1-G17 directly asks about correcting a minor factual error without practical consequence; S16 is an adjacent disagreement context.','DIRECT_BUT_LIMITED')
    set_map(hd['reciprocal_support'],[],['S17','TF1-M11','TF1-PREFER-EXCHANGE','RECIPROCITY'],'S17 addresses fairness of agreed contributions; RECIPROCITY measures giving/receiving help. Neither alone directly measures the source-defined balance of reciprocal support.','PARTIAL_OR_ADJACENT')
    set_map(hd['selective_disclosure'],[],['PRIVACY','TF1-F0'],'PRIVACY asks general self-disclosure and preference; it does not isolate selective disclosure by audience and relationship.','PARTIAL_OR_ADJACENT')
    set_map(hd['notice_needs'],[],[],'S18/S19 concern response to an already recognized distress situation; they do not establish noticing another person’s need before a request.','NOT_COVERED')
    set_map(hd['mood_social_expression'],[],[],'Mood influence or general social energy does not measure how the respondent’s own mood changes their social expression.','NOT_COVERED')

    # Refresh module provenance after adjudication.
    optional={q['id'] for q in bank['questions']['optional_topics']}; experience={q['id'] for q in bank['questions']['experience_and_meaning']}; probes={q['id'] for q in bank['questions']['conditional_microprobes']}
    for f in d['shared_features']+d['hd_specific_features']:
        f['direct_question_modules']={q:('optional' if q in optional else 'experience' if q in experience else 'conditional' if q in probes else 'core_or_supplemental') for q in f['direct_question_ids']}
        f['adjacent_question_modules']={q:('optional' if q in optional else 'experience' if q in experience else 'conditional' if q in probes else 'core_or_supplemental') for q in f['adjacent_question_ids']}

    pt=json.loads(PT.read_text()); li=json.loads(LI.read_text()); hda=json.loads(HDA.read_text())
    pt_used=set().union(*(set(r.get(k,{})) for r in pt['profiles'] for k in ('dignified','opposite')))
    li_used=set().union(*(set(r.get(k,{})) for r in li['profiles'] for k in ('strong','weak')))
    hda_used=set().union(*(set(r['direct'])|set(r['proxy']) for r in hda['rules']))
    for f in d['shared_features']:
        fid=f['feature_id']; f['western_selector_uses_feature']=fid in pt_used; f['lilly_selector_uses_feature']=fid in li_used; f['hd_archetype_uses_feature']=fid in hda_used
        f['hd_western_semantic_equivalence']='NOT_ADJUDICATED_SAME_KEY_DOES_NOT_PROVE_SAME_HISTORICAL_CONSTRUCT' if fid in hda_used else 'NOT_APPLICABLE_TO_HD_ARCHETYPE_MAP'
    # Add evidence-source limitations.
    reputation={'projection_expectations','unsolicited_recognition','verbal_group_guidance','eloquence','talk','boasting','modesty','harshness','faultfinding'}
    socially_desirable={'compassion','generosity','reliability','self_restraint','modesty','boasting','harshness','timidity','faith_practice'}
    for f in d['shared_features']+d['hd_specific_features']:
        fid=f['feature_id']; flags=[]
        if fid=='deception': flags.append('NOT_ADMISSIBLE_FROM_SELF_REPORT')
        if fid in reputation: flags.append('SELF_REPORT_IS_PERCEIVED_REPUTATION_NOT_INDEPENDENT_OBSERVATION')
        if fid in socially_desirable: flags.append('HIGH_SOCIAL_DESIRABILITY_OR_SELF_PRESENTATION_RISK')
        if fid in {'lavish_spending','risk','status_ladder','resource_control'}: flags.append('CONTEXT_AND_OPPORTUNITY_DEPENDENT')
        f['self_report_quality_flags']=flags
    # Semantic relatedness risk groups: do not automatically force all into one form.
    clusters={
      'SOCIALITY_TALK_MOOD':['sociability','solitude','talk','mood_social_expression'],
      'BELIEF_CHANGE_FIRMNESS':['change_mind','firmness'],
      'COMMUNICATION_INFLUENCE':['eloquence','persuasion_capacity','persuasion_use','narrative_expression','frankness','selective_disclosure'],
      'GROUP_DIRECTION':['leadership','verbal_group_guidance','resource_control','projection_expectations','unsolicited_recognition'],
      'INQUIRY_LEARNING_REFLECTION':['inquiry','discussion','learning','reflection','invention','experiential_revision','faith_practice'],
      'ERROR_CONFLICT_AFFECT':['low_consequence_correction','detail','faultfinding','harshness','confrontation','anger','trust_caution','timidity'],
      'HELP_SUPPORT':['compassion','generosity','notice_needs','reciprocal_support'],
      'WORK_MASTERY_FOLLOWTHROUGH':['work','meaningful_struggle','mastery_as_end','practice_perfection','completion_pull','reliability','practical'],
      'RHYTHM_NOVELTY_RISK':['burst_rest','regular_rhythm','novelty_motive','risk'],
      'STATUS_ACHIEVEMENT':['aspiration','status_ladder','unsolicited_recognition','boasting','modesty','competition_win'],
      'PLEASURE_AESTHETIC_SPENDING':['pleasure','aesthetic','cheerfulness','lavish_spending','self_restraint','deliberation']
    }
    for f in d['shared_features']+d['hd_specific_features']:
        f['related_construct_clusters']=[name for name,ids in clusters.items() if f['feature_id'] in ids]

    # Explicitly account for all questionnaire items not used in the current feature map.
    mapped={q for f in d['shared_features']+d['hd_specific_features'] for q in f['direct_question_ids']+f['adjacent_question_ids']}
    all_q={q['id']:q for group in bank['questions'].values() for q in group}
    unmapped=[]
    for qid,q in sorted(all_q.items()):
        if qid in mapped: continue
        group=next(g for g,items in bank['questions'].items() if any(z['id']==qid for z in items))
        if group=='experience_and_meaning': reason='Subjective experience/meaning module; no executable feature in the current HD/Western person-specific selector. Keep separately consented and unscored.'
        elif group=='optional_topics': reason='Biographical or contextual topic not mapped to a current executable model feature; may be useful context or future research but not trait-score evidence.'
        elif group=='conditional_microprobes': reason='Conditional evidence/process probe not mapped to a current executable model feature; do not score as a trait.'
        else: reason='No direct or sufficiently specific mapping to the current executable model-feature vocabulary was admitted.'
        unmapped.append({'question_id':qid,'module':group,'question':q.get('question'),'status':'UNMAPPED_TO_CURRENT_EXECUTABLE_FEATURES','reason':reason})

    all_features=d['shared_features']+d['hd_specific_features']; qmap=defaultdict(set); direct_map=defaultdict(set)
    for f in all_features:
        for q in f['direct_question_ids']+f['adjacent_question_ids']: qmap[q].add(f['feature_id'])
        for q in f['direct_question_ids']: direct_map[q].add(f['feature_id'])
    def comps(qmap):
        parent={f['feature_id']:f['feature_id'] for f in all_features}
        def find(a):
            while parent[a]!=a: parent[a]=parent[parent[a]];a=parent[a]
            return a
        def union(a,b):
            a,b=find(a),find(b)
            if a!=b: parent[b]=a
        for fs in qmap.values():
            fs=sorted(fs)
            for z in fs[1:]: union(fs[0],z)
        groups=defaultdict(set)
        for k in parent: groups[find(k)].add(k)
        return [sorted(v) for v in sorted(groups.values(),key=lambda z:(-len(z),sorted(z)[0]))]
    dc=comps(direct_map); ac=comps(qmap)
    def summary(items): return {'total':len(items),'direct_but_limited':sum(x['coverage_status']=='DIRECT_BUT_LIMITED' for x in items),'partial_or_adjacent':sum(x['coverage_status']=='PARTIAL_OR_ADJACENT' for x in items),'not_covered':sum(x['coverage_status']=='NOT_COVERED' for x in items),'not_admissible_from_self_report':sum(x['coverage_status']=='NOT_ADMISSIBLE_FROM_SELF_REPORT' for x in items)}
    d['schema']='astrohd-model-feature-question-crosswalk-v02'; d['status']='ADJUDICATED_DEVELOPMENT_COVERAGE_AUDIT_NOT_VALIDATION_NOT_SPLIT_READY'
    d['coverage_summary']={'shared_source_vocabulary_37':summary(d['shared_features']),'hd_specific_22':summary(d['hd_specific_features']),'all_59':summary(all_features),'mapped_distinct_question_ids':len(mapped),'unmapped_question_item_count':len(unmapped)}
    d['unmapped_question_items']=unmapped
    d['question_overlap']={'direct_scoring_question_to_feature_ids':{k:sorted(v) for k,v in sorted(direct_map.items())},'direct_scoring_components':dc,'direct_scoring_component_count':len(dc),'all_current_question_to_feature_ids':{k:sorted(v) for k,v in sorted(qmap.items())},'potential_contamination_components':ac,'potential_contamination_component_count':len(ac),'rule':'A single response cannot be scored as independent evidence for multiple features in different partitions. Adjacent items are not scoring evidence. Semantic related-construct clusters are risk groupings, not automatic must-link rules; the independent item must directly elicit only its target construct.'}
    d['independent_review']={'reviewer':'Claude Opus via isolated Claude Code CLI context','date_utc':'2026-12-06','review_scope':'The public 83-item question bank and v01 feature/question crosswalk only; no participant answers, birth records, charts or individual fit results.','main_verdict':'Current 83-item bank is not ready for a construct-disjoint development/held-out split. The first-pass mapping overstated direct coverage and under-recorded cross-loading, unmeasured features and source-quality limits.','adopted_corrections':['Downgraded reflection, pleasure, selective disclosure, reciprocal support and reliability from direct to adjacent.','Kept persuasion capacity direct only through TF1-G05; method/use prompts do not independently measure capacity.','Kept TF1-A0 as one bipolar sociability/solitude indicator, not two independent measures.','Restricted ART to its appreciation subquestion and BELIEF to practice options.','Removed unsupported life-circumstance and reputation proxies from trait scoring.','Excluded anger, lavish spending, risk, projection expectations, unsolicited recognition, mood-social expression, trust caution, harshness, boasting, faultfinding, modesty, cheerfulness and timidity from unsupported adjacent scoring.','Added source-semantic-equivalence, informant/reputation and social-desirability gates.','Listed all unmapped question items explicitly.'],'caution':'Related construct clusters are retained as a cross-loading risk map, not automatic must-link constraints. Distinct constructs may be in different forms only when each has a separate direct item and cross-loading is tested.'}
    d['partition_status']={'assigned':False,'status':'NOT_SPLIT_READY_WITH_CURRENT_83_ITEM_BANK','reasons':['Only a small minority of the 59 model features have direct, non-composite indicators in the current bank.','Several direct items are optional or conditional; one bipolar item is currently being counted for two opposing features.','The 37-key shared vocabulary is not proof that HD archetype and Western historical sources mean the same construct.','The bank contains unmapped biography/context and subjective-experience items that must remain unscored for this selector.','Some features concern others’ behavior or reputation and need independent informant/record evidence or must remain self-perceived only.','A single targeted item per feature is not item-level replication; construct-heldout validation and item-level replication are distinct designs.'],'next_gates':['Revise the 58 candidate prompts using the independent-review corrections.','Independently adjudicate semantic equivalence for the 26 HD-archetype/shared feature keys.','Conduct chart-blind cognitive pretests and coder calibration; freeze positive/negative/mixed/unknown/no-opportunity/refusal rules.','Test the candidate two-form partition with exact model-profile coverage and full-grid HD coverage masks.','Keep development selection and held-out evaluation blind and separate; test the full search multiplicity by permutation.','Measure prior astrology/Human Design knowledge in a separate post-interview metadata form, not during behavioral questioning.']}
    d['limits'] += ['The source vocabulary contains 37 Ptolemy definitions, but at least one feature key (aspiration) is not used by a current Western profile; distinguish source vocabulary from actual selector usage.','A common feature key used by HD archetype and Western code does not prove historical semantic equivalence; this requires a separate source adjudication.','A respondent-recalled statement by another person is not an independent informant report.','Item-level replication requires multiple independent indicators of the same construct; construct-heldout validation tests a different question and should not be described as item replication.']
    OUT.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({'out':str(OUT),'coverage':d['coverage_summary'],'unmapped':len(unmapped),'direct_components':len(dc),'all_components':len(ac),'largest_component':len(ac[0])},indent=2))

if __name__=='__main__':build()
