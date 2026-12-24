from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='stories/2026-12-24-ctrl-home-a1'
os.makedirs(D,exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(24,20,32); CARD=(40,34,54); AC=(255,92,170); SK=(190,255,90); WH=(246,244,250); GR=(172,166,188); LINE=(78,70,100)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(980,320,520,AC,34),(60,1580,500,SK,20)]:
    m=Image.new('L',(W//4,H//4),0); ImageDraw.Draw(m).ellipse([(x-r*.6)/4,(y-r*.6)/4,(x+r*.6)/4,(y+r*.6)/4],fill=a)
    m=m.filter(ImageFilter.GaussianBlur(r/9)).resize(im.size,Image.BICUBIC)
    im.paste(Image.new('RGB',im.size,col),(0,0),m)
d=ImageDraw.Draw(im)
def text(x,y,t,sz,col=WH,w='Bold',a='mm'):
    f=font(sz,w); l,tp,r,b=d.textbbox(s(x,y),t,font=f,anchor=a)
    assert l>=60*S and r<=(W-60)*S and tp>=TOP*S and b<=BOT*S,(t,l/S,tp/S,r/S,b/S)
    d.text(s(x,y),t,font=f,fill=col,anchor=a)
def box(x,y,w,h,fill=CARD,r=30,outline=None,ow=3):
    d.rounded_rectangle(s(x,y,x+w,y+h),r*S,fill=fill,outline=outline,width=ow*S)
def key(x,y,w,h,k,sz):
    box(x,y+12,w,h,fill=(8,8,10),r=26); box(x,y,w,h,fill=WH,r=26); text(x+w/2,y+h/2,k,sz,BG,'Black')

f=font(30,'ExtraBold'); wd=d.textlength('EXCEL İPUCU',font=f)/S+56
box(540-wd/2,264,wd,60,fill=AC,r=30); text(540,294,'EXCEL İPUCU',30,BG,'ExtraBold')
text(540,420,'Tabloda kayboldun mu?',76,WH,'Black')
text(540,530,'Başa tek tuşla dön',76,SK,'Black')

# mini ızgara: A1 vurgulu
gx,gy,cw,ch=183,650,180,64
cols=['A','B','C','D']
for i,c in enumerate(cols):
    box(gx+i*cw,gy,cw-6,ch-6,fill=LINE,r=10); text(gx+i*cw+cw/2-3,gy+ch/2-3,c,30,GR,'Bold')
for r in range(1,4):
    for i in range(4):
        hit=(r==1 and i==0)
        box(gx+i*cw,gy+r*ch,cw-6,ch-6,fill=(AC if hit else CARD),r=10)
        if hit: text(gx+cw/2-3,gy+r*ch+ch/2-3,'A1',32,BG,'Black')

text(540,990,'Windows kısayolu',32,GR,'SemiBold')
key(210,1050,230,120,'Ctrl',56); text(485,1110,'+',50,GR,'Bold'); key(530,1050,250,120,'Home',56)
text(540,1260,'Doğrudan A1 hücresine',40,AC,'ExtraBold')
text(540,1380,'Ctrl + End: son kullanılan hücre',34,GR,'SemiBold')
text(540,1470,'Kaydırmaya gerek yok.',40,WH,'Bold')

f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1590,76,54,fill=AC,r=14); text(x+38,1617,'MD',29,BG,'ExtraBold')
text(x+94,1617,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(D+'/story.png')
