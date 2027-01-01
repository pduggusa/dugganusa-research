# How Many Dimensions Are Enough? Slicing, Blending and a Predictor That Failed

**Author:** Patrick Duggan, DugganUSA LLC (ORCID 0009-0001-0628-9963)
**Written with:** Claude (Anthropic), amanuensis
**Version:** 1.0
**Date:** 2027-01-01
**License:** CC BY 4.0
**Code:** [how-many-dimensions.py](./code/how-many-dimensions.py), made-up data only

## Conclusion, briefly

We wanted to know which address blocks will later be named by a threat feed. Our old rule failed when we replayed it
against a pass mark written first. A different fact, that another block on the same network was already named, looks better
and is **unproven**. Slicing by more dimensions runs out of data quickly. Blending all the dimensions at once avoids that, and
on our data a blend of degree 8 did as well as degree 12. We have not shown that the blend predicts anything.
A plain logistic regression did better than the blend on the same blocks, by a narrow margin.
Five predictions below are registered before the answer exists.

**We do not claim the mathematics is new.** Every piece has earlier work, listed at the end. We found no one using a
degree-8 associative memory to vote on which address blocks get named next. We ran a few searches, not a literature review.

## The data

Address blocks (/24) seen by our own sensors. For each we keep only what was known in its first 7 days, then look at the next
180 days for a third-party feed naming malware on the block. Blocks named before day 7 are left out. 1,008 blocks had
finished their 180 days by January 1, 2027; 53 were named. They sit on 312 networks, plus blocks with no network number.

## 1. The old rule failed

The rule: flag a block when a third distinct address in it reaches us within 30 days. In December 2026 our own replay said
22% of flagged blocks were later named, against 8.6% of others. On January 1 we wrote a pass mark (at least 1.5 times, with the
low end of the 95% range above 1), then replayed it on every finished window.

| | Flagged, later named | Others, later named | Times | 95% range | |
|---|---|---|---|---|---|
| All finished windows | 6 of 72 (8.3%) | 57 of 1,005 (5.7%) | 1.47 | 0.66 to 3.29 | **Fail** |
| Windows December could not see | 0 of 26 | 17 of 261 (6.5%) | | | **Unknown**, too few |
| Only the feeds' own first-seen dates | 7 of 79 (8.9%) | 35 of 1,046 (3.3%) | 2.65 | 1.22 to 5.77 | Pass |

The first and third were both required. **Why December was wrong:** of its 11 hits in 51 flagged blocks, 5 had been named
*before* we flagged them. The write-up said those were excluded. The script did not exclude them.

(These counts start at the flag, or the first sighting, not at day 7, so they differ slightly from the 1,008.)

## 2. Six facts, chosen before looking

Likelihood-ratio G², with false finds held to 10% (Benjamini-Hochberg).

| Known by day 7 | Yes: later named | No: later named | Reading |
|---|---|---|---|
| Another block on its network was already named | 28 of 343 | 25 of 665 | **Lead**, 2.17 times, p = 0.004 |
| Three or more addresses | 1 of 37 | 52 of 971 | Nothing |
| Ten or more different paths | 4 of 94 | 49 of 914 | Nothing |
| Seen on two or more days | 4 of 88 | 49 of 920 | Nothing |
| Carried a payload; seen at several sites | none | | **Unknown**: not recorded that early |

Blocks on one network are not independent. Redrawing whole networks, the lead does **not** hold by itself (0.70 to 5.38).
Compared inside the same kind of network it does: 6.34 times (2.17 to 17.22). Inside the same size of network, 8.21 (2.93 to
21.58). The comparison side is thin. Among cloud blocks with no named neighbor, 1 of 164 was named. One or two more would
move the ratio a lot. A check made after seeing the result, without the largest single network, gave 4.84 (1.93 to 11.86).

## 3. Slicing: depth costs data

Eight dimensions make 255 combinations. We scored every one on networks it was not chosen on, and let a depth count only if it
beat the best lower depth with the low end of a 99.4% range above zero.

On 1,008 blocks **no depth was earned.** Three came closest (gain 22.9, range -6.2 to 55.7): named neighbor, kind of network and
country. By depth 5 a typical cell holds 3 blocks. At depth 8 it holds 1.

Is that shallow truth, or thin data? We hid patterns of known depth in made-up blocks (9% against 1.6%, 300 networks) and counted
how often the search found them in 3 tries:

| Hidden depth | 1,000 blocks | 4,500 | 20,000 |
|---|---|---|---|
| none | 0 false finds | 0 false finds | 0 false finds |
| 1 | 2 of 3 | 3 of 3 | 3 of 3 |
| 2 | 1 of 3 | 3 of 3 | 3 of 3 |
| 3 | 2 of 3 | 3 of 3 | 3 of 3 |
| 5 | 0 of 3 | 3 of 3 | 3 of 3 |
| 8 | 0 of 3 | 0 of 3 | 3 of 3 |

So "we found nothing deeper" means very little at 1,000 blocks. Real patterns are weaker and messier than these, and would need more.

## 4. Blending: the degree of the memory

Instead of cutting the blocks into cells, let every past block vote, weighted by how well it matches. In a dense associative
memory the match is raised to a degree *n*:

    chance(x) = [ sum_i  m(x, i)^n * y_i  +  10 * base ]  /  [ sum_i  m(x, i)^n  +  10 ]

*m* is the share of dimensions that agree, *y* is 1 if that past block was named, and *base* is the average rate. This is also
a kernel-weighted average, which statisticians have used since the 1960s.

**How much fits.** Random memories, a cue with 15% of its values flipped, one recall step, at least 99% right in 95% of 200 cues.
One seed, and sizes only double, so small steps between neighboring degrees are noise.

| Degree | 64 values | 128 values |
|---|---|---|
| 2 (classic Hopfield) | 0 | 8 |
| 8 | 2,048 | 32,768 |
| 12 | 8,192 | over 65,536 (our ceiling) |
| Softmax, sharpness 64 | over 65,536 | over 65,536 |

**On our blocks.** Degree 12 was no better than degree 8 (-0.4, range -3.4 to 2.9), and softmax was no better than degree 8 (-1.4,
range -4.0 to 1.5). The gain flattens from about degree 7. But degree 8 was **not proven better than the plain average**:
10.3, range -5.2 to 25.3. Degree 1 was, barely (3.3, range 0.3 to 6.4), and it was one of 13 tries. Stopping at 8 costs nothing we can measure for blending. For storage it does cost.

Raising a match to a power never changes which single memory is closest. Degree matters only when memories are blended.

**Small learned models.** We then let four small models set the weights themselves. Same held-out networks, 98.75% ranges because there
were four tries. All train on one processor with numpy alone.

| Model | Over the plain average | Over degree 8 |
|---|---|---|
| Logistic regression | 41.9 (3.1 to 84.4) | 31.6 (1.6 to 62.1) |
| Logistic regression with every pair | 34.1 (-1.1 to 72.9) | 23.8 (-1.9 to 51.2) |
| Small neural net | 35.3 (-6.5 to 79.4) | 25.0 (-4.3 to 55.3) |
| Memory with one learned weight per dimension | 8.3 (-17.0 to 31.6) | -2.0 (-11.9 to 6.7) |

The simplest model is the only one that cleared zero, and only just, on blocks we had already studied. It is a lead, not a result. On made-up
data with nothing in it, none of the four beat the average.

## 5. Eight Taylor terms, no clipping

Eight Taylor terms of exp(z) are within 1% only from about -2.0 to +3.5. Used directly at sharpness 64 and 64 values, they recalled
4,096 memories where softmax recalled over 65,536. An even-degree Taylor polynomial of exp is never negative, so the input can be
halved and the answer squared back, with no clipping:

    exp(z) = ( T8(z / 32) )^32

That recalled as many memories as softmax at every size and sharpness we tried, up to our ceiling. It is within 1% at z = 64 and 32% off at
z = -64, where the weight is close to nothing. tanh is less forgiving: its 7-term polynomial is 2% off at 1 and 49% off at 1.5.

## 6. Antipatterns, free to take

Each of these is ours.

1. **Counting what was already known.** Five of eleven "predictions" had been named first. Exclude them in the code, not in the write-up.
2. **Tuning and scoring on the same rows.** Our 22% came from the data that chose the rule.
3. **Counting rows when the unit is the network.** The same 2.17 times looks solid by block and falls apart by network.
4. **Reading an empty column as a "no".** Two facts were not recorded early enough. They are unknown, not zero.
5. **Going deep on thin data.** Eight dimensions on 1,008 blocks leaves one block per cell.
6. **Calling a missed pattern an absent one.** Plant one first and see if your method can find it.
7. **Peeking at the next test.** We saw test A's running score while counting its blocks. We say so, and added blind versions.
8. **Letting the evidence expire.** Our tables were set to delete themselves before the judging date. We caught it while writing this.

## 7. Predictions, registered before the answer

4,535 blocks had not finished their 180 days on January 1, 2027. The blocks, flags and votes are frozen in one file. The list stays
private because it describes our sensors. Its SHA-256 is:

`a68300249bf85f028e6ef74debdfb277da51b2e7fd8386d89f280cb3cdc50a5f`

**Pass mark for all five:** at least 1.5 times, with the low end of a 97.5% range above 1, redrawing whole networks. Under 20 blocks on
the yes side, or under 5 hits in total, is unknown. First look March 1, 2027 (952 windows over by then). Last look July 8, 2027 (all).

- **A.** Blocks whose network already had a named block by day 7 will be named at least 1.5 times as often as the rest by July 8, 2027.
- **B.** The same will hold when blocks are compared only inside the same kind of network, by July 8, 2027.
- **C.** Among blocks no feed had named by January 1, 2027, those with a named neighbor will be named at least 1.5 times as often as the rest, compared inside the same month of window end, by July 8, 2027.
- **D.** Among those same blocks, the fifth that a degree-8 memory votes highest will be named at least 1.5 times as often as the rest, compared inside the same month of window end, by July 8, 2027.
- **E.** Among those same blocks, the fifth that a logistic regression rates highest will be named at least 1.5 times as often as the rest, compared inside the same month of window end, by July 8, 2027.

**A and B are not fully blind.** We had seen their running count: 118 of 2,349 against 68 of 2,186, about 1.6 times. C, D and E cover
only the 4,349 blocks with no name yet, so that count cannot help them. C and D overlap: 722 of the 869 blocks in D's top fifth also have a named
neighbor, so they are not two independent confirmations. D and E share 562 of their 869 blocks. In D and E the
models use seven dimensions, leaving out the month.

E's picks are in a second frozen file, SHA-256:

`7513e0bcd487b47740173452ad3e9045df5e3f2f5165a92ae007a9c4632cb5f5`

## Limits

- One small sensor network, one outcome, one frozen copy. "Named" means a feed named it, not that it was bad.
- The rules in sections 1 to 5 were written down before each run in a private repository, so a reader cannot check those times. The
  exceptions are the largest-network check and the no-clipping check, both made after. Section 7 is public from the day it is pushed.
- We chose sections 2 to 4 on the same 1,008 blocks. That is exploration. Only section 7 can confirm anything.

## Earlier work this stands on

- Krotov and Hopfield, [Dense Associative Memory for Pattern Recognition](https://arxiv.org/abs/1606.01164) (2016)
- Demircigil and others, [On a Model of Associative Memory with Huge Storage Capacity](https://doi.org/10.1007/s10955-017-1806-y) (2017)
- Lucibello and Mézard, [The Exponential Capacity of Dense Associative Memories](https://arxiv.org/abs/2304.14964) (2023)
- Collins and others, [Using Uncleanliness to Predict Future Botnet Addresses](https://sigcommconfs.hosting2.acm.org/imc/2007/papers/imc174.pdf) (2007): bad addresses cluster, and clusters predict
- [Internet Bad Neighborhoods Temporal Behavior](https://repository.tudelft.nl/record/uuid:c00b5dad-27a2-463a-972b-8f2fe433a847), TU Delft repository
- [Predictive blacklisting as a recommendation problem](https://arxiv.org/abs/0908.2007), UC Irvine (2009)
- Halving and squaring is the standard "scaling and squaring" way to compute exponentials.
