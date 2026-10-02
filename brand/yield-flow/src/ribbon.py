import math
def bez(p0,p1,p2,p3,t):
    u=1-t
    return (u*u*u*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t*t*t*p3[0],
            u*u*u*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t*t*t*p3[1])
def dbez(p0,p1,p2,p3,t):
    u=1-t
    return (3*u*u*(p1[0]-p0[0])+6*u*t*(p2[0]-p1[0])+3*t*t*(p3[0]-p2[0]),
            3*u*u*(p1[1]-p0[1])+6*u*t*(p2[1]-p1[1])+3*t*t*(p3[1]-p2[1]))
def ribbon(segs, w0, w1, n=48, ease=lambda t:t):
    """segs: list of cubic (p0,p1,p2,p3) forming a continuous centerline. width interpolates w0->w1 over the whole length."""
    pts=[]; tans=[]
    for si,(p0,p1,p2,p3) in enumerate(segs):
        for i in range(n+1):
            if si>0 and i==0: continue
            t=i/n
            pts.append(bez(p0,p1,p2,p3,t)); tans.append(dbez(p0,p1,p2,p3,t))
    # cumulative length for width param
    cum=[0]
    for a,b in zip(pts,pts[1:]): cum.append(cum[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    L=cum[-1]
    left=[];right=[]
    for p,tn,c in zip(pts,tans,cum):
        s=ease(c/L); w=w0+(w1-w0)*s
        m=math.hypot(*tn) or 1; nx,ny=-tn[1]/m,tn[0]/m
        left.append((p[0]+nx*w/2,p[1]+ny*w/2)); right.append((p[0]-nx*w/2,p[1]-ny*w/2))
    poly=left+right[::-1]
    return "M"+" L".join(f"{x:.2f} {y:.2f}" for x,y in poly)+" Z"
def mirror(d,cx=60):
    # mirror a path string about x=cx (only M/L/Z absolute pairs)
    out=[]
    for tok in d.replace("M","M ").replace("L","L ").split():
        out.append(tok)
    res=[];i=0
    while i<len(out):
        t=out[i]
        if t in("M","L"): x=float(out[i+1]); y=out[i+2]; res.append(f"{t}{2*cx-x:.2f} {y}"); i+=3
        else: res.append(t); i+=1
    return " ".join(res)
