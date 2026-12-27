"""Build a few glossy 3D icons as .glb files for After Effects.
Usage: python3 example_icons.py OUTPUT_FOLDER   (needs Pillow)"""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from prim import *
def save(out,name,parts,textures=None):
    fixed=[]
    for i,(m,mat) in enumerate(parts):
        m.t=wind(m);fixed.append((f'{name}_{i}',m,mat))
    write(os.path.join(out,name+'.glb'),fixed,textures or {});print('made',name)
def wind(m):
    """make triangle winding agree with the normals, or surfaces render black"""
    o=[]
    for a,b,c in m.t:
        p,q,r=m.v[a],m.v[b],m.v[c];u=[q[k]-p[k] for k in range(3)];v=[r[k]-p[k] for k in range(3)]
        f=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
        if sum(x*x for x in f)<1e-16:continue
        o.append((a,b,c) if sum(f[k]*m.n[a][k] for k in range(3))>=0 else (a,c,b))
    return o
if __name__=='__main__':
    if len(sys.argv)<2:sys.exit(__doc__)
    out=sys.argv[1];os.makedirs(out,exist_ok=True)
    save(out,'heart',[(ext(heart(1),d=.62,b=.26,st=12),BLUE)])
    save(out,'star',[(ext(star(1,.17),d=.42,b=.1),CHROME)])
    save(out,'play',[(xf(lathe([(0,.2),(.9,.2),(1,.1),(1,-.1),(.9,-.2),(0,-.2)],96),rx=90),BLUE),(torus(.98,.06),CHROME),(xf(ext([(-.3,-.46),(.5,0),(-.3,.46)],d=.26,b=.1),t=(0,0,.24)),WHITE)])
    save(out,'tile',[(box(2,2,.62,.5,.2),BLUE),(xf(ext(heart(.62),d=.34,b=.14,st=10),t=(0,0,.38)),WHITE)])
    save(out,'bottle',[(lathe([(0,.95),(.22,.95),(.3,.93),(.62,.8),(.72,.66),(.74,.5),(.74,-.9),(.7,-1.02),(.6,-1.08),(0,-1.08)]),GLASS),(xf(lathe([(0,.26),(.32,.26),(.37,.21),(.37,-.24),(0,-.27)]),t=(0,1.25,0)),BLACK)])
    for i,h in enumerate((.6,1.1,1.8)):save(out,f'bar_{i+1}',[(xf(box(.6,h,.6,.1,.07),t=(0,h/2,0)),WHITE if i%2 else BLUE)])
