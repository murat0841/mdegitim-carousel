from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
os.makedirs('stories/2026-12-01-ust-satiri-dondur',exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
OUT='stories/2026-12-01-ust-satiri-dondur/story.png'
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(6,12,28); CARD=(13,24,50); EM=(255,138,61); GO=(122,196,255); WH=(246,248,252); GR=(164,176,200); LINE=(44,70,128)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(950,330,520,EM,60),(60,1600,460,GO,30)]:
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

# başlık
f=font(30,'ExtraBold'); wd=d.textlength('EXCEL İPUCU',font=f)/S+56
box(540-wd/2,262,wd,60,fill=GO,r=30); text(540,292,'EXCEL İPUCU',30,BG,'ExtraBold','mm')
text(540,455,'Başlıklar',124,WH,'Black')
text(540,590,'kaybolmasın!',124,EM,'Black')

# mini tablo: 1. satır sabit, aşağısı 48. satıra kaymış
X,Y,RH,NW=90,650,92,110
C=[X,X+NW,X+NW+420,X+900]
box(X,Y,900,RH*4,r=24)
d.rounded_rectangle(s(X,Y,X+900,Y+RH),24*S,fill=(120,60,28))
d.rectangle(s(X,Y+RH-30,X+900,Y+RH),fill=(120,60,28))
for i in range(2,4): d.line(s(X,Y+RH*i,X+900,Y+RH*i),fill=LINE,width=2*S)
for x in C[1:3]: d.line(s(x,Y,x,Y+RH*4),fill=LINE,width=2*S)
d.line(s(X,Y+RH,X+900,Y+RH),fill=EM,width=7*S)
mid=lambda i:(C[i]+C[i+1])/2
for r,(n,a,b) in enumerate([('1','Ürün','Tutar'),('48','Klavye','750'),('49','Monitör','4.200'),('50','Fare','320')]):
    cy=Y+RH*r+RH/2; head=r==0
    text(X+NW/2,cy,n,36,WH if head else GR,'Bold','mm')
    for i,t in enumerate([a,b]): text(mid(i+1),cy,t,42,WH,'ExtraBold' if head else 'Medium','mm')

# adımlar: numaralı menü yolu
for i,t in enumerate(['Görünüm','Bölmeleri Dondur','Üst Satırı Dondur']):
    cy=1098+i*104; last=i==2
    d.ellipse(s(150,cy-34,218,cy+34),fill=EM if last else LINE)
    text(184,cy,str(i+1),36,BG if last else WH,'Black','mm')
    text(250,cy,t,62 if last else 54,EM if last else WH,'Black' if last else 'ExtraBold','lm')
text(540,1440,'Önce sayfayı en üste kaydır.',44,WH,'SemiBold')
text(540,1522,'Mac’te: Görünüm > Üst Satırı Dondur',36,GO,'SemiBold')
# imza
f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1606,76,56,fill=EM,r=14); text(x+38,1634,'MD',29,BG,'ExtraBold','mm')
text(x+94,1634,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(OUT)
