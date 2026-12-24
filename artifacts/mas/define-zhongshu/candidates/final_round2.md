# 中枢 — round 2, after the repairs

A list of consecutive, completed pieces, alternately up and down (see `ground.md`).

**Idea.** A center is the range of prices shared by three consecutive pieces, and it lasts until price, having left the range, turns back and does not reach it.

1. **Forming.** A center is formed by three consecutive pieces that share at least one price. Its range is all the prices they share. Clause 4 says which three.
2. **End.** The first later piece that runs towards the range without reaching it shows that the center has ended. This piece is the *return*, the piece just before it the *leaving piece*.
3. **Members.** The three forming pieces and all later pieces before the leaving piece belong to the center. The leaving piece connects it with what follows. If the third forming piece is itself the leaving piece, it is both. While the center has not ended, all later pieces belong to it, a last one that ends outside the range provisionally.
4. **Which three.** The first center is formed by the earliest three consecutive pieces that share a price and start in the direction of piece 1. Each next center is formed by the earliest three that share a price, begin with the last return or later, and start in the direction of that return.

*Runs towards*: falling from above the range, or rising from below it. *Reaches*: shares at least one price with it, prices inside the piece included.

中文：

1. **形成**　连续三段至少有一个共同价位，形成一个中枢；三段共有的全部价位是它的区间。取哪三段见第 4 条。
2. **结束**　此后第一个朝区间运行、却没有触及区间的段，表明中枢已经结束。这一段叫回抽段，它的前一段叫离开段。
3. **成员**　形成中枢的三段，以及其后、离开段之前的各段，属于这个中枢。离开段连接它与后面的走势；若第三段本身就是离开段，则兼有两种身份。中枢没有结束时，后面各段都属于它，其中终点在区间之外的最后一段暂定。
4. **取哪三段**　第一个中枢，取首段与全列第一段同向、且有共同价位的最早三段。以后每个中枢，从上一个中枢的回抽段起，取首段与该回抽段同向、且有共同价位的最早三段。

“朝区间运行”指从区间上方向下，或从区间下方向上。“触及”指与区间至少有一个共同价位，段内到过的价格也算。

**Test.** s = 1. (a) If piece s+2 does not exist, no further center yet. (b) ZD = highest low, ZG = lowest high of pieces s to s+2; if ZD > ZG add 2 to s and go to (a), otherwise a center is formed. (c) Look for the first k from s+3 on that falls with its low above ZG or rises with its high below ZD. (d) If there is one, ended: k−1 leaves, k is the return; set s = k and go to (a). (e) If there is none: not ended if the last piece ends inside the range, edges included; otherwise not yet decided.
