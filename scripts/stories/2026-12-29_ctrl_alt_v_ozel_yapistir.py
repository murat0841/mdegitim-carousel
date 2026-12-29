from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='stories/2026-12-29-ctrl-alt-v-ozel-yapistir'
os.makedirs(D,exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(15,20,50); CARD=(28,36,84); AC=(255,176,138); SK=(226,114,84); WH=(246,246,242); GR=(166,174,208); LINE=(60,72,130)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(980,320,520,SK,34),(60,1580,500,AC,22)]:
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
    box(x,y+12,w,h,fill=(5,8,24),r=26); box(x,y,w,h,fill=WH,r=26); text(x+w/2,y+h/2,k,sz,BG,'Black')

f=font(30,'ExtraBold'); wd=d.textlength('EXCEL İPUCU',font=f)/S+56
box(540-wd/2,264,wd,60,fill=AC,r=30); text(540,294,'EXCEL İPUCU',30,BG,'ExtraBold')
text(540,420,'Formül yerine',76,WH,'Black')
text(540,530,'sadece değer yapıştır',70,AC,'Black')

# formül -> değer
x0,y0=130,680
box(x0,y0,330,150,fill=CARD,r=28,outline=LINE)
text(x0+165,y0+52,'=A2*B2',40,GR,'SemiBold'); text(x0+165,y0+106,'formül',30,GR,'Bold')
text(540,y0+75,'→',72,AC,'Black')
box(620,y0,330,150,fill=CARD,r=28,outline=SK)
text(785,y0+52,'42,50',52,WH,'Black'); text(785,y0+106,'sadece değer',30,AC,'Bold')

text(540,1000,'Kopyala, sonra (Windows)',32,GR,'SemiBold')
key(130,1060,230,130,'Ctrl',58); text(385,1125,'+',56,AC,'Black')
key(425,1060,230,130,'Alt',58); text(680,1125,'+',56,AC,'Black'); key(720,1060,230,130,'V',74)
text(540,1320,'Özel Yapıştır açılır.',40,WH,'Bold')
text(540,1400,'V tuşuna bas: yalnızca değerler.',38,SK,'ExtraBold')
text(540,1470,'Sonra Tamam.',38,SK,'ExtraBold')

f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1590,76,54,fill=AC,r=14); text(x+38,1617,'MD',29,BG,'ExtraBold')
text(x+94,1617,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(D+'/story.png')
