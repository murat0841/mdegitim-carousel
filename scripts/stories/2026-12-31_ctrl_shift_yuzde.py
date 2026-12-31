from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='stories/2026-12-31-ctrl-shift-yuzde-bicimi'
os.makedirs(D,exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(28,29,33); CARD=(46,48,55); AC=(255,82,82); SK=(255,170,160); WH=(246,246,240); GR=(160,164,172)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(980,320,520,AC,30),(60,1580,500,(120,130,150),22)]:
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
box(540-wd/2,264,wd,60,fill=AC,r=30); text(540,294,'EXCEL İPUCU',30,WH,'ExtraBold')
text(540,420,'Yüzdeye çevir',72,WH,'Black')
text(540,525,'tek tuşla',72,SK,'Black')

# önce / sonra
box(110,650,370,230,fill=CARD,r=26)
text(295,700,'ÖNCE',26,GR,'ExtraBold')
text(295,795,'0,25',72,WH,'Black')
box(600,650,370,230,fill=CARD,r=26,outline=AC,ow=4)
text(785,700,'SONRA',26,SK,'ExtraBold')
text(785,795,'%25',72,AC,'Black')
text(540,765,'→',60,GR,'Bold')

text(540,1000,'Windows kısayolu',32,GR,'SemiBold')
key(210,1050,660,130,'Ctrl + Shift + %',58)
text(540,1285,'Ondalıksız yüzde biçimi uygular.',36,WH,'Bold')
text(540,1350,'Önce hücreleri seç.',38,SK,'ExtraBold')

f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1590,76,54,fill=AC,r=14); text(x+38,1617,'MD',29,WH,'ExtraBold')
text(x+94,1617,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(D+'/story.png')
