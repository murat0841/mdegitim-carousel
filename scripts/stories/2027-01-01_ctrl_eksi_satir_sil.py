from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='stories/2027-01-01-ctrl-eksi-satir-sil'
os.makedirs(D,exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(20,22,27); CARD=(36,39,47); AC=(255,196,61); SK=(255,107,129); WH=(244,246,250); GR=(165,172,184); LINE=(70,76,90)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(980,320,520,AC,30),(60,1580,500,SK,24)]:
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
text(540,420,'Satırı silmek için',88,WH,'Black')
text(540,535,'sağ tık yok',88,AC,'Black')

# mini tablo
rows=[('Kalem','24'),('Defter','18'),('Silgi','7'),('Cetvel','11')]
x0=180; tw=720; rh=68; y0=655
for i,(a,b) in enumerate(rows):
    hl=(i==2); y=y0+i*rh
    box(x0,y,tw,rh-6,fill=(SK if hl else CARD),r=14)
    text(x0+40,y+(rh-6)/2,a,36,BG if hl else WH,'ExtraBold' if hl else 'Bold','lm')
    text(x0+tw-40,y+(rh-6)/2,b,36,BG if hl else GR,'ExtraBold' if hl else 'Bold','rm')

text(540,980,'Windows kısayolları',32,GR,'SemiBold')
def keyrow(yk,parts,lab,col):
    widths=[w for _,w in parts]; gap=50
    total=sum(widths)+gap*(len(parts)-1); x=540-total/2
    for n,(k,w) in enumerate(parts):
        if n: text(x-gap/2,yk+60,'+',50,GR,'Bold')
        key(x,yk,w,120,k,56); x+=w+gap
    text(540,yk+175,lab,38,col,'ExtraBold')
keyrow(1030,[('Shift',250),('Boşluk',310)],'1. Satırı seç',SK)
keyrow(1245,[('Ctrl',230),('-',150)],'2. Satırı sil',AC)
text(540,1500,'Eklemek için: Ctrl + Shift + +',36,WH,'Bold')

f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1590,76,54,fill=AC,r=14); text(x+38,1617,'MD',29,BG,'ExtraBold')
text(x+94,1617,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(D+'/story.png')
