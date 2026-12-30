from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='stories/2026-12-30-ctrl-h-bul-degistir'
os.makedirs(D,exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(8,40,48); CARD=(16,66,78); AC=(255,127,106); SK=(255,214,190); WH=(246,246,240); GR=(150,190,196)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(980,320,520,AC,30),(60,1580,500,(60,200,210),24)]:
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
    box(x,y+12,w,h,fill=(2,12,15),r=26); box(x,y,w,h,fill=WH,r=26); text(x+w/2,y+h/2,k,sz,BG,'Black')

f=font(30,'ExtraBold'); wd=d.textlength('EXCEL İPUCU',font=f)/S+56
box(540-wd/2,264,wd,60,fill=AC,r=30); text(540,294,'EXCEL İPUCU',30,BG,'ExtraBold')
text(540,420,'Hepsini tek seferde',72,WH,'Black')
text(540,525,'değiştir',72,SK,'Black')

# Bul ve Değiştir penceresi
box(110,640,860,380,fill=CARD,r=26,outline=AC,ow=4)
text(150,690,'Bul ve Değiştir',32,SK,'ExtraBold','lm')
text(150,765,'Aranan:',26,GR,'SemiBold','lm')
box(400,730,530,68,fill=BG,r=14); text(430,764,'Mrt',34,WH,'Bold','lm')
text(150,855,'Şununla değiştir:',26,GR,'SemiBold','lm')
box(400,820,530,68,fill=BG,r=14); text(430,854,'Mart',34,WH,'Bold','lm')
box(570,925,360,70,fill=AC,r=16); text(750,960,'Tümünü Değiştir',30,BG,'ExtraBold')

text(540,1110,'Windows kısayolu',32,GR,'SemiBold')
key(390,1160,300,130,'Ctrl + H',58)
text(540,1385,'Önce aralığı seç;',38,WH,'Bold')
text(540,1440,'değişiklik yalnızca seçimde olur.',38,SK,'ExtraBold')

f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1590,76,54,fill=AC,r=14); text(x+38,1617,'MD',29,BG,'ExtraBold')
text(x+94,1617,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(D+'/story.png')
