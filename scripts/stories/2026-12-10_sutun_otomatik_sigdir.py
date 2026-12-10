from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='stories/2026-12-10-sutun-otomatik-sigdir'
os.makedirs(D,exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(34,12,40); CARD=(60,26,68); EM=(94,234,170); AC=(255,122,158); WH=(255,248,252); GR=(204,170,210); LINE=(112,66,122); HEAD=(84,42,94)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(960,340,520,AC,38),(60,1580,460,EM,28)]:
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
box(540-wd/2,262,wd,60,fill=EM,r=30); text(540,292,'EXCEL İPUCU',30,BG,'ExtraBold','mm')
text(540,468,'#####',140,AC,'Black')
text(540,585,'mi görünüyor?',96,WH,'Black')

# mini sheet: dar sütun ve geniş sütun
def sheet(y,x,wb,value,col,label,lcol):
    text(x,y-22,label,34,lcol,'ExtraBold','ls')
    d.rectangle(s(x,y,x+wb,y+76),fill=HEAD,outline=LINE,width=2*S)
    text(x+wb/2,y+38,'B',40,WH,'Bold','mm')
    d.rectangle(s(x,y+76,x+wb,y+196),fill=CARD,outline=col,width=5*S)
    text(x+wb/2,y+136,value,56,col,'Bold','mm')

sheet(690,280,240,'#####',AC,'ÖNCE',AC)
# sağ kenarlık vurgusu + çift tıklama işareti
bx=520
d.line(s(bx,690,bx,766),fill=EM,width=9*S)
for r in (24,44):
    d.ellipse(s(bx-r,728-r,bx+r,728+r),outline=EM,width=4*S)
d.polygon([tuple(s(*p)) for p in [(bx,728),(bx,790),(bx+16,775),(bx+29,803),(bx+43,797),(bx+30,769),(bx+52,768)]],fill=WH,outline=BG,width=2*S)
text(610,728,'çift tıkla',48,EM,'ExtraBold','lm')
sheet(962,280,520,'1.250.000 ₺',EM,'SONRA',EM)

box(100,1220,880,222,fill=CARD,r=34,outline=EM,ow=4)
text(540,1295,'Sütun başlığının',52,WH,'Bold','mm')
text(540,1375,'SAĞ ÇİZGİSİNE çift tıkla',60,EM,'Black','mm')
text(540,1508,'Birden çok sütun seçiliyse',38,GR,'SemiBold')
text(540,1560,'hepsi birden sığar.',38,GR,'SemiBold')

f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1606,76,56,fill=EM,r=14); text(x+38,1634,'MD',29,BG,'ExtraBold','mm')
text(x+94,1634,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(D+'/story.png')
