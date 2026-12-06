"""Synthetic-data tests for interval-aware timing and alert controls."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "timing_tests"))

from intervals import (  # noqa: E402
    alert_episodes,
    circular_shift_window_means,
    compare_decoy_scores,
    event_window_means,
    normalize_windows,
    quiet_alert_metrics,
    score_activation,
    validate_quiet_windows,
)


class IntervalScoringTests(unittest.TestCase):
    def setUp(self):
        self.date_index = {
            f"2021-02-{day:02d}": day - 1
            for day in range(1, 8)
        }

    def test_normalize_exact_day_and_range(self):
        windows = normalize_windows([
            {"start": "2021-02-02", "end": "2021-02-02"},
            {"start": "2021-02-05", "end": "2021-02-07"},
        ], self.date_index, 7)
        self.assertEqual(windows, [(1, 1), (4, 3)])

    def test_normalize_rejects_reversed_or_out_of_table_window(self):
        with self.assertRaises(ValueError):
            normalize_windows(
                [{"start": "2021-02-05", "end": "2021-02-03"}],
                self.date_index, 7,
            )
        with self.assertRaises(ValueError):
            normalize_windows(
                [{"start": "2019-12-31", "end": "2021-02-02"}],
                self.date_index, 7,
            )

    def test_each_event_gets_equal_weight_not_each_day(self):
        activation = np.asarray([10, 0, 0, 0, 0], dtype=float)
        windows = [(0, 1), (1, 4)]
        means = event_window_means(activation, windows)
        self.assertEqual(means.tolist(), [10.0, 0.0])
        self.assertEqual(float(means.mean()), 5.0)

    def test_common_circular_shift_preserves_each_window_width(self):
        activation = np.asarray([0, 1, 2, 3, 4, 5, 6], dtype=float)
        windows = [(1, 1), (4, 2)]
        shifted = circular_shift_window_means(activation, windows, [0, 1])
        self.assertEqual(shifted.shape, (2, 2))
        self.assertTrue(np.allclose(shifted[0], [1.0, 4.5]))
        self.assertTrue(np.allclose(shifted[1], [2.0, 5.5]))

    def test_interval_score_reports_shared_shift_null(self):
        activation = np.asarray([0, 1, 2, 3, 4, 5, 6], dtype=float)
        result = score_activation(activation, [(1, 1), (4, 2)], [0, 1, 2])
        self.assertEqual(result["observed_mean"], 2.75)
        self.assertEqual(len(result["null_scores"]), 3)
        self.assertEqual(len(result["null_z"]), 3)


class AlertAndQuietIntervalTests(unittest.TestCase):
    def setUp(self):
        self.date_index = {
            f"2021-02-{day:02d}": day - 1
            for day in range(1, 8)
        }

    def test_quantile_alerts_form_contiguous_episodes(self):
        result = alert_episodes([0, 0, 5, 5, 0, 7, 0, 0], 0.75)
        self.assertEqual(result["threshold"], 5.0)
        self.assertEqual(result["episodes"], [(2, 3), (5, 5)])
        self.assertEqual(result["episode_count"], 2)
        self.assertEqual(result["alert_days"], 3)

    def test_constant_activation_curve_does_not_flag_every_day(self):
        result = alert_episodes([1, 1, 1, 1], 0.99)
        self.assertEqual(result["episodes"], [])
        self.assertEqual(result["alert_day_fraction"], 0.0)

    def test_discrete_ties_report_realized_alert_fraction_over_nominal(self):
        result = alert_episodes([0, 0, 1, 0, 1, 0, 1, 0], 0.99)
        self.assertAlmostEqual(result["nominal_alert_day_fraction"], 0.01)
        self.assertEqual(result["alert_day_fraction"], 3 / 8)
        self.assertGreater(result["alert_fraction_over_nominal"], 1.0)

    def test_quiet_windows_require_explicit_owner_confirmation(self):
        event_windows = [(5, 1)]
        with self.assertRaises(ValueError):
            validate_quiet_windows([{
                "start": "2021-02-01", "end": "2021-02-02",
                "source": "memory",
            }], self.date_index, 7, event_windows)

    def test_quiet_windows_must_not_overlap_scored_events(self):
        with self.assertRaises(ValueError):
            validate_quiet_windows([{
                "start": "2021-02-05", "end": "2021-02-06",
                "status": "owner_confirmed_quiet",
                "confirmed_by": "owner",
                "source": "owner recall",
            }], self.date_index, 7, [(4, 2)])

    def test_quiet_windows_must_not_overlap_each_other(self):
        with self.assertRaises(ValueError):
            validate_quiet_windows([
                {
                    "start": "2021-02-01", "end": "2021-02-03",
                    "status": "owner_confirmed_quiet",
                    "confirmed_by": "owner", "source": "recall A",
                },
                {
                    "start": "2021-02-03", "end": "2021-02-04",
                    "status": "owner_confirmed_quiet",
                    "confirmed_by": "owner", "source": "recall B",
                },
            ], self.date_index, 7, [])

    def test_valid_quiet_windows_and_metrics(self):
        quiet = validate_quiet_windows([{
            "start": "2021-02-01", "end": "2021-02-02",
            "status": "owner_confirmed_quiet",
            "confirmed_by": "owner",
            "source": "owner's explicit recollection",
        }], self.date_index, 7, [(4, 1)])
        self.assertEqual(quiet, [(0, 1)])
        metrics = quiet_alert_metrics(
            [False, True, False, False, False, False, False],
            [(1, 1)], quiet,
        )
        self.assertEqual(metrics["quiet_days"], 2)
        self.assertEqual(metrics["quiet_days_with_alert"], 1)
        self.assertEqual(metrics["quiet_alert_episodes"], 1)

    def test_one_global_episode_spanning_two_quiet_intervals_counts_per_interval(self):
        metrics = quiet_alert_metrics(
            [False, True, True, True, True, False],
            [(1, 4)], [(0, 2), (3, 5)],
        )
        self.assertEqual(metrics["quiet_alert_episodes"], 2)

    def test_episode_spanning_quiet_and_scored_event_still_counts_quiet_run(self):
        metrics = quiet_alert_metrics(
            [False, True, True, True, False],
            [(1, 3)], [(0, 2)], [(2, 1)],
        )
        self.assertEqual(metrics["quiet_days_with_alert"], 2)
        self.assertEqual(metrics["quiet_alert_episodes"], 1)
        self.assertEqual(
            metrics["quiet_global_episodes_also_overlapping_scored_events"], 1
        )

    def test_all_days_flagged_produces_quiet_run_in_every_quiet_interval(self):
        metrics = quiet_alert_metrics(
            [True] * 8, [(0, 7)], [(0, 2), (5, 7)],
        )
        self.assertEqual(metrics["quiet_alert_episodes"], 2)
        self.assertEqual(metrics["quiet_day_alert_fraction"], 1.0)

    def test_no_quiet_intervals_means_false_alarm_metrics_not_tested(self):
        self.assertIsNone(quiet_alert_metrics([False, True], [(1, 1)], []))


class DecoyChartStatisticsTests(unittest.TestCase):
    def test_best_of_all_methods_compares_against_each_decoys_best(self):
        person = [2.0, 1.0]
        decoys = [
            [1.0, 0.0],
            [2.0, 0.0],
            [0.0, 3.0],
        ]
        result = compare_decoy_scores(
            person, decoys, ["method A", "method B"], ["family X", "family X"]
        )
        best = result["best_single_technique"]
        self.assertEqual(best["person"], 2.0)
        self.assertEqual(best["share_of_decoys_at_or_above"], 2 / 3)
        self.assertEqual(best["rank_among_person_and_decoys"], 2)
        self.assertEqual(result["best_single_technique_name"], "method A")
        self.assertEqual(len(result["per_technique"]), 2)

    def test_decoy_comparison_rejects_shape_mismatch(self):
        with self.assertRaises(ValueError):
            compare_decoy_scores([1.0], [[1.0, 2.0]], ["method"], ["family"])


if __name__ == "__main__":
    unittest.main()
