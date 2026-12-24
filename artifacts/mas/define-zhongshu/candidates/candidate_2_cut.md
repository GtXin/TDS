# Candidate 2 after the cut (step 6)

**Idea.** A center is the range of prices shared by three consecutive pieces, and it lasts until price, having left the range, turns back and does not reach it.

1. **Forming.** Three consecutive pieces that share at least one price form a center. Its range is all the prices they share.
2. **End.** The center ends with the first later piece that runs towards the range without reaching it. This piece is the *return*, the piece just before it the *leaving piece*.
3. **Members.** To the center belong its three forming pieces and all later pieces before the leaving piece.
4. **Which three.** The first center is formed by the earliest three such pieces whose first runs the same way as piece 1 of the list. Each next center is formed by the earliest three such pieces whose first runs the same way as the last return, starting with that return or later, with at least one piece between the two centers.

*Runs towards*: falling from above the range, or rising from below it. *Reaches*: shares at least one price with it, prices inside the piece included. A piece here is always completed (see `ground.md`).

**Range, as a calculation.** From the highest of the three lows (ZD) to the lowest of the three highs (ZG), both included. If ZD > ZG the three share no price.

**Test, for a list that may still grow.**
1. Set s = 1.
2. If piece s+2 does not exist: *no further center formed yet*. Stop.
3. Compute ZD and ZG of pieces s to s+2. If ZD > ZG, add 2 to s and go to 2. Otherwise a center is *formed*, range ZD to ZG.
4. Look for the first k from s+3 on with: piece k falls and its low is above ZG, or piece k rises and its high is below ZD.
5. If there is one, the center has *ended*: piece k−1 leaves, piece k is the return. Set s = k if k−1 > s+2, otherwise s = k+2, and go to 2.
6. If there is none, the center has *not ended* if the last piece ends inside the range, edges included, and it is *not yet decided* otherwise.
