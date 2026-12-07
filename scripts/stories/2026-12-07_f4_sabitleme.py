from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
os.makedirs('stories/2026-12-07-f4-sabitleme',exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
OUT='stories/2026-12-07-f4-sabitleme/story.png'
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(16,20,54); CARD=(30,36,86); EM=(255,160,120); GO=(255,214,170); WH=(246,246,252); GR=(160,168,214); LINE=(64,74,140)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(950,330,520,EM,50),(60,1600,460,GO,28)]:
    m=Image.new('L',(W//4,H//4),0); ImageDraw.Draw(m).ellipse([(x-r*.6)/4,(y-r*.6)/4,(x+r*.6)/4,(y+r*.6)/4],fill=a)
    m=m.filter(ImageFilter.GaussianBlur(r/9)).resize(im.size,Image.BICUBIC)
    im.paste(Image.new('RGB',im.size,col),(0,0),m)
d=ImageDraw.Draw(im)
def text(x,y,t,sz,col=WH,w='Bold',a='ms'):
    f=font(sz,w); l,tp,r,b=d.textbbox(s(x,y),t,font=f,anchor=a)
    assert l>=60*S and r<=(W-60)*S and tp>=TOP*S and b<=BOT*S,(t,l/S,tp/S,r/S,b/S)
    d.text(s(x,y),t,font=f,fill=col,anchor=a)
def box(x,y,w,h,fill=CARD,r=30,outline=None,ow=3):
    d.rounded_rectangle(s(x,y,x+w,y+h),r*S,fill=fill,outline=outline,width=ow*S)
f=font(30,'ExtraBold'); wd=d.textlength('EXCEL İPUCU',font=f)/S+56
box(540-wd/2,262,wd,60,fill=GO,r=30); text(540,292,'EXCEL İPUCU',30,BG,'ExtraBold','mm')
text(540,455,'$ işaretini',116,WH,'Black')
text(540,590,'elle yazma!',112,EM,'Black')
# before / after formulas
box(90,660,900,150,r=28)
text(130,716,'Önce',34,GR,'SemiBold','lm'); text(540,760,'=B2*C1',70,WH,'ExtraBold','mm')
text(540,860,'↓',64,EM,'Black','mm')
box(90,905,900,150,r=28,outline=EM,ow=4)
text(130,961,'Sonra',34,GR,'SemiBold','lm'); text(540,1005,'=B2*$C$1',70,EM,'ExtraBold','mm')
text(540,1150,'Hücre adresine tıkla,',46,WH,'SemiBold')
text(540,1210,'sonra bas:',46,WH,'SemiBold')
box(90,1245,900,160,fill=CARD,r=30,outline=EM,ow=4)
text(540,1326,'F4',110,EM,'Black','mm')
text(540,1475,'Mac’te: ⌘ + T',48,WH,'SemiBold')
text(540,1540,'Her basışta: $C$1 → C$1 → $C1 → C1',32,GO,'SemiBold')
f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1590,76,56,fill=EM,r=14); text(x+38,1618,'MD',29,BG,'ExtraBold','mm')
text(x+94,1618,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(OUT)
