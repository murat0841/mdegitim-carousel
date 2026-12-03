from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
os.makedirs('stories/2026-12-03-filtre-kisayolu',exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
OUT='stories/2026-12-03-filtre-kisayolu/story.png'
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(24,10,40); CARD=(45,22,70); EM=(255,92,190); GO=(255,214,102); WH=(251,247,255); GR=(188,166,208); LINE=(86,52,120)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(950,330,520,EM,50),(60,1600,460,GO,30)]:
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
text(540,455,'Filtreyi',124,WH,'Black')
text(540,590,'tek tuşla aç!',116,EM,'Black')

X,Y,RH=90,650,92
box(X,Y,900,RH*4,r=24)
d.rounded_rectangle(s(X,Y,X+900,Y+RH),24*S,fill=(92,38,112))
d.rectangle(s(X,Y+RH-30,X+900,Y+RH),fill=(92,38,112))
for i in range(2,4): d.line(s(X,Y+RH*i,X+900,Y+RH*i),fill=LINE,width=2*S)
d.line(s(X,Y+RH,X+900,Y+RH),fill=EM,width=6*S)
d.line(s(X+450,Y,X+450,Y+RH*4),fill=LINE,width=2*S)
for r,(a,b) in enumerate([('Ürün','Şehir'),('Klavye','İzmir'),('Monitör','Ankara'),('Fare','İstanbul')]):
    cy=Y+RH*r+RH/2; h=r==0
    for cx,t in [(X+40,a),(X+490,b)]:
        text(cx,cy,t,42,WH,'ExtraBold' if h else 'Medium','lm')
    if h:
        for bx in (X+360,X+810):
            box(bx,cy-27,56,54,fill=GO,r=10)
            d.polygon([tuple(s(bx+15,cy-7)),tuple(s(bx+41,cy-7)),tuple(s(bx+28,cy+11))],fill=BG)

text(540,1084,'Tablonda bir hücreye tıkla, sonra:',40,GR,'SemiBold')
box(90,1130,900,150,fill=CARD,r=30,outline=EM,ow=4)
text(540,1206,'Ctrl + Shift + L',86,EM,'Black','mm')
text(540,1356,'Mac’te: ⌘ + Shift + F',46,WH,'SemiBold')
text(540,1432,'Tekrar bas, filtre kapansın.',40,GO,'SemiBold')
text(540,1498,'Menüden: Veri > Filtre',34,GR,'Medium')
f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1556,76,56,fill=EM,r=14); text(x+38,1584,'MD',29,BG,'ExtraBold','mm')
text(x+94,1584,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(OUT)
