"""centers(pieces) -> list of (first, last member, leaving piece, return, ZD, ZG, state), counted from 0.
Members and centers come from rule.py. While no leaving piece exists all later pieces count as members
(the literal reading of clause 3), also when the state is "undecided". The clauses know only ended / not ended;
"going on" and "undecided" are told apart as in step 6 of the test."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rule import rule

def centers(pieces):
    out = []
    for c in rule(pieces):
        state = 'ended' if c['ret'] else ('going on' if c['ZD'] <= pieces[-1][1] <= c['ZG'] else 'undecided')
        z = lambda v: None if v is None else v-1
        out.append((c['s']-1, c['last']-1, z(c['leave']), z(c['ret']), c['ZD'], c['ZG'], state))
    return out
