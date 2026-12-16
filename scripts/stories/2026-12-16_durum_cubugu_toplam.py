from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='stories/2026-12-16-durum-cubugu-toplam'
os.makedirs(D,exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(15,22,54); CARD=(29,40,88); AC=(190,240,90); CO=(255,146,196); WH=(248,250,255); GR=(180,190,226); LINE=(70,86,152)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(1000,320,520,CO,26),(60,1600,500,AC,22)]:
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

f=font(30,'ExtraBold'); wd=d.textlength('EXCEL İPUCU',font=f)/S+56
box(540-wd/2,264,wd,60,fill=AC,r=30); text(540,294,'EXCEL İPUCU',30,BG,'ExtraBold')
text(540,420,'Formül yazmadan',96,WH,'Black')
text(540,535,'toplamı gör',120,AC,'Black')
text(540,660,'Sayıları seç, ekranın altına bak.',44,GR,'SemiBold')

# Sayfa taklidi: seçili üç hücre
X,Y=240,730
box(X,Y,600,400,fill=CARD,r=30)
for i,(n,v) in enumerate([('2','1.200'),('3','800'),('4','1.000')]):
    y=Y+40+i*110
    text(X+70,y+55,n,40,GR,'SemiBold')
    d.rectangle(s(X+130,y,X+560,y+110),fill=(62,84,110),outline=LINE,width=2*S)
    text(X+530,y+55,v,60,WH,'Bold','rm')
d.rectangle(s(X+130,Y+40,X+560,Y+370),outline=AC,width=7*S)

# Durum çubuğu (büyütülmüş)
box(80,1190,920,250,fill=CARD,r=34,outline=AC,ow=5)
text(540,1240,'DURUM ÇUBUĞU',32,AC,'ExtraBold')
for cx,lab,val in [(245,'Ortalama','1.000'),(540,'Say','3'),(835,'Toplam','3.000')]:
    text(cx,1310,lab,38,GR,'SemiBold'); text(cx,1382,val,72,WH,'Black')
for x in (392,688): d.line(s(x,1285,x,1415),fill=LINE,width=3*S)

text(540,1500,'Min. ve Maks. için çubuğa sağ tıkla.',38,WH,'SemiBold')
f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1570,76,54,fill=AC,r=14); text(x+38,1597,'MD',29,BG,'ExtraBold')
text(x+94,1597,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(D+'/story.png')
