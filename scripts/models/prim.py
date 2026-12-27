from glb import *
from PIL import ImageFont
def merge(*ms):
    o=Mesh()
    for m in ms:
        b=len(o.v);o.v+=m.v;o.n+=m.n;o.uv+=m.uv;o.t+=[(a+b,c+b,d+b) for a,c,d in m.t]
    return o
def xf(m,rx=0,ry=0,rz=0,t=(0,0,0),s=1):
    o=Mesh();s=s if isinstance(s,tuple) else (s,s,s);a,b,c=map(math.radians,(rx,ry,rz))
    def R(p):
        x,y,z=p;y,z=y*math.cos(a)-z*math.sin(a),y*math.sin(a)+z*math.cos(a);x,z=x*math.cos(b)+z*math.sin(b),-x*math.sin(b)+z*math.cos(b);return(x*math.cos(c)-y*math.sin(c),x*math.sin(c)+y*math.cos(c),z)
    for p,n in zip(m.v,m.n):
        q=R((p[0]*s[0],p[1]*s[1],p[2]*s[2]));k=R((n[0]/s[0],n[1]/s[1],n[2]/s[2]));l=math.sqrt(sum(i*i for i in k)) or 1;o.v.append(tuple(q[i]+t[i] for i in range(3)));o.n.append(tuple(i/l for i in k))
    o.uv=list(m.uv);o.t=list(m.t);return o
def ext(outer,holes=(),d=.4,b=.08,st=8):m=Mesh();extrude(m,outer,list(holes),d,b,uvs=.5,steps=st);return m
def rrect(w,h,r,n=10):
    r=min(r,w/2-1e-4,h/2-1e-4);o=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1):a=math.radians(a0+90*i/n);o.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return o
def box(w,h,d,r=.1,b=.06):return ext(rrect(w,h,r),d=d,b=min(b,d/2-.001))
def circ(r,n=72,cx=0,cy=0):return[(cx+r*math.cos(6.28318*i/n),cy+r*math.sin(6.28318*i/n)) for i in range(n)]
def lathe(prof,n=72):
    """profile (r,y) top to bottom, axis y; corners sharper than 35deg stay crisp"""
    m=Mesh();N=[]
    for (r0,y0),(r1,y1) in zip(prof,prof[1:]):l=math.hypot(r1-r0,y1-y0) or 1;N.append(((y0-y1)/l,(r1-r0)/l))
    for k in range(len(N)):
        def nn(j):
            if 0<=j<len(N) and N[j][0]*N[k][0]+N[j][1]*N[k][1]>.8:s=(N[j][0]+N[k][0],N[j][1]+N[k][1]);h=math.hypot(*s);return(s[0]/h,s[1]/h)
            return N[k]
        A,B=nn(k-1),nn(k+1);rows=[]
        for i in range(n+1):
            a=6.283185*i/n;c,s=math.cos(a),math.sin(a);e=[]
            for (r,y),q,v in((prof[k],A,k/len(N)),(prof[k+1],B,(k+1)/len(N))):e.append(m.add((r*c,y,r*s),(q[0]*c,q[1],q[0]*s),(i/n*2,v)))
            rows.append(e)
        for i in range(n):
            a,b=rows[i];c,d=rows[i+1];m.t+=[(a,c,b),(b,c,d)]
    return m
def sphere(r,n=64,uv=False):return lathe([(r*math.sin(math.pi*i/40),r*math.cos(math.pi*i/40)) for i in range(41)],n)
def torus(R,r,a0=0,a1=360,n=96,k=24):
    m=Mesh();q=[]
    for i in range(n+1):
        a=math.radians(a0+(a1-a0)*i/n);w=[]
        for j in range(k+1):b=6.283185*j/k;c=math.cos(b);w.append(m.add(((R+r*c)*math.cos(a),(R+r*c)*math.sin(a),r*math.sin(b)),(c*math.cos(a),c*math.sin(a),math.sin(b)),(i/n*4,j/k)))
        q.append(w)
    for i in range(n):
        for j in range(k):a,b,c,d=q[i][j],q[i+1][j],q[i+1][j+1],q[i][j+1];m.t+=[(a,b,c),(a,c,d)]
    return m
def tube(P,r,k=14):
    """tube along 3d points with round caps"""
    m=Mesh();q=[]
    for i,p in enumerate(P):
        a=P[max(i-1,0)];b=P[min(i+1,len(P)-1)];t=[b[j]-a[j] for j in range(3)];l=math.sqrt(sum(x*x for x in t));t=[x/l for x in t];u=(0,0,1) if abs(t[2])<.9 else (1,0,0);x=[t[1]*u[2]-t[2]*u[1],t[2]*u[0]-t[0]*u[2],t[0]*u[1]-t[1]*u[0]];l=math.sqrt(sum(v*v for v in x));x=[v/l for v in x];y=[t[1]*x[2]-t[2]*x[1],t[2]*x[0]-t[0]*x[2],t[0]*x[1]-t[1]*x[0]];w=[]
        for j in range(k+1):b=6.283185*j/k;n=[x[c]*math.cos(b)+y[c]*math.sin(b) for c in range(3)];w.append(m.add(tuple(p[c]+n[c]*r for c in range(3)),tuple(n),(i*.1,j/k)))
        q.append(w)
    for i in range(len(P)-1):
        for j in range(k):a,b,c,d=q[i][j],q[i][j+1],q[i+1][j+1],q[i+1][j];m.t+=[(a,b,c),(a,c,d)]
    return merge(m,xf(sphere(r,20),t=P[0]),xf(sphere(r,20),t=P[-1]))
def quad(w,h,z=0,r=0):
    """textured face, uv 0..1, facing +z"""
    m=Mesh();pts,T=triangulate(rrect(w,h,max(r,.001)),[]);ix=[m.add((x,y,z),(0,0,1),(x/w+.5,.5-y/h)) for x,y in pts];m.t=[(ix[a],ix[b],ix[c]) for a,b,c in T];return m
def star(R,w):
    o=[]
    for k in range(8):
        a=math.pi/4*k;c,s=math.cos(a),math.sin(a);i=w/math.tan(math.pi/8)
        o+= [(c*R+s*w,s*R-c*w),(c*R-s*w,s*R+c*w)];b=a+math.pi/8;q=w/math.sin(math.pi/8);o.append((math.cos(b)*q,math.sin(b)*q))
    return o
def bez(p,n=22):
    o=[]
    for a,b,c,d in p:
        for i in range(n):t=i/n;u=1-t;o.append(tuple(u**3*a[j]+3*u*u*t*b[j]+3*u*t*t*c[j]+t**3*d[j] for j in(0,1)))
    return o
heart=lambda s=1:[(x*s/50,-(y+4)*s/50) for x,y in bez([((0,46),(-20,26),(-58,6),(-56,-24)),((-56,-24),(-54,-50),(-16,-56),(0,-26)),((0,-26),(16,-56),(54,-50),(56,-24)),((56,-24),(58,6),(20,26),(0,46))])]
# materials: glossy like product renders
BLUE=dict(color=[.02,.16,.92],metal=.15,rough=.16);DEEP=dict(color=[.01,.045,.28],metal=.25,rough=.2);SKY=dict(color=[.22,.5,1],metal=.1,rough=.18);WHITE=dict(color=[.88,.92,1],metal=0,rough=.2);CHROME=dict(color=[.78,.85,1],metal=1,rough=.1);BLACK=dict(color=[.012,.016,.035],metal=.3,rough=.12);GLASS=dict(color=[.06,.3,1],metal=.35,rough=.05)
