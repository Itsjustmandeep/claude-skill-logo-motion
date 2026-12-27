"""List or extract raster layers from a PSD as transparent PNGs, without Photoshop.
Usage: python3 psd_layers.py file.psd                    list the layers
       python3 psd_layers.py file.psd OUTPUT 2,5,9       extract layers 2, 5 and 9
8-bit RGB files only. Needs Pillow. The PSD is only read, never changed."""
import struct,sys,os,zlib
if len(sys.argv)<2:sys.exit(__doc__)
want=set(map(int,sys.argv[3].split(','))) if len(sys.argv)>3 else set()
if want:from PIL import Image,ImageChops;os.makedirs(sys.argv[2],exist_ok=True)
d=open(sys.argv[1],'rb');h=d.read(26)
if h[:4]!=b'8BPS' or struct.unpack('>H',h[4:6])[0]!=1:sys.exit('Not a standard PSD file')
if want and struct.unpack('>HH',h[22:26])!=(8,3):sys.exit('Only 8-bit RGB files can be extracted')
u32=lambda:struct.unpack('>I',d.read(4))[0]
d.seek(u32(),1);d.seek(u32(),1);d.read(8);n=abs(struct.unpack('>h',d.read(2))[0]);R=[]
for i in range(1,n+1):
    t,l,b,r,c=struct.unpack('>iiiiH',d.read(18));ch=[struct.unpack('>hI',d.read(6)) for _ in range(c)];d.read(12);x=u32();e=d.tell()+x
    m=u32();mk=d.read(m);mr=struct.unpack('>iiii',mk[:16]) if m>=16 else None;d.seek(u32(),1);k=d.read(1)[0];name=d.read(k).decode('mac_roman');d.seek(e);R.append((t,l,b,r,ch,mr))
    if not want:print(f'{i:3} {r-l}x{b-t}  {name}')
def unpack(b,n):
    o=bytearray();i=0
    while i<len(b) and len(o)<n:
        k=b[i];i+=1
        if k<128:o+=b[i:i+k+1];i+=k+1
        elif k>128:o+=b[i:i+1]*(257-k);i+=1
    return bytes(o[:n]).ljust(n,b'\0')
for i,(t,l,b,r,ch,mr) in enumerate(R,1):
    P={}
    for cid,ln in ch:
        p=d.tell()
        if i in want:
            T,L,B,Q=mr if cid==-2 and mr else (t,l,b,r);w,hh=Q-L,B-T
            if w>0 and hh>0:
                cp=struct.unpack('>H',d.read(2))[0]
                if cp==0:raw=d.read(w*hh)
                elif cp==1:cs=struct.unpack('>%dH'%hh,d.read(2*hh));raw=b''.join(unpack(d.read(k),w) for k in cs)
                elif cp==2:raw=zlib.decompress(d.read(ln-2))
                else:sys.exit(f'Layer {i} uses an unsupported compression')
                P[cid]=(Image.frombytes('L',(w,hh),raw),L,T)
        d.seek(p+ln)
    if i in want and all(c in P for c in(0,1,2)):
        size=(r-l,b-t);a=P[-1][0] if -1 in P else Image.new('L',size,255)
        if -2 in P:m=Image.new('L',size,0);m.paste(P[-2][0],(P[-2][1]-l,P[-2][2]-t));a=ImageChops.multiply(a,m)
        f=os.path.join(sys.argv[2],f'layer_{i:02}.png');Image.merge('RGBA',(P[0][0],P[1][0],P[2][0],a)).save(f);print('saved',f,size)
    elif i in want:print('skipped layer',i,'(no pixels)')
