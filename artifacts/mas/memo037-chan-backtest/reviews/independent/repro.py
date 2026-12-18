import sys; sys.path.insert(0, "../../code")
import pandas as pd, engine as E, trade as T
def D(c, o=None): return pd.DataFrame({"open": o or c, "high": c, "low": c, "close": c, "raw_open": o or c, "roll": [False]*len(c)}, dtype=float)
s = E.Signal(1, 1, 0, 98., 98., 105., 0)
print("kind 1 reaches DD=105 exactly, then falls:", T.race(D([100, 105, 97]), s)); print("kind 1 touches the point 98 without passing it, then reaches 106:", T.race(D([100, 98, 106]), s))
a, b = E.Signal(3, 1, 0, 100., 99., 110., 0), E.Signal(3, -1, 2, 103., 101., 95., 2)   # sell born with close 102 above its level 101
print("opposite signal already past its level:", T.positions(D([100, 101, 102, 103, 104, 105]), [a, b]))
