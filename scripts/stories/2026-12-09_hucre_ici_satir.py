from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='stories/2026-12-09-hucre-ici-satir'
os.makedirs(D,exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
OUT=D+'/story.png'
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(14,20,56); CARD=(26,36,88); EM=(240,180,56); GO=(190,196,240); WH=(246,247,255); GR=(150,160,210); LINE=(60,74,140)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(950,330,520,EM,40),(60,1600,460,(90,110,255),50)]:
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
text(540,455,'Hücre içinde',116,WH,'Black')
text(540,585,'yeni satır',116,EM,'Black')

# mini cell
X,Y,Wc,Hc=140,680,800,300
box(X,Y,Wc,Hc,r=24,fill=CARD)
d.rounded_rectangle(s(X,Y,X+Wc,Y+Hc),24*S,outline=EM,width=6*S)
text(X+50,Y+105,'Ali Yılmaz',64,WH,'Bold','lm')
text(X+50,Y+215,'Ankara',64,WH,'Bold','lm')
d.line(s(X+50,Y+148,X+Wc-50,Y+148),fill=LINE,width=2*S)
tw=d.textlength('Ankara',font=font(64,'Bold'))/S
d.rectangle(s(X+50+tw+10,Y+180,X+50+tw+16,Y+250),fill=EM)

text(540,1090,'Enter hücreyi bitirir.',44,GO,'SemiBold')
text(540,1150,'Aynı hücrede alt satıra geçmek için:',44,WH,'SemiBold')
box(110,1210,860,160,fill=CARD,r=30,outline=EM,ow=4)
text(540,1290,'ALT + ENTER',88,EM,'Black','mm')
text(540,1450,'Windows kısayolu',40,GO,'SemiBold')
text(540,1510,'Satır kaydırma kendiliğinden açılır.',34,GR,'SemiBold')

f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1606,76,56,fill=EM,r=14); text(x+38,1634,'MD',29,BG,'ExtraBold','mm')
text(x+94,1634,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(OUT)
