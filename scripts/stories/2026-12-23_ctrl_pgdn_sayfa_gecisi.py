from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='stories/2026-12-23-ctrl-pagedown-sayfa-gecisi'
os.makedirs(D,exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(22,24,29); CARD=(36,39,47); AC=(255,96,56); SK=(124,200,255); WH=(244,246,250); GR=(165,172,184); LINE=(70,76,90)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(980,320,520,AC,34),(60,1580,500,SK,22)]:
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
def key(x,y,w,h,k,sz):
    box(x,y+12,w,h,fill=(8,8,10),r=26); box(x,y,w,h,fill=WH,r=26); text(x+w/2,y+h/2,k,sz,BG,'Black')

f=font(30,'ExtraBold'); wd=d.textlength('EXCEL İPUCU',font=f)/S+56
box(540-wd/2,264,wd,60,fill=AC,r=30); text(540,294,'EXCEL İPUCU',30,BG,'ExtraBold')
text(540,420,'Sayfalar arasında',88,WH,'Black')
text(540,535,'fareyle gezmeyin',88,SK,'Black')

# sayfa sekmeleri
tabs=['Ocak','Şubat','Mart']; tw=250; x0=540-tw*1.5; y0=650
box(x0-10,y0+68,tw*3+20,24,fill=CARD,r=8)
for i,t in enumerate(tabs):
    act=(i==1)
    box(x0+i*tw+8,y0,tw-16,76,fill=(SK if act else CARD),r=16,outline=None if act else LINE,ow=2)
    text(x0+i*tw+tw/2,y0+38,t,38,BG if act else GR,'ExtraBold' if act else 'Bold')
text(x0+tw*0.5,y0+135,'← önceki',30,GR,'SemiBold')
text(x0+tw*2.5,y0+135,'sonraki →',30,GR,'SemiBold')

text(540,935,'Windows kısayolları',32,GR,'SemiBold')
rows=[('Ctrl','PgDn','Sonraki sayfa'),('Ctrl','PgUp','Önceki sayfa')]
for j,(a,b,lab) in enumerate(rows):
    yk=990+j*215
    key(210,yk,230,120,a,56); text(485,yk+60,'+',50,GR,'Bold'); key(530,yk,250,120,b,56)
    text(540,yk+175,lab,38,AC if j==0 else SK,'ExtraBold')
text(540,1450,'Sekmelere tıklamak yok,',40,WH,'Bold')
text(540,1515,'eller klavyede kalsın.',40,WH,'Bold')

f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1590,76,54,fill=AC,r=14); text(x+38,1617,'MD',29,BG,'ExtraBold')
text(x+94,1617,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(D+'/story.png')
