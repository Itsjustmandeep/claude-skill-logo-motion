import math,struct,json,io
from PIL import Image,ImageFilter,ImageDraw,ImageChops
import random
def area(p):return sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))/2
def clean(p,e=1e-6):
    o=[]
    for q in p:
        if not o or math.dist(q,o[-1])>e:o.append(tuple(q))
    if len(o)>1 and math.dist(o[0],o[-1])<=e:o.pop()
    return o
def tri_in(a,b,c,p):
    s=lambda u,v,w:(v[0]-u[0])*(w[1]-u[1])-(v[1]-u[1])*(w[0]-u[0])
    return s(a,b,p)>=-1e-12 and s(b,c,p)>=-1e-12 and s(c,a,p)>=-1e-12
def triangulate(outer,holes):
    """ear clipping; returns points and triangle indices (ccw)"""
    pts=list(outer);idx=list(range(len(outer)))
    hs=[]
    for h in holes:
        b=len(pts);pts+=h;hs.append(list(range(b,b+len(h))))
    hs.sort(key=lambda h:-max(pts[i][0] for i in h))
    def cross(a,b,c,d):
        s=lambda u,v,w:(v[0]-u[0])*(w[1]-u[1])-(v[1]-u[1])*(w[0]-u[0])
        return s(a,b,c)*s(a,b,d)<-1e-12 and s(c,d,a)*s(c,d,b)<-1e-12
    for h in hs:
        k=max(range(len(h)),key=lambda i:pts[h[i]][0]);p=pts[h[k]]
        edges=[(idx[i],idx[(i+1)%len(idx)]) for i in range(len(idx))]+[(g[i],g[(i+1)%len(g)]) for g in hs for i in range(len(g))]
        for j in sorted(range(len(idx)),key=lambda j:math.dist(pts[idx[j]],p)):
            q=pts[idx[j]]
            if not any(cross(p,q,pts[a],pts[b]) for a,b in edges):break
        idx=idx[:j+1]+h[k:]+h[:k+1]+idx[j:]
    T=[];g=0
    while len(idx)>3 and g<200000:
        done=False;n=len(idx)
        for i in range(n):
            g+=1;a,b,c=idx[i-1],idx[i],idx[(i+1)%n];A,B,C=pts[a],pts[b],pts[c]
            if (B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])<=1e-12:continue
            if any(tri_in(A,B,C,pts[q]) for q in idx if pts[q] not in(A,B,C)):continue
            T.append((a,b,c));idx.pop(i);done=True;break
        if not done:idx.pop(min(range(len(idx)),key=lambda i:abs((pts[idx[i]][0]-pts[idx[i-1]][0])*(pts[idx[(i+1)%len(idx)]][1]-pts[idx[i-1]][1])-(pts[idx[i]][1]-pts[idx[i-1]][1])*(pts[idx[(i+1)%len(idx)]][0]-pts[idx[i-1]][0]))))
    if len(idx)==3:T.append(tuple(idx))
    return pts,T
def inset(p,d):
    n=len(p);o=[]
    for i in range(n):
        a,b,c=p[i-1],p[i],p[(i+1)%n];u=(b[0]-a[0],b[1]-a[1]);v=(c[0]-b[0],c[1]-b[1]);lu=math.hypot(*u);lv=math.hypot(*v)
        n1=(-u[1]/lu,u[0]/lu);n2=(-v[1]/lv,v[0]/lv);m=(n1[0]+n2[0],n1[1]+n2[1]);k=1+n1[0]*n2[0]+n1[1]*n2[1];k=max(k,.35)
        o.append((b[0]+m[0]*d/k,b[1]+m[1]*d/k))
    return o
class Mesh:
    def __init__(s):s.v=[];s.n=[];s.uv=[];s.t=[]
    def add(s,p,n,uv):s.v.append(p);s.n.append(n);s.uv.append(uv);return len(s.v)-1
def extrude(mesh,outer,holes,depth,bevel,uvs=1.0,steps=5,z0=0):
    """ccw outer, cw holes. y up."""
    outer=clean(outer);holes=[clean(h) for h in holes]
    if area(outer)<0:outer.reverse()
    holes=[h if area(h)<0 else h[::-1] for h in holes]
    zf=z0+depth/2;zb=z0-depth/2
    pts,T=triangulate(inset(outer,bevel),[inset(h,bevel) for h in holes])
    for z,nz in((zf,1),(zb,-1)):
        ix=[mesh.add((p[0],p[1],z),(0,0,nz),(p[0]*uvs,p[1]*uvs)) for p in pts]
        for a,b,c in T:mesh.t.append((ix[a],ix[b],ix[c]) if nz>0 else (ix[a],ix[c],ix[b]))
    for ring in [outer]+holes:
        n=len(ring);prof=[]
        for k in range(steps+1):
            a=math.pi/2*k/steps;prof.append((bevel*(1-math.sin(a)) if bevel else 0,zf-bevel*(1-math.cos(a)),math.sin(a),math.cos(a)))
        prof+=[(q[0],zb+(zf-q[1]),q[2],-q[3]) for q in prof[::-1]]
        rings=[inset(ring,q[0]) if q[0]>1e-9 else ring for q in prof]
        L=0
        for i in range(n):
            j=(i+1)%n;a,b=ring[i],ring[j];l=math.dist(a,b);nx,ny=(b[1]-a[1])/l,-(b[0]-a[0])/l
            def corner(i0,i1,i2):
                p,q,r=ring[i0],ring[i1],ring[i2];l1,l2=math.dist(p,q),math.dist(q,r);m1=((q[1]-p[1])/l1,-(q[0]-p[0])/l1);m2=((r[1]-q[1])/l2,-(r[0]-q[0])/l2)
                if m1[0]*m2[0]+m1[1]*m2[1]>.8:
                    s=(m1[0]+m2[0],m1[1]+m2[1]);h=math.hypot(*s);return(s[0]/h,s[1]/h)
            na=corner((i-1)%n,i,j) or (nx,ny);nb=corner(i,j,(j+1)%n) or (nx,ny);prev=None
            for k,q in enumerate(prof):
                A,B=rings[k][i],rings[k][j]
                ia=mesh.add((A[0],A[1],q[1]),(na[0]*q[2],na[1]*q[2],q[3]),(L*uvs,q[1]*uvs));ib=mesh.add((B[0],B[1],q[1]),(nb[0]*q[2],nb[1]*q[2],q[3]),((L+l)*uvs,q[1]*uvs))
                if prev:mesh.t+= [(prev[0],ia,ib),(prev[0],ib,prev[1])]
                prev=(ia,ib)
            L+=l
def png(im):b=io.BytesIO();im.save(b,'PNG');return b.getvalue()
def write(path,parts,textures):
    """parts: list of (name, Mesh, material dict). textures: name->PIL image"""
    bv=[];blob=b'';acc=[];names=list(textures)
    def view(d,target=None):
        nonlocal blob
        while len(blob)%4:blob+=b'\0'
        bv.append(dict(buffer=0,byteOffset=len(blob),byteLength=len(d),**({'target':target} if target else {})));blob+=d;return len(bv)-1
    imgs=[dict(bufferView=view(png(textures[n])),mimeType='image/png') for n in names]
    mats=[];meshes=[];nodes=[]
    for nm,m,mt in parts:
        mt=dict(mt);pbr=dict(baseColorFactor=mt.get('color',[1,1,1])+[mt.get('alpha',1)],metallicFactor=mt.get('metal',1),roughnessFactor=mt.get('rough',.3))
        if 'base' in mt:pbr['baseColorTexture']=dict(index=names.index(mt['base']))
        if 'mr' in mt:pbr['metallicRoughnessTexture']=dict(index=names.index(mt['mr']))
        g=dict(name=nm,pbrMetallicRoughness=pbr)
        if 'normal' in mt:g['normalTexture']=dict(index=names.index(mt['normal']),scale=mt.get('nscale',1))
        if 'emit' in mt:g['emissiveFactor']=mt['emit']
        if 'emap' in mt:g['emissiveTexture']=dict(index=names.index(mt['emap']));g['emissiveFactor']=mt.get('emit',[1,1,1])
        if mt.get('alpha',1)<1:g['alphaMode']='BLEND'
        mats.append(g)
        def A(d,ty,ct,fmt,tgt,mm=False):
            flat=[x for r in d for x in r];v=view(struct.pack('<%d%s'%(len(flat),fmt),*flat),tgt);a=dict(bufferView=v,componentType=ct,count=len(d) if ty!='SCALAR' else len(flat),type=ty)
            if mm:a['min']=[min(r[i] for r in d) for i in range(3)];a['max']=[max(r[i] for r in d) for i in range(3)]
            acc.append(a);return len(acc)-1
        p=A(m.v,'VEC3',5126,'f',34962,True);n=A(m.n,'VEC3',5126,'f',34962);u=A(m.uv,'VEC2',5126,'f',34962);t=A(m.t,'SCALAR',5125,'I',34963)
        meshes.append(dict(name=nm,primitives=[dict(attributes=dict(POSITION=p,NORMAL=n,TEXCOORD_0=u),indices=t,material=len(mats)-1)]));nodes.append(dict(name=nm,mesh=len(meshes)-1))
    j=dict(asset=dict(version='2.0',generator='logo-motion'),scene=0,scenes=[dict(nodes=list(range(len(nodes))))],nodes=nodes,meshes=meshes,materials=mats,accessors=acc,bufferViews=bv,buffers=[dict(byteLength=len(blob))])
    if imgs:j['images']=imgs;j['samplers']=[dict(wrapS=10497,wrapT=10497,magFilter=9729,minFilter=9987)];j['textures']=[dict(source=i,sampler=0) for i in range(len(imgs))]
    js=json.dumps(j,separators=(',',':')).encode();js+=b' '*(-len(js)%4);blob+=b'\0'*(-len(blob)%4)
    open(path,'wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(blob))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(blob),0x004E4942)+blob)
# ---- surface textures
def noise(sz,s):return Image.effect_noise(sz,s)
def norm(im):from PIL import ImageOps;return ImageOps.autocontrast(im)
def brushed(n=1024):
    a=norm(noise((n//32,n),90).resize((n,n),Image.BICUBIC));b=norm(noise((n//8,n),90).resize((n,n),Image.BICUBIC));return Image.blend(a,b,.4)
def scratches(n=1024,k=170,seed=4):
    random.seed(seed);im=Image.new('L',(n,n),0);d=ImageDraw.Draw(im)
    for _ in range(k):
        x,y=random.random()*n,random.random()*n;a=random.gauss(.25,.5);l=random.random()**2*n*.45+15;d.line([x,y,x+math.cos(a)*l,y+math.sin(a)*l],fill=random.randint(40,220),width=1)
    return im
def smudge(n=1024):
    a=norm(noise((9,9),100).resize((n,n),Image.BICUBIC));b=norm(noise((40,40),100).resize((n,n),Image.BICUBIC));c=norm(noise((n,n),60));return Image.blend(Image.blend(a,b,.35),c,.12)
def mr(rough,metal=255):z=Image.new('L',rough.size,0);return Image.merge('RGB',(z,rough,Image.new('L',rough.size,metal)))
def normal(h,s=1.0):
    n=h.size[0];dx=ImageChops.subtract(ImageChops.offset(h,-1,0),ImageChops.offset(h,1,0),1/max(s,.01),128);dy=ImageChops.subtract(ImageChops.offset(h,0,1),ImageChops.offset(h,0,-1),1/max(s,.01),128)
    return Image.merge('RGB',(dx,dy,Image.new('L',h.size,255)))
