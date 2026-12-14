from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='stories/2026-12-14-ctrl-ok-tuslari'
os.makedirs(D,exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(20,18,56); CARD=(37,33,92); AC=(190,240,80); PK=(255,122,150); WH=(248,248,255); GR=(176,174,215); LINE=(78,72,150)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(1000,320,520,PK,28),(60,1600,500,AC,22)]:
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
text(540,420,'Listenin sonuna',104,WH,'Black')
text(540,540,'tek hamlede git',104,AC,'Black')

# tuşlar: Ctrl + aşağı ok
def key(x,y,w,h):
    box(x,y+14,w,h,fill=(150,145,205),r=34)
    box(x,y,w,h,fill=WH,r=34)
key(190,650,370,190); text(375,745,'Ctrl',100,BG,'Black')
text(627,745,'+',90,GR,'Bold')
key(695,650,195,190)
d.rectangle(s(778,690,807,760),fill=BG); d.polygon(s(743,748,842,748,792.5,805),fill=BG)

# mini liste: ilk hücreden son dolu hücreye atlama
X,Y,CW,RH=260,910,440,78
rows=['Satış','4.200','3.850','•••','5.300']
for i,v in enumerate(rows):
    y=Y+i*RH; last=i==len(rows)-1
    d.rectangle(s(X,y,X+CW,y+RH),fill=AC if last else CARD,outline=LINE,width=2*S)
    text(X+CW/2,y+RH/2,v,42,BG if last else (WH if i==0 else GR),'ExtraBold' if (last or i==0) else 'SemiBold')
d.rectangle(s(X,Y+RH,X+CW,Y+2*RH),outline=WH,width=5*S)
# atlama oku
ax,y0,y1=775,Y+RH*1.5,Y+RH*4.5
d.line(s(720,y0,ax,y0,ax,y1,748,y1),fill=PK,width=10*S,joint='curve')
d.polygon(s(716,y1,754,y1-24,754,y1+24),fill=PK)

box(90,1348,900,128,fill=CARD,r=30,outline=PK,ow=4)
text(540,1412,'+ Shift = oraya kadar seç',52,WH,'ExtraBold')
text(540,1528,'Boş hücre varsa, ondan önce durur.',36,GR,'SemiBold')
text(540,1582,'Mac: ⌘ + ok tuşu',36,GR,'SemiBold') 

f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1614,76,54,fill=AC,r=14); text(x+38,1641,'MD',29,BG,'ExtraBold')
text(x+94,1641,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(D+'/story.png')
