# Decisions — 中枢

All decisions here are **provisional**. They were made by the coordinator as stand-in for the referee, before any candidate was written. Sid and KWX can overrule each of them.

## Senses (step 3)

中枢 stands for several things in the lessons. The run defines the first.

| Sense | Where | In this run |
|---|---|---|
| the object made of overlapping completed pieces of the next lower level | L17:45, L18:24, L52:82, L69:347 | **defined** |
| the overlap of neighbouring bars, "borrowed" for one day's chart | L46:25, L47:91, L47:123 | outside |
| 类中枢, overlapping strokes inside a segment | L64:49, L65:187, L80:380 | outside |
| a loose middle or reference price | L68:83, L97:98 | outside |

中枢完成 means *formed* in L45:24, L54:63, L21:42 and *ended* in L41:317, L49:64, L51:76. The run uses **formed 形成** and **ended 结束** and never 完成 for a center.

## Contradictions decided (step 4)

| # | Question | One side | Other side | Provisional decision |
|---|---|---|---|---|
| D1 | A return that exactly touches the edge | out: L20:74 | still in: L54:31 (worked chart), L20:128, L35:46 | **still in.** A worked chart with the author's own answer, and the theorem on extension, against one wording |
| D2 | One single shared price | L54:169, L54:41: counts | L19:1063 says it cannot happen | **counts** |
| D3 | Does the first piece have a fixed direction | yes: L24:62, L25:244, L23:658, L64:531 | no: L43:172, L38:24 | **yes, once the direction of the run is known**, that is after an earlier center has been left. At the start of a list the direction is unknown and both starts are accepted (L54:39–41 allows both) |
| D4 | Must a piece lie between two centers | yes: L54:45 | L57:42, L88:28 reuse pieces, as another grouping | **yes.** The leaving piece connects and belongs to neither center |
| D5 | Fewest pieces up to the end | five: L61:56 | four: L54:31, last sentence | **open for the candidates.** The case list accepts both |
| D6 | Must the third piece be completed | yes: L18:24, L45:26, L51:236 | formed earlier: L87:29, L61:96 | **yes** |
| D7 | A limit on the number of pieces | nine: L33:16, L32:128, L92:38, L96:65 | none: L18:40, L17:535, L20:50 | **not decided.** On the list of claims, so no candidate may settle it by wording |
| D8 | The leaving move may be several pieces | L69:291, L73:103 | L61:56, L68:129: one piece | **one piece.** The longer moves belong to a center that has already grown in level |

## Claims to be tested

As in `frame.md`: every movement ends; every completed movement contains a center; nine pieces make a larger center.

## Decisions made after the candidates (step 5)

| # | Question | Sources | Provisional decision |
|---|---|---|---|
| D9 | Piece 69–70 leaves center 66–69 and is also the first piece of center 69–72, and 70–73 is refused "因为这里需要满足结合律" | L61:40, L61:56 | **another grouping**, like L57:42 and L88:28, chosen after the fact. Point 71 is the third buy point of 66–69 in the same lesson, as both candidates say. The sentence stays on the sheet as not followed. Both candidates and memo 022 would continue from 70 |
| D10 | Which candidate goes on | `trials/step6_minimalist.md` | **candidate 2, as cut by the minimalist.** Candidate 1 can end a center with a piece that runs away from the range. This settles D5 for **four pieces**: the third piece may be the leaving piece (L54:31). L61:56 "至少需要有5段" is not followed. Deviation from memo 041: candidate 1 was not repaired and tried in step 7 |
| D11 | When the third piece is the leaving piece, may the next center start with the return | L54:45 against passing over an overlapping triple | **no, one piece must lie between two centers.** L54:45 calls this "有一个原则是必须知道的". Cost: a triple is passed over, and the ranges of the two centers can then overlap |
| D12 | Three cases added on the minimalist's advice | same report | cases 17–19 |

## Decisions after the first round of step 7

| # | Question | Evidence | Provisional decision |
|---|---|---|---|
| D13 | Drop "at least one piece between the two centers" (replaces D11) | `variant.py`: with the clause, ranges of successive centers overlap in 5,692 of 81,387 pairs and the next center lies on the wrong side in 2,988; without it 0 of 91,622. L20:36 forbids overlap in a trend; L46:25 | **dropped.** When the third piece is the leaving piece it is itself the connection. L54:45 is then met only in this loose sense and stands on the sheet |
| D14 | Three overlapping pieces that start in the wrong direction are passed over (L17:45 and ten more rows) | Three connected pieces share no price only if the third lies wholly beyond the first, and that shows the run. L24:62 "不是随便三段就是的" | **kept.** L24:62 and L25:244 outweigh the general wording |
| D15 | The first center of a list can have the wrong direction (L24:62, L25:244, L39:32, L99:33) | The run before the list is not known | **kept, and said openly:** the start of the first center is provisional |
| D16 | Prices inside the return count (L24:152 speaks of its last leg only) | L70:48, L78:70 | **they count** |
| D17 | Bars, ticks, flat lines and gaps as lowest pieces (L17:47, L20:48, L28:528, L35:16, L18:52, L33:24) | another base than ours, see `ground.md`; L68:107, L83:19 build from segments | **not followed**, by the choice of ground |

Case 19 now reads: 1-3 range 13-16 ended, 4 leaves, 5 shows it; 5-7 range 18-22 ended, 7 leaves, 8 shows it; then 8-10 range 10-14.
