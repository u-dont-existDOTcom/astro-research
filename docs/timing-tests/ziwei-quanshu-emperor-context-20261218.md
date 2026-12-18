# Emperor cross-reference: Nanyang context, not antecedent recovery (2026-12-18)

Status: **partial source-context evidence only; Emperor two numbers unresolved.**
No empirical validation, prediction, or promotion of Bamboo to a runnable method.

## Witness and direct inspection

Ming Nanyang seven-juan print (National Archives of Japan catalog 1078787), juan 3, scans 80–81. Public mirror: [juan 3](https://changxianyi.com/guji/ziwei/nanyang-ming-seven-volumes-20261112/juan-03/). Individual image witnesses: [080](https://changxianyi.com/wp-content/uploads/cxy-guji-images/ziwei-nanyang-ming-20261112/nanyang-080.jpg), [081](https://changxianyi.com/wp-content/uploads/cxy-guji-images/ziwei-nanyang-ming-20261112/nanyang-081.jpg). SHA-256 of retrieved JPEGs:

| Scan | SHA-256 |
|---|---|
| 80 | 04b311cd63ec196a045366990c81bb30dc519643ff109adabb9705e97a3a6990 |
| 81 | 60d8ec0ebfd8e0064c8d31c13adc97a1d32e92f1bdbd24aac971a0800222597b |

The scans are directly inspected. [Shidian transcription](https://www.shidianguji.com/zh/book/SDZJ0170/chapter/1jvzooy7dkbhh) is a secondary navigation aid. The printed marginal small type beside 安小限訣 confirms all men count forward and all women backward regardless of Yin/Yang, independent of birth-year polarity. The adjacent 大限 rule uses a different polarity-sensitive direction; the main transcription does not expose the minor-direction marginal note. This strengthens the existing distinction, not an Emperor antecedent.

Immediately preceding Bamboo on scan 81 is a separately titled 金鎖鐵蛇關 rule. Its ordered count is year starting Dog from Rat (forward), month backward from the resulting anchor, day forward, hour backward. The passage names two terminal branch pairs (Ox/Goat, Dragon/Dog). Historical outcome statements are unvalidated; they are neither reproduced as predictions nor used as historical-event labels. No worked numerical example or calendar conversion rule is supplied. The candidate assumes inclusive first ordinals and caller-supplied effective lunar month/day and natal branch labels. It separately exposes each coordinate, not "the two numbers."

The Life/Body ruler sections on scans 80–81 also distinguish a Life-palace-indexed star name from a birth-year-indexed Body star name. For the Life horse entry the actor is Po Jun, and for Rat it is Tan Lang; the example tells the reader to seek that star's position. This is actor identity, not an independent coordinate or moving actor rule. Body Rat/Horse is a compound Fire/Bell entry; treating it as either a unique actor or a geometrical position is unsupported.

A separate strong/weak functional-palace list after Bamboo on scan 81 classifies five male strong and four male weak palaces, without classifying the remaining three; it classifies five female strong and expressly all remaining seven female weak. It is relative by palace function, has no weights and does not specify absolute geometry.

## Executable bounded diagnostics

`tools/timing_tests/ziwei_quanshu_emperor_context.py` preserves the source-specific tables and distinctions. In the named ordinal convention only, the four stages are:

- `y = (10 + Y) % 12`
- `m = (y - (M - 1)) % 12`
- `d = (m + (D - 1)) % 12`
- `h = (d - H) % 12`

Rat=0 through Pig=11; month 1–12 and day 1–30 are labels supplied by the caller. There is no leap-month, clock, day-boundary or year-boundary policy in this passage. No other section's assumptions are imported. `emperor_reverse_numbers` remains null, as do event outcomes, scores and unavailable actor coordinates. The four-stage rule is expressly not the Bamboo algorithm.

Focused test: `python3 -m unittest tests.test_ziwei_quanshu_emperor_context` (six tests, including exhaustive 51,840 ordinal combinations, 144 actor anchor combinations, distinct minor versus major direction, categorical strength, invalid labels). No private inputs or empirical outcomes.

## Independent acquisition leads, not source evidence

* 潘國森, 紫微斗數全書古訣辨正, 2017, ISBN 9789888317547 (224 pages): [Google Books authorized frontcover record](https://books.google.com/books?id=RISpDgAAQBAJ&printsec=frontcover), [Google Play US listing](https://play.google.com/store/books/details?id=RISpDgAAQBAJ&gl=US&hl=en_US) listed a $9.99 ebook and free sample on 2026-12-18. This is a storefront observation, not the reader's confirmed regional price. Search-within was unavailable (human-verification response); the Chapter 6 target remains unread.
* 紫微斗數捷覽, 2016, 462 pages: [Google Books authorized frontcover record](https://books.google.com/books?id=rZRcCwAAQBAJ&printsec=frontcover), [Google Play listing](https://play.google.com/store/books/details?id=rZRcCwAAQBAJ&hl=zh_TW) describes facsimile plus newly punctuated text. Search-within was unavailable; no annual-table target leaf confirmed.
* 王裁珊, 斗數宣微 新修訂版, 2015, ISBN 9789888316250 (122 pages): [Google Books metadata](https://books.google.com/books?id=b7GTBgAAQBAJ), [vendor listing](https://www.xinyi.hk/goods-7090.html) with separate public preview images. All four publisher/vendor preview images were directly inspected: [front cover](https://www.xinyi.hk/images/201503/goods_img/7090_P_1426136709247.jpg), [interior title leaf](https://www.xinyi.hk/images/201503/goods_img/7090_P_1426136709454.jpg), [page 4 general introduction](https://www.xinyi.hk/images/201503/goods_img/7090_P_1426136709685.jpg), and [back cover](https://www.xinyi.hk/images/201503/goods_img/7090_P_1426136709251.jpg). The interior title leaf bears the cyclical 乙亥 winter-start date, consistent with the back-cover dating of this witness to 1935. These images are not Q21 and do not disclose that answer. No inference of additional preview availability or holding is made.

No payment or request was made through these routes. The parent checkpoint can independently decide acquisition. Search-within human verification was not bypassed.

## Remaining blockers

The Bamboo text explicitly refers back to 帝星局 for two reverse-count numbers, but inspection of the adjacent distinct rules does not locate their numerical source, origin or order. Actor lookup, four-stage ordinal counting, functional strength and the known minor-limit direction do not establish that antecedent. Neither Jielan's annual-table transition nor Wang Q21 is recovered from the new catalogs. Keep these gaps explicit; do not substitute a modern method or upgrade the coverage registry on these leads alone.
