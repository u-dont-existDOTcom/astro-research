"""Source-local 1607 Xudaozang hour-list diagram diagnostics.

Actor labels are normalized editorial shorthands; '?' denotes a scan cell
whose glyph was not securely identified. The physical column breaks and
flattened transcription are separate witnesses. No clock, placement, strength
or event rule follows from these conjectural rotations.
"""
from dataclasses import dataclass

BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
# Direct Vol I p37 groups. No relation to the modern star engine is inferred.
NINE_YANG = "紫文福祿印壽杖庫姚"
NINE_YIN = "貴紅異毛虛貫刑刃哭"
YANG_ELEMENTS = tuple("木木土木土土木土木")
YIN_ELEMENTS = tuple("土金土水水土火金金")
# Vol II p7 directly gives 姚水, unlike Vol I p37 姚木.
DIAGRAM_A_MAO_YAO_ELEMENT = "水"


@dataclass(frozen=True)
class HourRow:
    hour: str
    pdf_pages: tuple[int, ...]
    raw_line: int
    printed_polarity: str
    scan_columns: tuple[str, ...]
    transcription_flat: str

    @property
    def scan_flat(self) -> str:
        return "".join(self.scan_columns)


# PDF 168, pp7–11: column reading is right to left, each top to bottom.
# The branch header can precede the first column on the previous PDF page.
A_ROWS = (
    HourRow("卯", (7,), 1501, "陽", ("紫文福祿印壽杖", "庫姚貴紅異毛虛", "?刑刃哭"), "紫文福祿印壽杖庫姚貴紅異毛虛貴刑刃哭"),
    HourRow("辰", (7,), 1507, "陽", ("文福祥印壽杖庫", "姚紫紅異毛虛貫", "刑刃哭貴"), "文福祥印壽杖庫姚紫紅異毛虛貫刑刃哭貴"),
    HourRow("巳", (7, 8), 1517, "陽", ("文福祿印壽杖庫", "姚紫異毛虛貫刑", "刃哭貴紅"), "文福祿印壽杖庫姚紫異毛虛貫刑刃哭貴紅"),
    HourRow("午", (8,), 1527, "陽", ("祿印壽杖庫姚紫", "文福毛虛貫刑刃", "哭貴紅異"), "祿印壽杖庫姚紫文福毛虛貫刑刃哭貴紅異"),
    HourRow("未", (8, 9), 1537, "陽", ("印壽杖庫紅紫文", "福祿虛貫刑刃哭", "貴紅異毛"), "印壽杖庫紅紫文福綠虛貫刑刃哭貴紅異毛"),
    HourRow("申", (9,), 1547, "陽", ("壽杖庫姚紫文福", "祿印貫刑刃哭貴", "紅異毛虛"), "壽杖庫姚紫文福祿印貫刑刃哭貴紅異毛虛"),
    HourRow("酉", (9,), 1557, "陰", ("杖庫姚紫文?祿", "印壽刑刃哭貴紅", "異毛虛貫"), "杖庫姚紫文得祿印壽刑刃哭貴紅異毛虛貫"),
    HourRow("戌", (9, 10), 1567, "陰", ("庫姚紫文福祿印", "壽杖刃哭貴紅異", "毛虛貫刑"), "庫姚紫文福祿印壽杖刃哭貴紅異毛虛貫刑"),
    HourRow("亥", (10,), 1577, "陰", ("姚紫文福祿印壽", "杖庫哭貴紅異毛", "虛貫刑刃"), "姚紫文福祿印壽杖庫哭貴紅異毛虛貫刑刃"),
    HourRow("子", (10, 11), 1587, "陰", ("紫又?祿印壽杖", "庫姚貴?異毛虛", "貫刑刃哭"), "紫文猩祿印壽杖庫姚貴纖異毛虛貫刑刃哭"),
    HourRow("丑", (11,), 1597, "陰", ("文福祿印壽杖庫", "姚紫紅異毛虛貫", "刑刃哭貴"), "文福祿印壽杖庫姚紫紅異毛虛貫刑刃哭貴"),
    HourRow("寅", (11,), 1607, "陰", ("福祿印壽杖庫姚", "紫文異毛虛貫刑", "刃哭貴紅"), "福祿印壽杖庫姚紫文異毛虛貫刑刃刑貴紅"),
)


# PDF 168 pp13–17: physical columns of 8, 8, 2 rather than the raw
# transcription's repeated 7, 7, 4 split. 丑 is a literal short row.
B_ROWS = (
    HourRow("酉", (13,), 1627, "陰", ("紫文福祿印壽杖庫", "姚貴紅異毛虛貫刑", "刃哭"), "紫文福祿印壽杖庫姚貴紅異毛虛貫刑刃哭"),
    HourRow("戌", (13, 14), 1637, "陰", ("文福祿印壽杖庫姚", "紫紅異毛虛貫刑刃", "哭貴"), "文福祿印壽杖庫姚紫紅異毛虛貫刑刃哭貴"),
    HourRow("亥", (14,), 1647, "陰", ("福祿印壽杖庫紅紫", "文異毛虛貫刑刃哭", "貴紅"), "福祿印壽杖庫紅紫文異毛虛貫刑刃哭貴紅"),
    HourRow("子", (14,), 1657, "陰", ("祿印壽杖庫姚紫文", "福毛虛貫刑刃哭貴", "紅異"), "祿印壽杖庫姚紫文福毛虛貫刑刃哭貴紅異"),
    HourRow("丑", (14, 15), 1667, "陰", ("印壽杖庫姚紫文福", "祿虛貫刑刃哭貴"), "印壽杖庫姚紫文福祿虛貫刑刃哭貴"),
    HourRow("寅", (15,), 1677, "陰", ("壽杖庫姚紫文福祿", "印貫刑刃哭貴紅異", "毛虛"), "壽杖庫姚紫文福祿印貫刑刃哭貴紅異毛虛"),
    HourRow("卯", (15,), 1687, "陽", ("杖庫姚紫文福祿印", "壽刑刃哭貴紅異毛", "虛貫"), "杖庫姚紫文福祿印壽刑刃哭貴紅毛虛貫刑"),
    HourRow("辰", (16,), 1697, "陽", ("庫姚紫文福祿印壽", "杖刃哭貴紅異毛虛", "貫刑"), "庫姚紫文福祿印壽杖刃哭貴紅異毛虛貫刑"),
    HourRow("巳", (16,), 1707, "陰", ("姚紫文福祿印壽杖", "庫哭貴紅異毛虛貫", "刑刃"), "姚紫文福祿印壽杖庫哭貴紅異毛虛貫刑刃"),
    HourRow("午", (16, 17), 1717, "陽", ("紫文福祿印壽杖庫", "姚貴紅異毛虛貫刑", "刃哭"), "紫文福祿印壽杖庫姚貴紅異毛虛貫刑刃哭"),
    HourRow("未", (17,), 1727, "陽", ("文福祿印壽杖庫姚", "紫紅異毛虛貫刑刃", "哭貴"), "文福祿印壽杖庫姚紫紅異毛虛貫刑刃哭貴"),
    HourRow("申", (17,), 1737, "陽", ("福祿印壽杖庫姚紫", "文異毛虛貫刑刃刑", "貴紅"), "福祿印壽杖庫姚紫文異毛虛貫刑刃刑貴紅"),
)


def _rows(diagram: str) -> tuple[HourRow, ...]:
    if diagram == "A":
        return A_ROWS
    if diagram == "B":
        return B_ROWS
    raise ValueError("diagram must be 'A' (pp7–11) or 'B' (pp13–17)")


def _index(hour: int, diagram: str) -> int:
    if type(hour) is not int or not 0 <= hour < 12:
        raise ValueError("hour must be an explicit ordinal branch index 0..11")
    rows = _rows(diagram)
    return next(i for i, row in enumerate(rows) if row.hour == BRANCHES[hour])


def hour_rotation_candidate(hour: int, *, diagram: str) -> str:
    """Conjectural separate left rotations, phased to each printed diagram."""
    step = _index(hour, diagram) % 9
    return (NINE_YANG[step:] + NINE_YANG[:step]
            + NINE_YIN[step:] + NINE_YIN[:step])


def hour_row_diagnostic(hour: int, *, diagram: str) -> dict[str, object]:
    """Compare observed ordinal cells to candidate; never fill absent cells."""
    ordinal = _index(hour, diagram)
    row = _rows(diagram)[ordinal]
    candidate = hour_rotation_candidate(hour, diagram=diagram)
    observed = row.scan_flat
    equal_length = len(observed) == len(candidate)
    # Short rows cannot locate omissions with positional comparison alone.
    mismatches = tuple(
        (i + 1, actual, expected)
        for i, (actual, expected) in enumerate(zip(observed, candidate))
        if equal_length and actual != "?" and actual != expected
    ) if equal_length else None
    unresolved = tuple(i + 1 for i, tok in enumerate(observed) if tok == "?")
    return {
        "source": "1607 NLC shelf vol.168",
        "row": row,
        "rotation_phase": ordinal % 9,
        "rotation_candidate": candidate,
        "equal_length": equal_length,
        "verified_position_mismatches": mismatches,
        "unresolved_scan_positions": unresolved,
        "full_candidate_match": equal_length and not mismatches and not unresolved,
        "scan_and_transcription_equal": observed == row.transcription_flat,
        "prose_day_night_polarity": "陽" if 3 <= hour <= 8 else "陰",
        "printed_vs_prose_polarity_conflict": (
            row.printed_polarity != ("陽" if 3 <= hour <= 8 else "陰")
        ),
        "selected_rule": None,
    }
