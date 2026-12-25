from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='stories/2026-12-25-f2-hucre-duzenle'
os.makedirs(D,exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(13,34,28); CARD=(24,56,46); AC=(255,232,190); SK=(110,235,170); WH=(246,246,240); GR=(158,186,174); LINE=(48,86,72)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(980,320,520,SK,30),(60,1580,500,AC,22)]:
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
    box(x,y+12,w,h,fill=(4,10,8),r=26); box(x,y,w,h,fill=WH,r=26); text(x+w/2,y+h/2,k,sz,BG,'Black')

f=font(30,'ExtraBold'); wd=d.textlength('EXCEL İPUCU',font=f)/S+56
box(540-wd/2,264,wd,60,fill=SK,r=30); text(540,294,'EXCEL İPUCU',30,BG,'ExtraBold')
text(540,420,'Çift tıklamadan',76,WH,'Black')
text(540,530,'hücreyi düzenle',76,AC,'Black')

# düzenleme modundaki hücre
box(130,670,820,120,fill=CARD,r=22,outline=SK,ow=5)
text(170,730,'=TOPLA(B2:B9)',48,WH,'Bold','lm')
d.rectangle(s(548,700,553,760),fill=SK)

text(540,900,'Windows kısayolu',32,GR,'SemiBold')
key(390,960,300,130,'F2',70)
text(540,1190,'İmleç yazının sonunda başlar',40,SK,'ExtraBold')
text(540,1300,'Formülde kullanılan hücreler',34,GR,'SemiBold')
text(540,1350,'renkli çerçeveyle görünür.',34,GR,'SemiBold')
text(540,1470,'Bitirmek için Enter.',40,WH,'Bold')

f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1590,76,54,fill=SK,r=14); text(x+38,1617,'MD',29,BG,'ExtraBold')
text(x+94,1617,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(D+'/story.png')
