from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='stories/2026-12-11-bicim-boyacisi'
os.makedirs(D,exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(8,30,44); CARD=(17,52,72); AC=(255,160,64); CY=(110,214,255); WH=(246,251,255); GR=(160,190,208); LINE=(56,100,124)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(980,330,520,CY,32),(60,1580,480,AC,30)]:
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
box(540-wd/2,262,wd,60,fill=AC,r=30); text(540,292,'EXCEL İPUCU',30,BG,'ExtraBold','mm')
text(540,440,'Aynı biçimi',104,WH,'Black')
text(540,558,'tekrar tekrar',104,WH,'Black')
text(540,676,'kopyala',104,AC,'Black')

# mini tablo: kaynak hücre ve boyanan hedefler
X,Y,CW,CH=105,750,290,100
def cell(c,r,value,painted):
    x,y=X+c*CW,Y+r*CH
    d.rectangle(s(x,y,x+CW,y+CH),fill=AC if painted else CARD,outline=LINE,width=2*S)
    text(x+CW/2,y+CH/2,value,44,BG if painted else GR,'ExtraBold' if painted else 'SemiBold','mm')
data=[['Ocak','Şubat','Mart'],['4.200','3.850','5.100'],['Nisan','Mayıs','Haziran'],['4.700','5.300','4.950']]
for r,row in enumerate(data):
    for c,v in enumerate(row):
        cell(c,r,v,r in (0,2))
d.rectangle(s(X,Y,X+CW,Y+CH),outline=WH,width=7*S)

# adımlar
def step(y,n,main,col=WH,h=112):
    box(90,y,900,h,fill=CARD,r=28)
    d.ellipse(s(118,y+h/2-32,182,y+h/2+32),fill=CY)
    text(150,y+h/2,str(n),36,BG,'ExtraBold','mm')
    text(214,y+h/2,main,42,col,'Bold','lm')
step(1190,1,'Biçimli hücreyi seç')
box(90,1318,900,150,fill=CARD,r=28,outline=AC,ow=5)
d.ellipse(s(118,1361,182,1425),fill=AC); text(150,1393,'2',36,BG,'ExtraBold','mm')
text(214,1366,'Giriş > Biçim Boyacısı',40,GR,'SemiBold','lm')
text(214,1424,'ÇİFT TIKLA',56,AC,'Black','lm')
step(1484,3,'Hücreleri boya, bitince Esc')

f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1610,76,56,fill=AC,r=14); text(x+38,1638,'MD',29,BG,'ExtraBold','mm')
text(x+94,1638,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(D+'/story.png')
