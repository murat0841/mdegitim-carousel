from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='stories/2026-12-15-ctrl-1-hucre-bicimi'
os.makedirs(D,exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(12,46,42); CARD=(22,78,69); AC=(255,200,80); CO=(255,124,104); WH=(248,252,250); GR=(170,208,198); LINE=(52,120,108)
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
text(540,420,'Hücre biçimi',104,WH,'Black')
text(540,540,'tek kısayolda',104,AC,'Black')

def key(x,y,w,h):
    box(x,y+14,w,h,fill=(120,170,158),r=34)
    box(x,y,w,h,fill=WH,r=34)
key(190,650,370,190); text(375,745,'Ctrl',100,BG,'Black')
text(627,745,'+',90,GR,'Bold')
key(695,650,195,190); text(792,745,'1',110,BG,'Black')

# Hücreleri Biçimlendir penceresi (taklit, tıklanabilir değil)
X,Y,Wd=130,915,820
box(X,Y,Wd,340,fill=CARD,r=26,outline=LINE,ow=3)
d.rounded_rectangle(s(X,Y,X+Wd,Y+76),26*S,fill=LINE)
d.rectangle(s(X,Y+40,X+Wd,Y+76),fill=LINE)
text(X+Wd/2,Y+38,'Hücreleri Biçimlendir',38,WH,'ExtraBold')
tabs=[['Sayı','Hizalama','Yazı Tipi'],['Kenarlık','Dolgu','Koruma']]
cw,ch,gap=240,84,20
for r_,row in enumerate(tabs):
    for c_,t in enumerate(row):
        cx=X+(Wd-(3*cw+2*gap))/2+c_*(cw+gap); cy=Y+112+r_*(ch+gap+10)
        hi=(r_==0 and c_==0)
        box(cx,cy,cw,ch,fill=AC if hi else BG,r=22,outline=None if hi else LINE,ow=3)
        text(cx+cw/2,cy+ch/2,t,40,BG if hi else WH,'ExtraBold' if hi else 'SemiBold')

box(90,1348,900,128,fill=CARD,r=30,outline=CO,ow=4)
text(540,1412,'Sağ tık gerekmez',52,WH,'ExtraBold')
text(540,1528,'Önce hücreleri seç, sonra bas.',36,GR,'SemiBold')
text(540,1582,'Mac: ⌘ + 1',36,GR,'SemiBold')

f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1614,76,54,fill=AC,r=14); text(x+38,1641,'MD',29,BG,'ExtraBold')
text(x+94,1641,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(D+'/story.png')
