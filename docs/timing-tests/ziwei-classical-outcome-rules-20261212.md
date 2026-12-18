# Zi Wei: classical event-outcome rules and competing timing systems

**Status:** source-backed method discovery; not empirically validated or scored

**Primary text witnesses:** 紫微斗數全書, Volumes II and III, Wikisource transcriptions.

## Purpose

This pass expands the Zi Wei library from star-placement and calendar rules into a source-indexed inventory of event-outcome clauses and their timing conditions. It preserves competing constructions rather than combining them into a single preferred method.

The machine-readable registry is:

- tools/timing_tests/ziwei_classical_outcome_rules.json

The registry separates:
- event-outcome claims;
- timing-coordinate rules;
- annual star-placement rules;
- school/software variants;
- clauses not yet normalized enough to score.

The Wikisource pages are transcription witnesses, not critically established editions. A second-edition collation is still needed before these clauses become frozen predictive candidates.

## Classical outcome rules recovered

### 1. Major limit: decade-level outcome claims

Vol. III, “論大限十年禍福何如” (lines 259–262), treats the major limit as a ten-year period and associates configurations of auspicious/adverse stars with broad domains including wealth, office/career, household increase, children, family celebrations, losses, official trouble, illness and death-related outcomes.

This is a conditional star-combination rule, not a single-star trigger. The same section directs the reader to consider major limit, minor limit, annual Tai Sui, month, day and hour conditions together. The source calls these “five” while the phrase lists six apparent elements when 大限 and 小限 are counted separately; the registry preserves that wording/count discrepancy.

### 2. North/South Dipper five-year and six-month subdivision

Vol. III, 論行限分南北斗 (lines 269–273), assigns the North/South Dipper according to sex and year polarity:
- Yang male and Yin female: South Dipper;
- Yin male and Yang female: North Dipper.

The text assigns the North-Dipper star effects to the upper five years of the major limit and the first half-year of the minor limit. South-Dipper effects belong to the lower five years and second half-year of the minor limit.

The major-limit five-year split and minor-limit six-month split are represented as separate timing coordinates. The [source-local star classification and period diagnostic](ziwei-quanshu-dipper-periods-20261217.md) recovers the numbered Dipper families and six source-passage classifications, with conflicting assistant-star labels and no assumed minor half-year cutoff.

### 3. Major limit, minor limit and annual Tai Sui are distinct layers

“論二限太歲吉凶” (lines 263–268) treats the major limit, minor limit and annual Tai Sui as separate coordinates. Coincidence or reinforcement among them changes the strength of a configuration.

A decade-level major limit, age-based minor limit and year-branch Tai Sui must not be collapsed into one generic “year lord.”

### 4. Annual Tai Sui: three directions and opposition

“論流年太歲吉凶星殺” (lines 275–280) asks the reader to inspect the annual Tai Sui together with its three directional palaces and its opposition (三方對照). It describes a stronger effect when the annual Tai Sui enters the natal Life palace.

This is a year-level conditional rule. It is not an independent annual-branch prediction: natal palaces and star configurations remain necessary.

### 5. Repeated Yang/Tuo and Qi Sha conditions

Two short sections specify conjunctive recurrence conditions:

- “羊陀迭并” (lines 286–291): the worked example combines a natal Yang placement opposite the Life palace with annual Flow Yang/Flow Tuo positions; Flow Lu is also specified.
- “七殺重逢” (lines 292–296): despite the heading, the worked example is not simply a repeated Qi Sha transit. It combines natal Qi Sha in the three-harmony configuration with annual Flow Yang/Flow Tuo affliction. The source qualifies the severe result by dignity and rescue-star conditions.

Neither clause should be flattened into “annual Yang or Tuo means injury” or “Qi Sha means death.” The natal placement, annual conjunction and other star conditions are part of the source rule.

### 6. Birth-branch and moving-branch taboos

Three digital transcriptions—Wikisource Vol. III lines 297–310, Shidian Vol. V lines 82–102, and [Nanyang Hall-labelled Vol. V section 52](https://www.chenshupaipan.com/books/1/3287.html), original line 6—give birth-year-branch-conditioned clauses. The latter two are closely aligned, not established independent witnesses. Their independence and facsimile agreement are unknown. The new [coordinate diagnostic](../../tools/timing_tests/ziwei_quanshu_birth_branch_taboos.py) requires an explicit witness and a supplied birth-year branch. Its separate optional axes are literal 歲限, generic 限, and annual 年; none substitutes for another.

| Birth-year branch | 歲限 branch | Generic 限 branch | Annual 年 branch | Remaining textual conditions |
|---|---|---|---|---|
| 子 | 寅 / 申 | — | — | 子午 opposition |
| 丑, 午 | 丑 / 午 | — | — | Qi Sha encounter |
| 寅, 卯 | 巳 / 亥 | — | — | opposition; Shidian displays 己 in prose and 已 in verse |
| 辰 | — | 辰 (Heavenly Net); 戌 (Earthly Net) | 辰 | contextual limit referent |
| 巳 | — | 巳 | 巳 | Shidian displays 已 for annual branch |
| 未 | 酉 / 戌 (Wikisource); 酉 / 亥 (Shidian, Nanyang) | — | — | Yang in four tomb palaces |
| 申 | — | — | 寅 | Fire/Bell encounter |
| 酉 | — | 卯 | 卯 | Yang/Tuo encounter |
| 戌 | 戌 (Earthly Net); 辰 (Heavenly Net) | — | — | Yang/Tuo and closing verse |
| 亥 | — | — | — | Yang/Tuo and closing verse; no admitted coordinate atom |

The Goat-row mnemonic refers to pig/chicken, agreeing with Shidian and Nanyang's displayed prose rather than Wikisource's dog/chicken prose. The closing dog/pig verse differs between the snake token (Wikisource) and Tuo-star token (Shidian, Nanyang); neither is promoted to a timed predicate. Each atom returns an individual true/false/unknown comparison, not a compound trigger or forecast. The empty 亥 coordinate row is explicitly incomplete, not a negative prediction. The birth-year calendar, 歲限 referent, generic limit role, star layer and cross-clause conjunctions remain unfrozen.

The same three digital witnesses (Vol. III 259–262, Shidian Vol. V 52–54 and [Nanyang section 50](https://www.chenshupaipan.com/books/1/3281.html), line 6) also explicitly place Tian Shang at 子, Tian Shi at 寅, and the 歲限 coordinate at 丑 as a clamp example. [A separate diagnostic](../../tools/timing_tests/ziwei_quanshu_source_diagnostics.py) compares the exact named example, a circular ordered-neighbor hypothesis, and a circular unordered-neighbor hypothesis. The exact example is directly attested; a [separate multiple-example audit](ziwei-quanshu-clamp-childhood-geometry-20261217.md) finds seven examples consistent with bilateral adjacency and one conflicting example. The generalized hypotheses are intentionally not universal source-established rules. Star layer and period role remain unspecified.

### 7. Twelve-branch annual outcome table: 36 source clauses

The annual Tai Sui section is followed by twelve branch rows, 子 through 亥 (lines 318–458). Each row has three separate source headings:

1. Tai Sui and small limit both occupy the named branch palace, with an “enters temple / auspicious” heading;
2. the same coincidence, with a “does not enter temple / adverse” heading;
3. the annual Tai Sui's separate favorable and adverse star groups.

The registry records **36 clause records**: twelve branches multiplied by these three source groups. Each record contains a source line locator, an authored paraphrase, structured star-name tokens, literal birth-year stem/branch/Ganzhi tokens, and a chart-variable binding contract. Long source transcripts are not copied into the public registry. The 24 favorable/adverse clauses now bind individual star groups to their adjacent birth-year stem filters; repeated groups and uncertain continuations remain explicit.

All 36 clauses were compared across the Wikisource Vol. III transcription and the Nanyang Hall seven-volume Vol. V transcription. A third digital transcription on Shidian Guji was inspected at lines 113–174. Its annual-table readings align with Nanyang at the clause level, but the edition lineage and independence of these two web transcriptions are unknown; they are not counted as two independent historical recensions.

The registry now records **18 material, moderate or low-confidence witness differences**, plus six transcription/OCR anomalies. Particularly consequential differences include the 巳 favorable clause's 破財/發財 polarity reversal; the 丑 adverse clause's different star/stem assignments; 太陰 versus 太陽 in the 卯 annual favorable list; and the addition of 貪狼 to the 亥 annual adverse list in Nanyang. Stem-versus-branch differences also occur in the 寅, 戌 and 亥 rows. None is silently harmonized.

### Chart-variable binding: coordinates only, not prediction

The 36 clauses now bind to the existing generic chart/cycle inputs:

- `ZiWeiCycleOutput.tai_sui_branch` — current annual Tai Sui branch;
- `ZiWeiCycleOutput.minor_branch` — current minor-limit branch, required only for the first two clause groups;
- `NatalCore.year_stem` and `.year_branch` — natal birth-year inputs;
- `NatalCore.life_branch` and `.palace_branches` — natal Life and palace-to-branch coordinates;
- `NatalCore.star_branches` — natal star placements at the target natal palace;
- `AnnualStarBranches` — annual moving-star placements, retained separately and not substituted for the source's natal-star layer.

The star layer is now source-resolved: the named stars are natal occupants of the target natal palace; Tai Sui and minor limit are separate moving time coordinates. The palace relation remains clause-specific: 守命/在命, 守岁限, combined Life/limit wording, explicit branch-palace wording, or branch context inherited from the heading. A natal-Life coordinate is required only where the source actually says 守命.

The 24 favorable/adverse clauses now have individual star-group bindings and birth-year stem subgroups. The twelve annual Tai Sui star lists have no birth-year filter in the source. Repeated 甲庚癸 groups, the separate 甲子 branch-level taboo, the trailing 庚 continuations and the Wikisource 丙午 / Nanyang 丙-stem variant are preserved without forced association.

A separate per-star dignity table is now recovered from the same Vol. III text (lines 463–742), covering 21 stars and the literal 庙、旺、地、利、平、陷 categories. However, same-volume examples contradict a simple binary join to the annual 入庙/不入庙 headings: for example, 太阴 at 丑 and 廉贞 at 寅 are listed 庙 but occur in adverse-heading groups, while 天同 at 子 is 旺 in a favorable-heading group. The adapter therefore returns exact dignity categories and a diagnostic comparison only. It does not decide whether 庙旺 is intended, whether a group-level threshold applies, or how to aggregate multiple stars.

The binding adapter reports coordinate matches, natal-star occupancy, source-group filters and dignity diagnostics. It does not emit a complete rule match, outcome or score. See [Quanshu natal-star and Miao-status binding](ziwei-quanshu-miao-and-group-binding-20261212.md).

### 8. Age-conditional Red Luan/Tian Xi clause

Vol. II, “紅鸞天喜” (lines 258–260), associates the natal star configuration with relationship/family events and distinguishes younger and older age bands. It is not a generic annual transit rule; the natal placement and age condition must remain explicit.

### 9. Annual year-front event stars

Vol. II (lines 261–266) places annual stars including Sang Men, Diao Ke, Bai Hu and Guan Fu from the year branch. Their traditional outcome associations include mourning/family loss, illness and official/legal trouble, conditioned on palace placement and natal context.

Keep this star family separate from the Tai Sui triad rule and from Four Transformations.

### 10. Dou Jun monthly palace

Vol. II, “安流年斗君訣” (lines 267–272), derives the annual Dou Jun starting point from the annual Tai Sui, natal lunar month and birth hour. This is the classical monthly-palace construction in the cited passage.

Do not substitute a solar-term month or another monthly-palace algorithm without a separate source and formula.

### 11. Annual Flow Lu/Yang/Tuo example

Vol. II, “安流禄流羊流陀訣” (lines 335–342), gives a worked Ji-Chou current-year example: Flow Lu at Horse, Flow Yang at Goat, and Flow Tuo at Snake. It then combines those moving placements with a Jia-Zi natal chart and a separately located minor limit.

This source passage is a worked example, not by itself a fully verified ten-stem lookup table. The current-year stem remains an explicit input; any generalized ten-stem table must be admitted as a separate witness.

### 12. Zi-hour ten-ke split

Vol. III, “論人生時要審的確” (lines 241–245), states: “如子時有十刻，上午刻屬昨夜亥時，下午刻屬今日子時.”

The passage divides the Zi hour into ten ke, assigning the first/upper five ke to the previous night's Hai side and the latter/lower five ke to the current day's Zi side. A parallel Vol. V witness from the Shidian Guji transcription explicitly reads 上五刻 / 下五刻, while Wikisource Vol. III reads 上午刻 / 下午刻. This is a distinct historical birth-hour classification rule. It has not been converted into modern minutes or equated with the project's same-day/next-day late-Zi options. The [Nanyang Vol. V section 49](https://www.chenshupaipan.com/books/1/3276.html), line 9, displays the same explicit upper/lower five-ke wording as Shidian. The [ordinal-only diagnostic](../../tools/timing_tests/ziwei_quanshu_source_diagnostics.py) follows the Shidian witness explicitly for ordinals 1–5 versus 6–10 and identifies the Wikisource reading as parallel-witness normalization. It returns the textual previous-night/current-day side but never a civil-day offset, modern minute interval or chart date. Clock-unit interpretation and historical time conversion remain unresolved.

### 13. Element/trigram palace verse

The [separate element/trigram source comparison](ziwei-quanshu-element-trigram-20261217.md) preserves five Wikisource element clauses versus the omitted element clauses in the two closely aligned Vol. V digital transcriptions. The explicit five-element basis and trigram-to-branch bridge remain competing interpretations; four counterexamples disprove the modern three-stage explanation as an exact reconstruction of the whole verse under the Vol. II source sequence. No scoring.

### 14. Moral mitigation is preserved but not scored

Vol. III, “論陰騭延壽” (lines 281–285), includes a doctrine that moral conduct/beneficence can mitigate adverse fate indications. This is part of the historical text, but it is not a measurable predictive feature and is excluded from scoring.

## Competing timing systems and implementation variants

| Layer / axis | Source-backed or implemented alternatives | What must remain separate |
|---|---|---|
| Major limit | Ten-year major limit; source-described five-year Dipper subperiods | Long-cycle exposure is not the annual minor limit. |
| Minor limit | Annual/age-based small limit; source-described six-month division | Not the same coordinate as annual Tai Sui. |
| Annual | Tai Sui by annual branch; annual year-front star families; annual stem-based Flow Lu/Yang/Tuo | Branch-derived and stem-derived systems are separate. |
| Monthly palace | Classical annual Dou Jun from annual Tai Sui + natal lunar month + birth hour | Do not substitute another monthly-palace construction without its own source and formula. |
| Daily/hourly palace geometry | Modern iztro flow-day/flow-hour palace progression | This is a modern implementation witness, not a classical Quanshu rule in the cited passages. |
| Moving day/hour stars | Modern moving-star and Four Transformations extensions | Do not treat these as the same algorithm as palace progression. |
| Four Transformations | Natal-year, annual, monthly and modern daily/hourly extensions | Record the stem source for each cycle. |
| Monthly transformation stem | Monthly palace stem directly **versus** Five Tigers month-stem derivation | The two methods can change the transformation assignments. |
| Transit-star family | Zhongzhou-school Flow Qu option **versus** implementations that omit Flow Qu | Do not add Flow Qu to every school by default. |
| Year/month boundary | Lunar New Year **versus** Li Chun/solar-term boundary | Freeze separately for each candidate. |
| Zi-hour boundary | Project same-date **versus** next-date rollover; separate Quanshu ten-ke Hai/Zi split | Do not assume these are equivalent without clock-unit reconstruction. |
| Leap month | Whole leap month **versus** split-month rule | A calendar-construction choice, not an outcome rule. |
| Age | Nominal/virtual age **versus** completed age from birthday | Changes age-limit placement. |
| Birth clock | Historical birthplace civil time **versus** local mean/apparent solar time | Identify the recorded clock first; apply solar correction only afterward. |

### Modern implementation witnesses

The iztro v2.6.5 documentation is useful as a reproducible modern implementation comparison, not as proof that all schools historically used the same method. It documents:

- decade, age, year, month, day and hour cycles;
- monthly, daily and hourly palace progression;
- Four Transformations at moving-cycle levels;
- a monthly-stem choice between the monthly palace stem and the Five Tigers method;
- Flow Qu as a Zhongzhou-school option;
- configurable year/month and nominal-age boundaries.

The cited Quanshu Vol II/III passages do not supply the same day/hour palace placement algorithm. The text's instruction to consider month/day/hour malefics in a judgment is not itself a day/hour placement formula. Modern software capabilities must not be back-projected onto every classical school.

## Pending modern source lead: Zhou Deyuan

A bibliographic lead surfaced for 命理天机——紫微斗数规则的运用与分析 by Zhou Deyuan, attributed to 圆结出版社. The only full-text copy surfaced in this research pass is hosted by a third party; its authorization and edition provenance have not been verified. In accordance with the repository's source-admission rule, **no method details, outcome clauses or parameters from that copy are admitted here**.

The candidate remains pending until an authorized copy or legitimate publisher/library preview is obtained. It must then be reviewed as a distinct modern method, not merged with the classical Quanshu or the iztro software implementation.

## Modern table-generation hypothesis (textual overlap only)

A separate [bounded reconstruction audit](ziwei-quanshu-table-mechanism-20261217.md) compares the listed birth-stem/star groups with natal transformation and Lu Cun/Yang/Tuo contacts under explicit narrow and broad geometries. Direct Vol III line 431 and Shidian line 163 also support restoring Tian Tong to the 酉 adverse first group. The broad Vol II candidate covers 141/164 listed group–stem atoms but generates 264 additional unlisted atoms; no absence-of-outcome inference, historical derivation proof, or empirical prediction is admitted.

## Source-located registry

The JSON registry assigns stable IDs to each rule and each of the 36 annual-branch clauses. It stores:
- source witness and line locator;
- timing scope and required conditions;
- authored clause paraphrases, source line locators, structured star tokens and birth-year tokens;
- outcome domains and polarity;
- temporal resolution;
- empirical status;
- limitations and non-scoring status.

All rules remain **not tested**. The second witness expands the textual-variant inventory; it does not resolve the variants or validate any prediction. No rule has been chosen because it fits a personal event chronology.

## What is not yet admitted

1. The twelve-branch annual table remains unscored. The natal-star layer and individual birth-year groups are source-bound, but the binary annual-heading relationship to the per-star dignity table remains unresolved and witness variants are not frozen into one selected method.
2. The source's month/day/hour cross-check is not a standalone event-prediction algorithm.
3. Modern flow-day/hour palace progression and moving-star/transformations are retained as modern implementation candidates, not treated as universally classical.
4. The ten-ke Zi-hour split is not converted to modern clock minutes.
5. Moral/merit mitigation is preserved as historical doctrine but excluded from predictive scoring.
6. No new Zi Wei candidate is scored until the source clauses and calculation parameters are frozen.

## Sources

- [紫微斗數全書, 卷二](https://zh.wikisource.org/wiki/紫微斗數全書/卷二) — Red Luan/Tian Xi, annual stars, Dou Jun and the worked annual Lu/Yang/Tuo example.
- [紫微斗數全書, 卷三](https://zh.wikisource.org/wiki/紫微斗數全書/卷三) — major/minor limits, annual Tai Sui, five-year/six-month Dipper subdivisions, recurrence rules, twelve-branch annual table, ten-ke Zi-hour statement and moral mitigation.
- [Nanyang Hall seven-volume edition, Vol. V, 論太歲小限庙陷顺逆](https://www.chenshupaipan.com/books/1/3289.html) — parallel witness for all 36 annual-branch clauses; twelve material textual differences are preserved.
- [Shidian Guji, 新锓希夷陈先生紫微斗数全书, Vol. V](https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzop58rvdbm) — third digital annual-table transcription (lines 113–174), birth-branch taboos (82–102), named clamp (52–54) and parallel ten-ke Zi-hour wording (上五刻 / 下五刻); edition independence from Nanyang is unknown.
- [Xingge, 論羊陀迭並](https://xingge.tw/zh-hant/quanshu/yangtuo-diebing) — modern explanatory transcription of the natal-plus-annual worked example; not an independent critical edition.
- [iztro v2.6.5 documentation](https://docs.iztro.com/zh_TW/learn/setup) — modern placement and school-option comparison; not a classical authority.
- [iztro horoscope documentation](https://docs.iztro.com/en_US/posts/horoscope) — modern year/month/day/hour and Four Transformations implementation.
- Zhou Deyuan, 命理天机——紫微斗数规则的运用与分析 — bibliographic lead only; third-party full-text scan authorization is unverified, so no rules are admitted pending an authorized source.
- Existing project comparison: [Zi Wei civil-calendar and interval variants](ziwei-civil-calendar-intervals-20261210.md).
- Existing project comparison: [annual star-family and calendar construction](ziwei-annual-families-calendar-20261210.md).
- Existing project comparison: [Four Transformations and transit variants](ziwei-transformations-transits-20261210.md).

**Privacy:** this registry contains only public classical text and public software-method documentation. No personal birth records, interviews, or private event evidence were used or published.

The same [geometry audit](ziwei-quanshu-clamp-childhood-geometry-20261217.md) shows the childhood verse ages 1–6 and 15 are directly recoverable but either uninterrupted adjacent progression from age 6 fails the age-15 anchor. Ages 7–14 remain unknown.

- [Quanshu individual limit and Dou Jun palace outcomes](ziwei-quanshu-specific-limit-doujun-20261218.md) — two digital witnesses, distinct month/year/decade scope, six transformation condition diagnostics and three bounded palace arms, no default or score.
