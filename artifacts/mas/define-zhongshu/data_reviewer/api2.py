"""centers(pieces) for final_round2.md; output as in api.py: (first, last member, leaving piece, return, ZD, ZG, state), from 0.
state "undecided": the last member is the provisional one of clause 3 (a third forming piece belongs for good)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rule2 import rule

def centers(pieces):
    z = lambda v: None if v is None else v-1
    return [(c['s']-1, c['last']-1, z(c['leave']), z(c['ret']), c['ZD'], c['ZG'],
             'ended' if c['ret'] else 'going on' if c['ZD'] <= pieces[-1][1] <= c['ZG'] else 'undecided') for c in rule(pieces)]
