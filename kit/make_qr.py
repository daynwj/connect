# Builds the branded Connect QR as SVG: blue modules, DJ monogram in the middle,
# optional rounded border. Error correction H so the logo can cover the center.
import sys, qrcode
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
from matplotlib.path import Path

URL="https://daynwj.github.io/connect/"
BLUE="#0033A0"; RED="#D40000"

def text_path_d(txt, size):
    tp=TextPath((0,0),txt,size=size,prop=FontProperties(fname="/usr/share/fonts/opentype/inter/Inter-Bold.otf"))
    ext=tp.get_extents(); d=[]
    for verts,code in tp.iter_segments():
        # flip y (SVG grows down)
        pts=[(verts[i],-verts[i+1]) for i in range(0,len(verts),2)]
        if code==Path.MOVETO: d.append("M%.3f %.3f"%pts[0])
        elif code==Path.LINETO: d.append("L%.3f %.3f"%pts[0])
        elif code==Path.CURVE3: d.append("Q%.3f %.3f %.3f %.3f"%(pts[0]+pts[1]))
        elif code==Path.CURVE4: d.append("C%.3f %.3f %.3f %.3f %.3f %.3f"%(pts[0]+pts[1]+pts[2]))
        elif code==Path.CLOSEPOLY: d.append("Z")
    return " ".join(d), ext

def build(border=True,quiet=4,bg=True):
    q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H,border=0,box_size=1)
    q.add_data(URL); q.make(fit=True)
    m=q.get_matrix(); n=len(m)
    frame=1.2 if border else 0                # border thickness
    pad=quiet+frame; W=n+2*pad
    # logo box: about 22% of the code's width, centered, snapped to whole modules
    lb=round(n*0.24); lb+= (n-lb)%2; lo=(n-lb)//2
    rects=[]
    for y in range(n):
        for x in range(n):
            if m[y][x] and not (lo-1<=x<lo+lb+1 and lo-1<=y<lo+lb+1):   # clear a 1-module ring around the logo
                rects.append(f"M{x+pad} {y+pad}h1v1h-1z")
    d,ext=text_path_d("DJ",10)
    s=(lb*0.62)/ext.width                     # letters fill ~62% of logo width
    tx=pad+lo+lb/2-(ext.x0+ext.width/2)*s
    ty=pad+lo+lb*0.52+ext.height*s/2 - (ext.y0+ext.height)*s + ext.height*s - ext.height*s
    # vertical: center letters slightly above middle to leave room for the underline
    cap_top=-(ext.y0+ext.height)*s; cap_bot=-ext.y0*s
    ty=pad+lo+lb*0.46-(cap_top+cap_bot)/2
    ul_w=lb*0.62; ul_y=ty+cap_bot+lb*0.10
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.2f} {W:.2f}" role="img" aria-label="QR code that opens daynwj.github.io/connect">']
    if border:
        out.append(f'<rect x="{frame/2:.2f}" y="{frame/2:.2f}" width="{W-frame:.2f}" height="{W-frame:.2f}" rx="3.2" fill="#fff" stroke="{BLUE}" stroke-width="{frame:.2f}"/>')
    else:
        if bg: out.append(f'<rect width="{W:.2f}" height="{W:.2f}" fill="#fff"/>')
    out.append(f'<path fill="{BLUE}" shape-rendering="crispEdges" d="{"".join(rects)}"/>')
    out.append(f'<g transform="translate({tx:.3f} {ty:.3f}) scale({s:.4f})"><path fill="{BLUE}" d="{d}"/></g>')
    out.append(f'<rect x="{pad+lo+lb/2-ul_w/2:.3f}" y="{ul_y:.3f}" width="{ul_w:.3f}" height="{lb*0.09:.3f}" fill="{RED}"/>')
    out.append('</svg>')
    return "\n".join(out), n

if __name__=="__main__":
    for b,name in [(True,"qr-border"),(False,"qr-plain")]:
        svg,n=build(b); open(f"/home/claude/qrwork/{name}.svg","w").write(svg); print(name,"modules",n)
