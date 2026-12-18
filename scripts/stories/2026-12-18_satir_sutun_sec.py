from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='stories/2026-12-18-satir-sutun-sec'
os.makedirs(D,exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(26,14,58); CARD=(44,26,92); CELL=(52,34,104); AC=(196,242,70); PK=(255,120,205); WH=(250,248,255); GR=(188,176,222); LINE=(96,72,160)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(1000,300,520,PK,26),(60,1600,500,AC,18)]:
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
    box(x,y+12,w,h,fill=(12,6,30),r=30); box(x,y,w,h,fill=WH,r=30); text(x+w/2,y+h/2,k,sz,BG,'Black')

f=font(30,'ExtraBold'); wd=d.textlength('EXCEL İPUCU',font=f)/S+56
box(540-wd/2,264,wd,60,fill=AC,r=30); text(540,294,'EXCEL İPUCU',30,BG,'ExtraBold')
text(540,420,'Satırı veya sütunu',88,WH,'Black')
text(540,535,'tek tuşla seç',96,AC,'Black')

# Mini tablo
cx,cy,cw,ch=290,650,125,80
for r in range(4):
    for c in range(4):
        x,y=cx+c*cw,cy+r*ch
        col=CELL
        if r==1: col=(120,60,150)
        if c==2: col=(120,60,150)
        if r==1 and c==2: col=(160,90,170)
        d.rectangle(s(x,y,x+cw,y+ch),fill=col,outline=LINE,width=2*S)
d.rectangle(s(cx,cy+ch,cx+4*cw,cy+2*ch),outline=PK,width=6*S)
d.rectangle(s(cx+2*cw,cy,cx+3*cw,cy+4*ch),outline=AC,width=6*S)

# Tuş satırları
text(540,1025,'Windows kısayolları',32,GR,'SemiBold')
rows=[(PK,'Shift',230,'Boşluk',330,'Satırı seçer',1085),(AC,'Ctrl',200,'Boşluk',330,'Sütunu seçer',1315)]
for col,k1,w1,k2,w2,lab,y in rows:
    tot=w1+60+w2; x=540-tot/2
    key(x,y,w1,130,k1,64); text(x+w1+30,y+65,'+',60,GR,'Bold'); key(x+w1+60,y,w2,130,k2,64)
    text(540,y+178,lab,40,col,'ExtraBold')
text(540,1560,'Önce bir hücreye tıkla.',42,WH,'Bold')

f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1612,76,54,fill=AC,r=14); text(x+38,1639,'MD',29,BG,'ExtraBold')
text(x+94,1639,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(D+'/story.png')
