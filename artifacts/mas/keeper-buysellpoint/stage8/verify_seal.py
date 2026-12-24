"""Check the private and the published parts without opening unsubmitted review work."""
from seal import *
from papers import label

def audit():
    authentic=original()
    check(read_csv(THIS/"source.csv")[1]==authentic,"source mismatch")
    approved=load(THIS/"exercises.json")
    check(approved==exercises(),"control decisions changed")
    altered={item["after"]:item for item in approved}
    stream=[]
    for row in authentic:
        stream.append(row)
        if row["id"] in altered:
            stream.append({**row,"id":"","text":altered[row["id"]]["text"]})
    targets=[i for i,r in enumerate(stream) if r["voice"]=="reply"]
    check(len(targets)==208 and len(stream)==317,"reply or source count")
    all_ids=set()
    for s in SIDES:
        restored=[]
        for tag in ALL:
            d=PRIVATE/s/tag
            hashes=load(d/"manifest.json")
            check(check_paper(d/"paper",tag in CAL)==hashes,"staged file changed")
            public=PUBLIC/s/tag/"paper"
            if public.is_dir():
                check({str(f.relative_to(public)):sha(f) for f in public.rglob("*") if f.is_file()}==hashes,"public copy changed")
            keys=read_csv(d/"private.csv")[1]
            aliases={r["token"] for r in keys}
            check(len(aliases)==len(keys) and not all_ids&aliases,"ambiguous aliases")
            all_ids|=aliases
            if tag in CAL:
                check(len(keys)==10 and stage_result(keys,keys,("V",))[0]["passed"],"calibration invalid")
                continue
            for row,orig in zip(read_csv(d/"paper"/"text.csv")[1],keys):
                j=targets[len(restored)]
                target=stream[j]
                check(row["text"]==target["text"] and row["token"]==orig["token"] and orig["source"]==target["id"],"target identity")
                for delta,col in ((-1,"before"),(1,"after")):
                    context=[]
                    found=0
                    pos=j+delta
                    while 0<=pos<len(stream) and found<2:
                        context.append(label(stream[pos]))
                        found+=int(stream[pos]["voice"]=="reply")
                        pos+=delta
                    check(row[col]==" ".join(context[::delta]),"context drop")
                if not orig["source"]:
                    check(orig["V"]==altered[stream[j-1]["id"]]["V"],"gate key changed")
                restored.append(target["id"])
        check([v for v in restored if v]==[r["id"] for r in authentic if r["voice"]=="reply"],"coverage incomplete")
    print("Staged and issued files, both independent identifiers, checks and full adjacent context verified.")
if __name__=="__main__":
    audit()
