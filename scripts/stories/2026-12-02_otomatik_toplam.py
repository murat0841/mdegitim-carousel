from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
os.makedirs('stories/2026-12-02-otomatik-toplam',exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
OUT='stories/2026-12-02-otomatik-toplam/story.png'
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(5,26,32); CARD=(11,44,54); EM=(255,112,99); GO=(120,214,214); WH=(246,250,250); GR=(150,180,186); LINE=(30,84,96)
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
text(540,455,'Toplamı',124,WH,'Black')
text(540,590,'tek tuşta!',124,EM,'Black')

X,Y,RH=90,650,92
box(X,Y,900,RH*4,r=24)
d.rounded_rectangle(s(X,Y+RH*3,X+900,Y+RH*4),24*S,fill=(120,50,44))
d.rectangle(s(X,Y+RH*3,X+900,Y+RH*3+30),fill=(120,50,44))
for i in range(1,3): d.line(s(X,Y+RH*i,X+900,Y+RH*i),fill=LINE,width=2*S)
d.line(s(X+520,Y,X+520,Y+RH*4),fill=LINE,width=2*S)
d.line(s(X,Y+RH*3,X+900,Y+RH*3),fill=EM,width=7*S)
for r,(a,b) in enumerate([('Klavye','750'),('Monitör','4.200'),('Fare','320'),('Toplam','5.270')]):
    cy=Y+RH*r+RH/2; last=r==3
    text(X+40,cy,a,42,WH,'ExtraBold' if last else 'Medium','lm')
    text(X+860,cy,b,42,EM if last else WH,'Black' if last else 'Medium','rm')

text(540,1066,'Toplam hücresini seç, sonra:',40,GR,'SemiBold')
box(110,1110,860,150,fill=CARD,r=30,outline=EM,ow=4)
text(540,1186,'Alt  +  =',88,EM,'Black','mm')
text(540,1340,'Mac’te: ⌘ + Shift + T',46,WH,'SemiBold')
text(540,1420,'Enter’a bas, =TOPLA(…) hazır.',40,GO,'SemiBold')
f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1606,76,56,fill=EM,r=14); text(x+38,1634,'MD',29,BG,'ExtraBold','mm')
text(x+94,1634,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(OUT)
