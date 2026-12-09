"""Integrity checks for the frozen BPHS Kalachakra candidate specification."""
from __future__ import annotations
import json
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SPEC=json.loads((ROOT/'tools/timing_tests/bphs_kalachakra_candidate_spec.json').read_text())

class KalachakraCandidateSpecTests(unittest.TestCase):
    def test_source_rules_are_frozen_but_external_parameters_are_not(self):
        self.assertTrue(SPEC['source_rules_frozen'])
        self.assertFalse(SPEC['external_astronomical_parameters_frozen'])
        self.assertFalse(SPEC['personal_scoring_authorized'])
        self.assertIn('NOT_PREDICTIVELY_VALIDATED',SPEC['status'])

    def test_all_three_birth_balance_methods_remain_separate_without_default(self):
        variants=SPEC['birth_balance_variants']
        self.assertEqual(len(variants),3)
        self.assertEqual({x['variant_id'] for x in variants},{
            'fixed_15_ghatika_divisor','actual_quarter_duration','longitude_fraction'})
        self.assertTrue(all(x['selected_default'] is False for x in variants))

    def test_three_outcome_families_remain_distinct(self):
        families={x['family_id']:x for x in SPEC['outcome_families']}
        self.assertEqual(families['chapter64_antardasha']['records'],58)
        self.assertEqual(families['goud_chapter65_rasi_dasha_in_amsa']['records'],108)
        self.assertEqual(families['vedicpupil_chapter65_navamsa_dasha']['records'],108)
        self.assertIn('no independent period arithmetic', families['vedicpupil_chapter65_navamsa_dasha']['timing_engine_relation'])
        self.assertIn('correlated outcome-interpretation arms', families['vedicpupil_chapter65_navamsa_dasha']['scoring_relation'])
        self.assertEqual(len(families),3)

    def test_source_variant_arms_are_preserved_without_selection(self):
        axes={x['axis']:x for x in SPEC['source_variant_axes']}
        for axis in ('birth_balance_formula','verse64_6_sun_amsa','verse64_25_lexical_reading',
                     'verse64_38_planet_compound','verse64_41_44_saturn_occurrence',
                     'chapter65_outcome_witness','ayanamsa','ephemeris_and_time_scale'):
            self.assertIn(axis,axes)
        self.assertEqual(axes['verse64_6_sun_amsa']['status'],'BOTH_RETAINED')
        self.assertEqual(axes['verse64_25_lexical_reading']['status'],'BOTH_RETAINED')
        self.assertEqual(axes['verse64_38_planet_compound']['status'],'BOTH_RETAINED')


    def test_moira_700_ayanamsa_grid_is_exact_and_unselected(self):
        m=SPEC['moira_7_0_0_ayanamsa_contract']
        self.assertEqual(m['software'],'moira-astro 7.0.0')
        self.assertEqual(m['base_system_count'],12)
        self.assertEqual(m['apparent_star_anchor_variant_count'],5)
        self.assertEqual(m['supported_named_option_count'],17)
        expected=[
            'Lahiri','Fagan-Bradley','Krishnamurti','Raman','Yukteshwar','Djwhal Khul',
            'True Chitrapaksha','De Luce','Aldebaran (15 Tau)','True Revati','True Pushya','True Mula',
            'True Chitrapaksha (apparent)','Aldebaran (15 Tau, apparent)','True Revati (apparent)',
            'True Pushya (apparent)','True Mula (apparent)'
        ]
        self.assertEqual(m['supported_named_options'],expected)
        self.assertEqual(len(m['supported_named_options']),17)
        self.assertEqual(len(set(m['supported_named_options'])),17)
        self.assertEqual(m['default_selection'],'none selected by the source; include all 17 as separate software-supported arms')
        self.assertEqual(m['mode'],'true (fixed by the Kalachakra date-derived astronomy implementation)')
        manifest=json.loads((ROOT/'tools/timing_tests/moira_7_0_0_kalachakra_options.json').read_text())
        self.assertEqual(manifest['ordered_supported_named_options'],m['supported_named_options'])
        self.assertEqual(manifest['base_systems'],m['supported_named_options'][:12])
        self.assertEqual(manifest['apparent_star_anchor_variants'],m['supported_named_options'][12:])
        self.assertEqual(manifest['default_ephemeris_provider']['provider'],'VSOP87+DE441')
        self.assertIn('EOP-first',manifest['time_scale_policy']['utc_to_ut1'])
        self.assertIn('naif0012.tls',manifest['time_scale_policy']['tt_to_tdb'])
        self.assertTrue(any('utc_to_ut1_with_truth' in x for x in manifest['time_scale_policy']['runtime_receipts_required']))
        axes={x['axis']:x for x in SPEC['source_variant_axes']}
        self.assertEqual(axes['ayanamsa']['arms'],m['supported_named_options'])
        self.assertIn('NO_DEFAULT',axes['ayanamsa']['status'])
        self.assertIn('already-sidereal',m['input_basis_scope']['supplied_sidereal'])
        self.assertIn('Selected named ayanamsa',m['input_basis_scope']['derived_moon'])
        self.assertFalse(SPEC['external_astronomical_parameters_frozen'])

    def test_moira_is_an_external_comparator_not_a_complete_replacement(self):
        x=SPEC['existing_implementation_scan']
        self.assertEqual(x['software'],'Moira / moira-astro 7.0.0')
        self.assertEqual(len(x['implemented_profiles']),2)
        self.assertIn('longitude fraction',x['santhanam_balance'])
        self.assertTrue(any('46.90-91' in v for v in x['material_noncoverage']))
        self.assertTrue(any('46.92' in v for v in x['material_noncoverage']))
        self.assertIn('NOT_A_COMPLETE_REPLACEMENT',x['disposition'])

    def test_apsavya_rules_and_goud_prose_note_are_not_conflated(self):
        a=SPEC['apsavya_interpretation']
        self.assertEqual(a['sequence_source'],'Chapter 46')
        self.assertEqual(a['outcome_source'],'Chapter 64 vv.56–58; Pramana vv.65.56–65.58')
        self.assertIn('without reversing it again',a['verse56'])
        self.assertIn('not a computable chart input',a['verse57'])
        self.assertIn('even if naturally malefic',a['verse58'])
        self.assertIn('translator explanatory prose',a['goud_prose_note'])

    def test_period_resolution_and_selection_adjustment_are_explicit(self):
        event=SPEC['event_coding_contract']
        self.assertIn('MD or AD interval',event['temporal_resolution'])
        self.assertIn('do not call',event['temporal_resolution'])
        self.assertIn('same event kind and certainty',event['semantic_match'])
        self.assertIn('strict event-type matches',event['strict_vs_broad'])
        self.assertIn('full declared variant/parameter family',SPEC['validation_contract']['selection_adjustment'])
        self.assertIn('independent people',SPEC['validation_contract']['independent_validation'])

    def test_private_boundary_and_no_scoring_gate_are_explicit(self):
        self.assertFalse(SPEC['personal_scoring_authorized'])
        self.assertIn('authorized private evidence store',SPEC['public_private_boundary'])
        self.assertTrue(SPEC['external_parameter_freeze_required_before_scoring'])

if __name__=='__main__':
    unittest.main()
