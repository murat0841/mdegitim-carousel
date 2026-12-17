from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='stories/2026-12-17-ctrl-d-ustteki-hucre'
os.makedirs(D,exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(8,40,44); CARD=(17,62,68); CELL=(27,82,88); AC=(255,190,70); CO=(120,205,255); WH=(248,252,250); GR=(170,207,205); LINE=(58,118,122)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(1000,300,520,CO,24),(60,1600,500,AC,24)]:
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
text(540,420,'Üstteki hücreyi',96,WH,'Black')
text(540,540,'kısayolla kopyala',96,AC,'Black')

# Tuşlar
for x,w,k in [(170,330,'Ctrl'),(670,240,'D')]:
    box(x,660+14,w,210,fill=(2,20,23),r=38)
    box(x,660,w,210,fill=WH,r=38)
    text(x+w/2,765,k,120,BG,'Black')
text(585,765,'+',100,GR,'Bold')
text(540,930,'Windows kısayolu',34,GR,'SemiBold')

# Önce / sonra
def column(x,title,second,hi):
    text(x+170,1035,title,34,AC if hi else GR,'ExtraBold')
    for i,v in enumerate(['İzmir',second]):
        y=1075+i*115
        d.rectangle(s(x,y,x+340,y+115),fill=CELL,outline=LINE,width=2*S)
        if v: text(x+170,y+57,v,58,AC if (hi and i) else WH,'Bold')
    d.rectangle(s(x,1190,x+340,1305),outline=AC,width=7*S)
column(100,'ÖNCE','',False)
column(640,'SONRA','İzmir',True)
text(540,1192,'→',80,AC,'Bold')

text(540,1390,'Alttaki hücreyi seç, bas.',56,WH,'Bold')
text(540,1475,'Formül de kopyalanır, göreli başvurular kayar.',38,GR,'SemiBold')

f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1570,76,54,fill=AC,r=14); text(x+38,1597,'MD',29,BG,'ExtraBold')
text(x+94,1597,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(D+'/story.png')
