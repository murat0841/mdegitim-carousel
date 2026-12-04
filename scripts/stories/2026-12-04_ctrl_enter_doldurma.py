from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
os.makedirs('stories/2026-12-04-ctrl-enter-doldurma',exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
OUT='stories/2026-12-04-ctrl-enter-doldurma/story.png'
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(8,30,22); CARD=(18,52,38); EM=(255,150,110); GO=(244,232,200); WH=(250,248,238); GR=(160,194,175); LINE=(52,102,78)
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
text(540,455,'Tek yaz,',124,WH,'Black')
text(540,590,'hepsi dolsun!',112,EM,'Black')
X,Y,RH=90,650,92
box(X,Y,900,RH*4,r=24)
d.rectangle(s(X+450,Y+RH,X+900,Y+RH*4),fill=(34,86,64))
for i in range(1,4): d.line(s(X,Y+RH*i,X+900,Y+RH*i),fill=LINE,width=2*S)
d.line(s(X+450,Y,X+450,Y+RH*4),fill=LINE,width=2*S)
for r,(a,b) in enumerate([('Ad','Durum'),('Ayşe','Onaylandı'),('Mehmet','Onaylandı'),('Zeynep','Onaylandı')]):
    cy=Y+RH*r+RH/2; w='ExtraBold' if r==0 else 'Medium'
    text(X+40,cy,a,42,WH,w,'lm'); text(X+490,cy,b,42,WH,w,'lm')
d.rectangle(s(X+450,Y+RH,X+900,Y+RH*4),outline=EM,width=6*S)
text(540,1082,'1. Hücreleri seç',44,WH,'SemiBold')
text(540,1142,'2. Metni yaz, sonra bas:',44,WH,'SemiBold')
box(90,1180,900,160,fill=CARD,r=30,outline=EM,ow=4)
text(540,1261,'Ctrl + Enter',100,EM,'Black','mm')
text(540,1420,'Mac’te: ⌘ + Return',48,WH,'SemiBold')
text(540,1492,'Formüllerde de çalışır.',40,GO,'SemiBold')
f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1556,76,56,fill=EM,r=14); text(x+38,1584,'MD',29,BG,'ExtraBold','mm')
text(x+94,1584,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(OUT)
