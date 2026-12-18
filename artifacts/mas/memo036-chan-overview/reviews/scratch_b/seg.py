# literal test of the memo's two cases at an assumed top, up segment starting at p[0]
def merge(seq,up):
    o=[]
    for lo,hi in seq:
        if o and ((o[-1][0]<=lo and hi<=o[-1][1]) or (lo<=o[-1][0] and o[-1][1]<=hi)):
            a=o[-1]; o[-1]=(max(a[0],lo),max(a[1],hi)) if up else (min(a[0],lo),min(a[1],hi))
        else:o.append((lo,hi))
    return o
def test(p,t):
    """p[t] assumed top"""
    f=lambda i:(min(p[i],p[i+1]),max(p[i],p[i+1]))
    left=merge([f(i) for i in range(1,t,2)],True); right=merge([f(i) for i in range(t,len(p)-1,2)],True)
    if not left or len(right)<2:return None
    a,b,c=left[-1],right[0],right[1]
    if not(b[1]>max(a[1],c[1]) and b[0]>max(a[0],c[0])):return None
    if b[0]<=a[1]:return 'case 1'
    q=merge([f(i) for i in range(t+1,len(p)-1,2)],False)
    for x,y,z in zip(q,q[1:],q[2:]):
        if y[0]<min(x[0],z[0]) and y[1]<min(x[1],z[1]):return 'case 2 by '+str((x,y,z))
    return 'gap, not confirmed'
for p in ([10,18,14,22,16,20,12],[10,16,13,24,18,22,15,20,16,23],[10,16,13,24,18,22,15,30,20,25,12,20,14,26]):
    print(p,{p[t]:test(p,t) for t in range(3,len(p)-1,2)})
