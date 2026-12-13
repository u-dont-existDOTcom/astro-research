from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))
from ziwei_jielan_timing import annual_jielan_auxiliary_positions


class ZiWeiJielanTimingTests(unittest.TestCase):
    def test_four_year_groups_map_qi_sha_and_three_killers(self):
        expected = {
            '寅': (('亥','子','丑'), ('亥','卯','未')),
            '亥': (('申','酉','戌'), ('申','子','辰')),
            '申': (('巳','午','未'), ('巳','酉','丑')),
            '巳': (('寅','卯','辰'), ('寅','午','戌')),
        }
        for year, (qi_sha, killers) in expected.items():
            result = annual_jielan_auxiliary_positions(year)
            self.assertEqual(result['flow_qi_sha_branches'], qi_sha)
            self.assertEqual(result['three_killer_branch_group'], killers)
            self.assertIsNone(result['event_outcome'])
            self.assertIsNone(result['score'])

    def test_all_twelve_year_branches_are_covered(self):
        results = [annual_jielan_auxiliary_positions(i) for i in range(12)]
        self.assertEqual(len({row['year_branch'] for row in results}), 12)
        self.assertTrue(all(len(row['flow_qi_sha_branches']) == 3 for row in results))
        self.assertTrue(all(len(row['three_killer_branch_group']) == 3 for row in results))

    def test_invalid_year_branch_is_rejected(self):
        for value in (-1, 12, '甲', '子午'):
            with self.assertRaises(ValueError):
                annual_jielan_auxiliary_positions(value)


if __name__ == '__main__':
    unittest.main()
