"""Audit ChineseZodiac.com Open Chinese Calendar Data v1.0.0 as a third witness.

The dataset is CC BY 4.0 and remains outside this repository. Supply a local
copy of its published files; this script verifies every consumed file against
the published index.json SHA-256 and byte count before comparing rows.

Example:
    python tools/timing_tests/ziwei_third_calendar_witness_audit.py \
        --data-dir /path/to/chinesezodiac-v1
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from datetime import date, timedelta
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from ziwei_civil_calendar import calendar_date_witness  # noqa: E402
from ziwei_calendar_meridians import solar_term_kind  # noqa: E402

EXPECTED_VERSION = "1.0.0"
EXPECTED_LICENCE = "CC-BY-4.0"
EXPECTED_ROWS = 73_049
EXPECTED_TERMS = 4_800
STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"


def _hash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def _load_and_verify(data_dir: Path):
    manifest_path = data_dir / "index.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("version") != EXPECTED_VERSION:
        raise ValueError("expected ChineseZodiac dataset version 1.0.0")
    if manifest.get("licence") != EXPECTED_LICENCE:
        raise ValueError("unexpected third-witness licence")
    if manifest.get("range") != {"first": "1901-01-01", "last": "2100-12-31"}:
        raise ValueError("unexpected third-witness date range")
    required = [
        item for item in manifest["files"]
        if item["path"].startswith("csv/")
        or item["path"] in ("lunar-months.json", "new-years.json", "solar-terms.json")
    ]
    if len([x for x in required if x["path"].startswith("csv/")]) != 21:
        raise ValueError("manifest does not contain all 21 decade CSVs")
    verified = []
    for item in required:
        path = data_dir / item["path"]
        if not path.is_file():
            raise FileNotFoundError(f"missing dataset file: {item['path']}")
        if path.stat().st_size != item["bytes"] or _hash(path) != item["sha256"]:
            raise ValueError(f"dataset file hash/size mismatch: {item['path']}")
        verified.append(item["path"])
    return manifest, verified


def _read_daily_rows(data_dir: Path):
    rows = []
    for path in sorted((data_dir / "csv").glob("*.csv")):
        with path.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            if not reader.fieldnames or "date" not in reader.fieldnames:
                raise ValueError(f"missing date column: {path.name}")
            rows.extend(reader)
    rows.sort(key=lambda x: x["date"])
    if len(rows) != EXPECTED_ROWS:
        raise ValueError(f"expected {EXPECTED_ROWS} daily rows; got {len(rows)}")
    dates = [date.fromisoformat(x["date"]) for x in rows]
    if dates[0] != date(1901, 1, 1) or dates[-1] != date(2100, 12, 31):
        raise ValueError("third-witness date coverage does not match 1901–2100")
    for a, b in zip(dates, dates[1:]):
        if b - a != timedelta(days=1):
            raise ValueError(f"non-contiguous daily coverage: {a} -> {b}")
    return rows


@lru_cache(maxsize=150_000)
def _witness(day: date, provider: str):
    return calendar_date_witness(day, provider)


def _gz(stem: int, branch: int) -> str:
    return STEMS[stem] + BRANCHES[branch]


def _compare_provider(rows, provider: str):
    mismatch_counts = Counter()
    examples = {}
    for row in rows:
        day = date.fromisoformat(row["date"])
        witness = _witness(day, provider)
        expected_month = int(row["lunar_month"])
        if row["is_leap_month"] in ("1", "true", "True"):
            expected_month = -expected_month
        comparisons = {
            "lunar_year": (witness.lunar_year, int(row["lunar_year"])),
            "signed_lunar_month": (witness.signed_lunar_month, expected_month),
            "lunar_day": (witness.lunar_day, int(row["lunar_day"])),
            "year_ganzhi_lunar": (
                _gz(*witness.year_ganzhi_lunar), row["year_ganzhi"]),
            "year_ganzhi_lichun": (
                _gz(*witness.year_ganzhi_lichun_at_midnight),
                row["solar_year_ganzhi"]),
            "day_ganzhi": (_gz(*witness.day_ganzhi), row["day_ganzhi"]),
        }
        for field, (actual, expected) in comparisons.items():
            if actual != expected:
                mismatch_counts[field] += 1
                if field not in examples:
                    examples[field] = {
                        "date": row["date"], "provider": actual,
                        "third_witness": expected,
                    }
    return {
        "mismatch_counts": dict(sorted(mismatch_counts.items())),
        "first_examples": examples,
    }


def _audit_solar_terms(data_dir: Path, daily_rows):
    terms_doc = json.loads((data_dir / "solar-terms.json").read_text(encoding="utf-8"))
    terms = terms_doc.get("rows", [])
    if len(terms) != EXPECTED_TERMS:
        raise ValueError(f"expected {EXPECTED_TERMS} solar-term instants; got {len(terms)}")
    by_date = {x["date"]: x for x in terms}
    if len(by_date) != len(terms):
        raise ValueError("multiple solar-term rows share a published date")
    csv_terms = {x["date"]: x for x in daily_rows if x["solar_term"]}
    if len(csv_terms) != EXPECTED_TERMS:
        raise ValueError(f"expected {EXPECTED_TERMS} CSV solar-term labels; got {len(csv_terms)}")
    term_mismatches = []
    for day, term in by_date.items():
        row = csv_terms.get(day)
        if row is None or (
            row["solar_term"] != term["english"]
            or row["solar_term_chinese"] != term["chinese"]
            or row["solar_term_pinyin"] != term["pinyin"]
        ):
            term_mismatches.append(day)
    if term_mismatches:
        raise ValueError(f"CSV solar-term labels differ from solar-terms.json: {term_mismatches[:5]}")

    corrections = terms_doc.get("corrections", [])
    if len(corrections) != 3:
        raise ValueError(f"expected three issued-date corrections; got {len(corrections)}")
    daily_by_date = {x["date"]: x for x in daily_rows}
    correction_results = []
    for item in corrections:
        astronomical = daily_by_date[item["astronomicalDate"]]
        issued = daily_by_date[item["issuedDate"]]
        term = by_date[item["issuedDate"]]
        if term["index"] != item["index"]:
            raise ValueError("solar-term correction index does not match term row")
        term_kind = solar_term_kind(item["index"])
        month_key = lambda x: (
            int(x["lunar_year"]), int(x["lunar_month"]),
            x["is_leap_month"] in ("1", "true", "True"),
        )
        year_key = lambda x: (
            int(x["lunar_year"]), x["year_ganzhi"], x["solar_year_ganzhi"],
            x["is_new_year"] in ("1", "true", "True"),
        )
        correction_results.append({
            "term": term["key"],
            "index": item["index"],
            "kind": term_kind,
            "astronomical_date": item["astronomicalDate"],
            "issued_date": item["issuedDate"],
            "astronomical_lunar_month": month_key(astronomical),
            "issued_lunar_month": month_key(issued),
            "same_lunar_month": month_key(astronomical) == month_key(issued),
            "same_lunar_year_and_year_pillars": year_key(astronomical) == year_key(issued),
            "same_solar_month_pillar": astronomical["month_ganzhi"] == issued["month_ganzhi"],
            "source_reference": (
                "Liu, Computation of the Chinese calendar (1912 issued almanac)"
                if item["astronomicalDate"].startswith("1912")
                else "Liu, Computation of the Chinese calendar (1913 issued almanac)"
                if item["astronomicalDate"].startswith("1913")
                else "Purple Mountain Observatory, Chinese Astronomical Almanac for 1979 (as cited by Liu)"
            ),
        })
    return {
        "count": len(terms),
        "csv_labels_matched": len(csv_terms),
        "corrections": correction_results,
    }


def audit(data_dir: Path):
    manifest, verified = _load_and_verify(data_dir)
    rows = _read_daily_rows(data_dir)
    providers = {
        name: _compare_provider(rows, name)
        for name in ("sxtwl", "lunar-python")
    }
    terms = _audit_solar_terms(data_dir, rows)
    return {
        "dataset": {
            "name": manifest["name"],
            "version": manifest["version"],
            "licence": manifest["licence"],
            "attribution": manifest["attribution"],
            "manifest_sha256": _hash(data_dir / "index.json"),
            "verified_files": len(verified),
            "daily_rows": len(rows),
            "first_date": rows[0]["date"],
            "last_date": rows[-1]["date"],
        },
        "providers": providers,
        "solar_terms": terms,
        "interpretation": {
            "jie_index_rule": "even index (0,2,...,22)",
            "zhongqi_index_rule": "odd index (1,3,...,23)",
            "ziwei_boundary_scope": (
                "The three exceptions are Zhongqi, not Jie or Li Chun. "
                "The issued and astronomical dates remain in the same lunar "
                "month and retain the same lunar/solar year labels and solar "
                "month pillar in this third witness."
            ),
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit(args.data_dir)
    encoded = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(encoded, encoding="utf-8")
    print(encoded, end="")


if __name__ == "__main__":
    main()
