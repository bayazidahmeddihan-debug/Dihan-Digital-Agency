import sys, os, math; S=sys.argv[1]; OUT=sys.argv[2]; sys.path.insert(0,S)
from ribbon import bez, dbez
from textpath import text_to_path
INK="#0B1E3F"; ACC="#19C37D"; WHITE="#FFFFFF"; PAPER="#F6F8FB"
FONT=f"{S}/fonts/Manrope-ExtraBold.ttf"

def ribbon2(segs, widths, n=64):
    """segs: list of cubics; widths: per-segment (w_start, w_end) with smoothstep easing inside each segment."""
    left=[];right=[]
    for si,((p0,p1,p2,p3),(wa,wb)) in enumerate(zip(segs,widths)):
        for i in range(n+1):
            if si>0 and i==0: continue
            t=i/n; p=bez(p0,p1,p2,p3,t); tn=dbez(p0,p1,p2,p3,t)
            s=t*t*(3-2*t); w=wa+(wb-wa)*s
            m=math.hypot(*tn) or 1; nx,ny=-tn[1]/m,tn[0]/m
            left.append((p[0]+nx*w/2,p[1]+ny*w/2)); right.append((p[0]-nx*w/2,p[1]-ny*w/2))
    poly=left+right[::-1]
    return "M"+" L".join(f"{x:.2f} {y:.2f}" for x,y in poly)+" Z", poly

# ---- MARK geometry (design space 120x120) ----
bar_d, bar_poly = ribbon2([((18,16),(32,32),(48,50),(63,68))],[(12,20)])
rib_d, rib_poly = ribbon2([((100,16),(100,48),(60,50),(60,80)),((60,80),(60,90),(60,98),(60,106))],[(12,20),(20,20)])
xs=[p[0] for p in bar_poly+rib_poly]; ys=[p[1] for p in bar_poly+rib_poly]
minx,maxx,miny,maxy=min(xs),max(xs),min(ys),max(ys)
MW,MH=maxx-minx,maxy-miny
def mark_group(bar_fill, rib_fill, x=0,y=0,scale=1.0):
    # places the mark with its bbox top-left at (x,y), height = MH*scale
    return (f'<g transform="translate({x:.3f} {y:.3f}) scale({scale:.5f}) translate({-minx:.3f} {-miny:.3f})">'
            f'<path d="{bar_d}" fill="{bar_fill}"/><path d="{rib_d}" fill="{rib_fill}"/></g>')
def svg(w,h,body,bg=None,extra=""):
    r=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}" height="{h:.2f}">'
            f'<title>Yield Flow</title>{extra}{r}{body}</svg>')
files={}
# 1. Mark alone (tight bbox + small padding)
pad=4
for name,(bf,rf,bg) in {"mark-color":(INK,ACC,None),"mark-ink":(INK,INK,None),"mark-white":(WHITE,WHITE,None),"mark-white-accent":(WHITE,ACC,None)}.items():
    files[f"yield-flow-{name}.svg"]=svg(MW+2*pad,MH+2*pad,mark_group(bf,rf,pad,pad,1))
# 2. Wordmark path (baseline y=0 reference) — measure cap height from 'Y' glyph bounds
def wordmark(text,size,tracking=-0.03):
    d,adv=text_to_path(FONT,text,size,0,0,tracking); return d,adv
# measure cap-height: path of "Y" at size 100
import re
dY,_=wordmark("Y",100,0)
ysY=[float(v) for v in re.findall(r"[-\d.]+ ([-\d.]+)",dY)]
CAP=-min(ysY)  # cap height at size 100 (y negative above baseline)
def lockup_h(text, bf, rf, tf, bg, name, pad=24, size=100):
    d,adv=wordmark(text,size)
    cap=CAP*size/100
    mh=cap*1.28; sc=mh/MH; mw=MW*sc
    gap=mh*0.42
    # descender allowance: none in 'Yield Flow' (no descenders), use cap box; vertically center wordmark on mark
    H=mh+2*pad; W=pad+mw+gap+adv+pad
    baseline=pad+mh/2+cap/2
    body=mark_group(bf,rf,pad,pad,sc)+f'<path transform="translate({pad+mw+gap:.3f} {baseline:.3f})" d="{d}" fill="{tf}"/>'
    files[name]=svg(W,H,body,bg)
def lockup_v(text, bf, rf, tf, bg, name, pad=28, size=80):
    d,adv=wordmark(text,size)
    cap=CAP*size/100
    mh=cap*2.4; sc=mh/MH; mw=MW*sc
    gap=mh*0.34
    W=max(mw,adv)+2*pad; H=pad+mh+gap+cap+pad
    body=mark_group(bf,rf,(W-mw)/2,pad,sc)+f'<path transform="translate({(W-adv)/2:.3f} {pad+mh+gap+cap:.3f})" d="{d}" fill="{tf}"/>'
    files[name]=svg(W,H,body,bg)
for text,tag in [("Yield Flow",""),("Yeild Flow","-alt-spelling")]:
    lockup_h(text,INK,ACC,INK,None,f"yield-flow-logo-horizontal{tag}.svg")
    lockup_h(text,INK,INK,INK,None,f"yield-flow-logo-horizontal-ink{tag}.svg")
    lockup_h(text,WHITE,ACC,WHITE,None,f"yield-flow-logo-horizontal-white{tag}.svg")
    lockup_h(text,WHITE,WHITE,WHITE,None,f"yield-flow-logo-horizontal-white-mono{tag}.svg")
    if not tag:
        lockup_v(text,INK,ACC,INK,None,"yield-flow-logo-stacked.svg")
        lockup_v(text,WHITE,ACC,WHITE,None,"yield-flow-logo-stacked-white.svg")
# 3. App icon / avatar tile (square, rounded) + favicon (square, no rounding, mark fills)
def tile(size,r,bg,bf,rf,name,fill_ratio=0.60):
    mh=size*fill_ratio; sc=mh/MH; mw=MW*sc
    body=f'<rect width="{size}" height="{size}" rx="{r}" fill="{bg}"/>'+mark_group(bf,rf,(size-mw)/2,(size-mh)/2,sc)
    files[name]=svg(size,size,body)
tile(512,112,INK,WHITE,ACC,"yield-flow-icon-ink.svg")
tile(512,112,ACC,INK,INK,"yield-flow-icon-green.svg")
tile(512,112,WHITE,INK,ACC,"yield-flow-icon-white.svg")
tile(512,0,INK,WHITE,ACC,"yield-flow-favicon.svg",0.68)
os.makedirs(OUT,exist_ok=True)
for n,c in files.items(): open(f"{OUT}/{n}","w").write(c)
print("mark bbox",round(MW,2),round(MH,2),"cap",CAP); print("\n".join(sorted(files)))
