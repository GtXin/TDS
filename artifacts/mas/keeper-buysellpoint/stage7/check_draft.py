"""Exercise the packet renderer and submission gates without creating a live test, ruling or key."""
from __future__ import annotations

from collections import Counter
from pathlib import Path
import re
from papers import AUTHORS, BASE, PHASES, SIDES, RAW_ID, form, read_csv, source, label
from score import stage_result, validate


def draft():
    rows, by_id, _ = source()
    true = [(j,r) for j,r in enumerate(rows) if r["voice"] in AUTHORS]
    tokens=set()
    counts={}
    for side in SIDES:
        found=[]
        seen_context=set()
        for i,phase in enumerate(PHASES):
            path = BASE / "draft" / side / phase / "paper"
            assert {x.name for x in path.iterdir()}=={"text.csv","verdicts.csv","pages.md","read.md","claims.md"}
            sheets=read_csv(path/"text.csv")[1]
            header,blank=read_csv(path/"verdicts.csv")
            assert header==form(("A","B"))
            assert len(blank)==len(sheets)==635
            assert all(not any(v for k,v in r.items() if k!="token") for r in blank)
            assert [r["token"] for r in blank]==[r["token"] for r in sheets]
            assert len({r["token"] for r in sheets})==len(sheets)
            assert not tokens.intersection(r["token"] for r in sheets)
            tokens.update(r["token"] for r in sheets)
            pages = (path/"pages.md").read_text()
            for cell,(j,r) in zip(sheets,true[635*i:635*(i+1)]):
                assert all(cell[k]==r[k] for k in ("voice","claims","text"))
                assert pages.count(cell["token"])==1
                assert label(r) in pages
                found.append(r["id"])
                for step,tag in ((-1,"before"),(1,"after")):
                    z=j+step
                    while 0<=z<len(rows) and rows[z]["lesson"]==r["lesson"]:
                        other=rows[z]
                        assert label(other) in cell[tag]
                        if other["voice"] in AUTHORS:
                            break
                        seen_context.add(other["id"])
                        z+=step
            for f in path.iterdir():
                assert not RAW_ID.search(f.read_text())
        assert found==[r["id"] for _,r in true]
        assert seen_context=={k for k,r in by_id.items() if r["voice"] not in AUTHORS}
        counts[side]={"targets":len(found),"questions+editors":len(seen_context)}
    assert len(tokens)==2540
    print("Draft and adjacent sources exact",counts)


def rejects(f):
    try:
        f()
    except ValueError:
        return
    raise AssertionError("accepted invalid input")


def shape():
    # Deliberately artificial one-row fixtures, unrelated to the source or reviewer packets.
    ab=("A","B")
    fields=form(ab)
    mock=dict(zip(fields,("dummy","outside","0","","fits","1","fixture")))
    assert validate(fields,[mock],["dummy"],ab)==[mock]
    for dataset in ([],[mock,mock],[{**mock,"A":"not-a-label"}],[{**mock,"token":"intruder"}],
                    [{**mock,"B_inherited":"?"}],[{**mock,"B_reason":""}],[{**mock,"A":"conflicts"}]):
        rejects(lambda:validate(fields,dataset,["dummy"],ab))
    rejects(lambda:validate(fields[:-1],[mock],["dummy"],ab))
    entries=[{"token":str(i),"source":str(i) if i<635 else "","A":"","B":""} for i in range(645)]
    values=[{**mock,"token":str(i)} for i in range(645)]
    for k,r in zip(entries[635:], values[635:]):
        k["A"]=r["A"]="outside"
        k["B"]=r["B"]="outside"
    assert stage_result(entries,values,ab)[0]["passed"]
    values[641]["A"]=values[641]["B"]="follows"
    check,clean=stage_result(entries,values,ab)
    assert check["passed"] and check["mismatch_rows"]==1 and len(clean)==635
    values[643]["B"]="conflicts"
    assert not stage_result(entries,values,ab)[0]["passed"]
    dummy=[{"V":v,"token":str(i)} for i,v in enumerate(("silent","swallowed")+("outside",)*8)]
    answers=[dict(r) for r in dummy]
    assert stage_result(dummy,answers,("V",))[0]["passed"]
    for i in (0,1):
        alt=[dict(r) for r in dummy]
        alt[i]["V"]="fits"
        assert not stage_result(dummy,alt,("V",))[0]["passed"]
    print("Shape, duplicate, omission, foreign token, inherited, reasons, labels, main and calibration gates passed")


if __name__=="__main__":
    draft()
    shape()
