"""Make a soft-box environment image that gives metal and glass believable reflections.
Usage: python3 studio_lights.py out.png [r,g,b accent]   (needs Pillow)"""
import sys
from PIL import Image,ImageDraw,ImageFilter
if len(sys.argv)<2:sys.exit(__doc__)
c=tuple(int(x) for x in sys.argv[2].split(',')) if len(sys.argv)>2 else (45,105,255)
W,H=2048,1024;im=Image.new('RGB',(W,H),(3,6,16));d=ImageDraw.Draw(im)
def b(x,y,w,h,f):d.rounded_rectangle([x-w/2,y-h/2,x+w/2,y+h/2],20,fill=f)
pale=tuple((255*3+v)//4 for v in c);dark=tuple(v//3 for v in c)
b(1024,170,1300,120,pale);b(620,470,110,560,(255,255,255));b(1440,430,240,620,c);b(250,500,240,620,c);b(1830,420,160,560,pale);b(1024,860,1500,90,dark)
im.filter(ImageFilter.GaussianBlur(22)).save(sys.argv[1]);print('saved',sys.argv[1])
