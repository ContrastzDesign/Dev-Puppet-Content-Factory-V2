# 2D liquify for the duck's beak. Runs with Blender's Python (it ships numpy):
#   /Applications/Blender.app/Contents/MacOS/Blender -b -P liquify.py -- <in.png> <out_dir> [preset[:strength] ...]
# The beak is found by colour (orange) in the input image, so it works on any frame of the duck.
# Presets are lists of brushes in beak-box units: (kind, u, v, radius, dx, dy)
#   u,v = position in the beak box (0,0 = top-left, 1,1 = bottom-right); radius in beak widths
#   kind "push": drag pixels by (dx,dy) beak-heights (dy negative = up); kind "bloat": dx = scale amount (+ grow, - pinch)
import bpy, sys, os
import numpy as np
PRESETS = {   # tuned for the duck facing the camera
 "smile":     [("push",0.04,0.50,0.34,-0.05,-0.42),("push",0.96,0.50,0.34,0.05,-0.42),("push",0.50,0.75,0.30,0,0.14)],
 "big-smile": [("bloat",0.5,0.55,0.75,0.22,0),("push",0.03,0.50,0.38,-0.12,-0.62),("push",0.97,0.50,0.38,0.12,-0.62),("push",0.50,0.80,0.32,0,0.24)],
 "frown":     [("push",0.04,0.55,0.34,0,0.40),("push",0.96,0.55,0.34,0,0.40),("push",0.50,0.35,0.30,0,-0.16)],
 "shock":     [("bloat",0.5,0.58,0.70,0.40,0),("push",0.5,0.95,0.40,0,0.25)],
 "smug":      [("push",0.96,0.50,0.36,0.08,-0.50),("push",0.06,0.55,0.28,0,0.10)],
 "tiny":      [("bloat",0.5,0.55,0.80,-0.35,0)],
}
def load(path):
    im=bpy.data.images.load(path); w,h=im.size
    a=np.empty(w*h*4,dtype=np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im)
    return a.reshape(h,w,4)[::-1].copy()
def save(a,path):
    h,w,_=a.shape; im=bpy.data.images.new("out",w,h,alpha=True)
    im.pixels.foreach_set(np.ascontiguousarray(a[::-1],dtype=np.float32).ravel()); im.filepath_raw=path; im.file_format="PNG"; im.save(); bpy.data.images.remove(im)
def beak_box(a):
    r,g,b,al=a[...,0],a[...,1],a[...,2],a[...,3]; q=g/np.maximum(r,1e-3)
    m=(al>0.5)&(r>0.55)&(q>0.15)&(q<0.42)&(b<0.40)
    rows=np.nonzero((al>0.5).any(1))[0]; top,bot=rows[0],rows[-1]
    m[:int(top+0.12*(bot-top))]=False; m[int(top+0.50*(bot-top)):]=False   # beak sits in the head: below the plume, above the armour
    ys,xs=np.nonzero(m)
    if len(xs)<50: raise SystemExit("beak not found")
    # keep the main blob: drop stray pixels far from the median
    cx,cy=np.median(xs),np.median(ys); k=(np.abs(xs-cx)<a.shape[1]*0.25)&(np.abs(ys-cy)<a.shape[0]*0.12); xs,ys=xs[k],ys[k]
    return np.percentile(xs,1),np.percentile(ys,1),np.percentile(xs,99),np.percentile(ys,99)
def liquify(a,brushes,strength=1.0,box=None):
    h,w,_=a.shape; x0,y0,x1,y1=box or beak_box(a); bw,bh=x1-x0,y1-y0
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); sx,sy=xx.copy(),yy.copy()
    for kind,u,v,rad,dx,dy in brushes:
        cx,cy,R=x0+u*bw,y0+v*bh,rad*bw
        t=np.clip(np.hypot(xx-cx,yy-cy)/R,0,1); f=(1-t*t)**2*strength
        if kind=="push": sx-=dx*bh*f; sy-=dy*bh*f
        else: sx-=(xx-cx)*dx*f/(1+dx*f); sy-=(yy-cy)*dx*f/(1+dx*f)
    sx=np.clip(sx,0,w-1.001); sy=np.clip(sy,0,h-1.001); ix,iy=sx.astype(int),sy.astype(int); fx,fy=(sx-ix)[...,None],(sy-iy)[...,None]
    p=a.copy(); p[...,:3]*=p[...,3:]                      # premultiply so edges stay clean
    o=p[iy,ix]*(1-fx)*(1-fy)+p[iy,ix+1]*fx*(1-fy)+p[iy+1,ix]*(1-fx)*fy+p[iy+1,ix+1]*fx*fy
    o[...,:3]/=np.maximum(o[...,3:],1e-4); return o
if __name__=="__main__":
    args=sys.argv[sys.argv.index("--")+1:]; src,out=args[0],args[1]; want=args[2:] or list(PRESETS)
    a=load(src); box=beak_box(a); print("BEAKBOX",[round(float(x)) for x in box]); os.makedirs(out,exist_ok=True)
    for item in want:
        name,_,s=item.partition(":"); s=float(s) if s else 1.0
        tag=name if s==1.0 else f"{name}_{int(round(s*100)):03d}"
        save(liquify(a,PRESETS[name],s,box),os.path.join(out,f"duck_{tag}.png"))
