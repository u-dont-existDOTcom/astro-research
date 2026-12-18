# Quanshu individual limit and Dou Jun palace outcomes

**Status:** historical source claims, partial condition diagnostics; no empirical validation or personal scores.

## Witnesses and outcome scope

Two directly read digital witnesses: [Wikisource Vol II](https://zh.wikisource.org/wiki/紫微斗數全書/卷二) (W) and [Shidian Vol III](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzooy7dkbhh) (S). These differing volume numbers are witness-specific, not contradictory source claims. No physical-edition collation or witness independence established. All interpretations below are authored English paraphrases.

| Passage | W line | S line | Source claim and boundary |
|---|---:|---:|---|
| Hua Lu minor limit | 1222 | 877 | Entry to office/advancement; S explicitly adds financial gain. |
| Hua Lu major limit | 1222 | 877 | Broad favorable ten-year period, not a dated event; surrounding prose addresses adverse contacts. |
| Hua Ji minor and major | 1263 | 919 | Insufficiency in the minor year, setbacks over the major decade; both limits with Tai Sui compound the setback. |
| Hua Ji in the two limit palaces | 1276 | 930 | Household disruption, loss of office when an official. The narrower in-palace wording is retained separately. |
| Wu Qu enters limits | 772–774 | 418 | Temple dignity required for financial-gain arm; Wen Chang flank enhancement. Other clauses not assimilated; role, geometry and compound conditions unresolved. |
| Wen Chang enters limits | 1036–1037 | 694 | Tai Sui and both limits encounter Wen Chang; scholar/examination success. Separate adverse dignity/affliction clause. |
| Hua Ke enters limits | 1262 | 917 | Encounter with Wen Chang in the two-limit context; scholar acclaim or non-scholar wealth. Role, geometry and all-versus-each limit referent unresolved. |

Both Hua Ji prose witnesses list named counterconditions: Tian Tong at Dog for Ding births; Ju Men at Dragon for Xin births; Sun at Tiger through Horse; Moon at Rooster through Rat; Lian Zhen at Pig with a water-person qualification. The temple-dignity verse and favorable rescue contacts also qualify adversity. Do not cancel or weight all adverse claims automatically. The transformed star, branch, stem, supplied water-person atom and unknown values remain separate. The source does not define the water-person basis in that passage. A distinct W Vol I Hua Lu passage (line 581) also includes financial gain and official entry, so the W Vol II omission is passage-local rather than a claim about the whole text.

## Eleven palace-specific Dou Jun clauses

The first-month opening passage (W 1284, S 940) allows adverse Dou Jun to qualify otherwise favorable annual and major/minor limits and instructs readers to judge by month limits. It does not establish a unique coordinate-to-outcome binding for every palace section. Preserve the actual duration language.

| Palace section | W line | S section / line | Source outcome scope |
|---|---:|---|---|
| Siblings | 1309 | [siblings](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzop13hwetl) 46 | Year: harmony versus conflict; adverse punishment qualifier needs parsing. |
| Spouse | 1335 | [spouse](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzop13hwrgp) 58 | Favorable term differs/garbled in S; adverse arm has natal spouse-palace qualifier. |
| Children | 1370 | [children](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzop13hx43t) 47 | Flourishing versus hardship/household loss; duration not explicit. |
| Wealth | 1402 | [wealth](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzop13hxgqx) 47 | Explicit month: gain versus loss/financial dispute; final phrase differs, financial flight vs dispute arising from money. |
| Health | 1428 | [health](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzop13hxte1) 48 | Year: wellbeing versus difficulty, birth-taboo qualification; textual claim only, never a clinical prediction. |
| Movement | 1455 | [movement](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzop13hy615) 50 | Favorable movement/transfer versus disputes; no explicit duration. |
| Servants | 1482 | [servants](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzop13hyio9) 52 | Cooperation versus departure/dispute; uncertain W/S employer-related wording, no explicit duration. |
| Career | 1512 | [career](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzop13hyvbd) 47 | Year/month ambiguous; wealth/office versus struggle. Do not merge next heading into claim. |
| Property | 1557 | [property](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzop13hz7yh) 46 | Explicit year: property gain versus loss. |
| Fortune | 1586 | [fortune](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzop13hzkll) 47 | Explicit year: tranquility versus unrest. Following Tai Sui/limits clause is a separate rule. |
| Parents | 1622 | [parents](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzop13hzx8p) 51 | Favorable versus hardship, no explicit duration. |

The strongest bounded diagnostic implements wealth (month), property and fortune (year), using separate candidate bindings to the monthly cursor and first-month seed. The latter allocation is a hypothesis, not established by outcome duration. Other rows remain documented, not executable.

## Computation and guardrails

[Diagnostic module](../../tools/timing_tests/ziwei_quanshu_limit_outcomes.py) operates on supplied 0–11 branches, explicit source, transformation layer and alternative geometry. It preserves six transformation condition rows (minor/major individually, combined three-axis arm, and explicit in-palace verse). It reports five exception atoms with no override. For Dou Jun, named layer/classification and independently supplied favorable/adverse contact atoms are mandatory; a contradictory pair stays contradictory. The monthly or first-month coordinate candidate must be declared; mismatched scope returns unknown, not a failed prediction. The heading-to-palace and contact group classification remain hypotheses. No numerical weights, event assertions, frozen model, individual data, or claim of predictive validity.

## Further source lead

[W Vol I](https://zh.wikisource.org/wiki/紫微斗數全書/卷一), lines 517–521, and [S Vol I](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzoopnqo0t6) explicitly mention annual moving Wen Chang and Wen Qu and 2–3 other favorable stars in examination-related passages. This attests the annual moving Wen Qu concept, not a modern ten-stem placement rule; a negative/positive full-group wording difference remains unresolved. Follow up by recovering an explicit placement rule and separately testing the conjunction.

**Next:** bind period coordinates from existing source-declared engines only after choosing explicit layer, contact and scope alternatives; resolve dignity/benefic classifications and exception precedence; perform independent validation using authorized private data and frozen alternatives, not retrospective source discovery.
