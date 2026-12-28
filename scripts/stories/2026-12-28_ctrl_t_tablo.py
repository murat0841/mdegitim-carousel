from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='stories/2026-12-28-ctrl-t-tablo'
os.makedirs(D,exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(15,20,50); CARD=(28,36,84); AC=(255,176,138); SK=(226,114,84); WH=(246,246,242); GR=(166,174,208); LINE=(60,72,130)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(980,320,520,SK,34),(60,1580,500,AC,22)]:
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
    box(x,y+12,w,h,fill=(5,8,24),r=26); box(x,y,w,h,fill=WH,r=26); text(x+w/2,y+h/2,k,sz,BG,'Black')

f=font(30,'ExtraBold'); wd=d.textlength('EXCEL İPUCU',font=f)/S+56
box(540-wd/2,264,wd,60,fill=AC,r=30); text(540,294,'EXCEL İPUCU',30,BG,'ExtraBold')
text(540,420,'Listeni tek tuşla',76,WH,'Black')
text(540,530,'tabloya çevir',76,AC,'Black')

# mini tablo
x0,y0,cw,rh=150,660,260,84
for c,h in enumerate(['Ürün','Adet','Fiyat']):
    d.rectangle(s(x0+c*cw,y0,x0+(c+1)*cw,y0+rh),fill=SK)
    text(x0+c*cw+24,y0+rh/2,h,36,WH,'ExtraBold','lm')
    d.polygon(s(x0+(c+1)*cw-52,y0+32,x0+(c+1)*cw-28,y0+32,x0+(c+1)*cw-40,y0+52),fill=WH)
rows=[('Kalem','12','8,50'),('Defter','5','24,00'),('Silgi','20','3,25')]
for r,row in enumerate(rows):
    y=y0+rh*(r+1)
    d.rectangle(s(x0,y,x0+3*cw,y+rh),fill=CARD if r%2==0 else (38,48,104))
    for c,v in enumerate(row): text(x0+c*cw+24,y+rh/2,v,36,WH,'SemiBold','lm')

text(540,1060,'Windows kısayolu',32,GR,'SemiBold')
key(300,1120,200,130,'Ctrl',58); text(540,1185,'+',60,AC,'Black'); key(580,1120,200,130,'T',74)
text(540,1360,'Yeni satır yaz: biçim, filtre',38,SK,'ExtraBold')
text(540,1420,'ve formül kendiliğinden gelir.',38,SK,'ExtraBold')
text(540,1520,'Çıkan pencerede Tamam.',36,WH,'Bold')

f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1590,76,54,fill=AC,r=14); text(x+38,1617,'MD',29,BG,'ExtraBold')
text(x+94,1617,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(D+'/story.png')
