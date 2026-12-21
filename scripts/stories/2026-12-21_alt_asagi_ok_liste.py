from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='stories/2026-12-21-alt-asagi-ok-liste'
os.makedirs(D,exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(34,20,14); CARD=(58,36,26); CELL=(70,45,33); AC=(226,142,78); GO=(255,214,120); WH=(255,247,236); GR=(206,184,164); LINE=(110,78,58)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(1000,300,520,AC,30),(60,1600,500,GO,18)]:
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
    box(x,y+12,w,h,fill=(16,8,4),r=30); box(x,y,w,h,fill=WH,r=30); text(x+w/2,y+h/2,k,sz,BG,'Black')
def arrow_down(cx,cy,sz,col):
    # aşağı ok: gövde + üçgen
    w=sz*0.22
    d.rectangle(s(cx-w/2,cy-sz/2,cx+w/2,cy+sz*0.05),fill=col)
    d.polygon(s(cx-sz*0.42,cy-sz*0.05,cx+sz*0.42,cy-sz*0.05,cx,cy+sz/2),fill=col)

f=font(30,'ExtraBold'); wd=d.textlength('EXCEL İPUCU',font=f)/S+56
box(540-wd/2,264,wd,60,fill=AC,r=30); text(540,294,'EXCEL İPUCU',30,BG,'ExtraBold')
text(540,420,'Aynı şeyi tekrar',88,WH,'Black')
text(540,535,'yazma, listeden seç',84,GO,'Black')

# Mini tablo + açılır liste
cx,cy,cw,ch=290,610,500,60
rows=['Şehir','Ankara','İzmir','Ankara']
for i,t in enumerate(rows):
    y=cy+i*ch
    d.rectangle(s(cx,y,cx+cw,y+ch),fill=(120,70,40) if i==0 else CELL,outline=LINE,width=2*S)
    text(cx+30,y+ch/2,t,32,WH if i else GO,'Bold' if i==0 else 'SemiBold','lm')
y=cy+4*ch
d.rectangle(s(cx,y,cx+cw,y+ch),fill=CELL,outline=AC,width=5*S)
lst=['Ankara','İzmir']
box(cx,y+ch+6,cw,ch*2+14,fill=WH,r=10,outline=AC,ow=3)
for i,t in enumerate(lst):
    if i==0: d.rectangle(s(cx+8,y+ch+14,cx+cw-8,y+ch+14+ch-6),fill=GO)
    text(cx+30,y+ch+14+ch*i+ch/2-3,t,32,BG,'Bold','lm')

text(540,1135,'Windows kısayolu',32,GR,'SemiBold')
x=540-(230+60+150)/2; yk=1180
key(x,yk,230,130,'Alt',64); text(x+230+30,yk+65,'+',60,GR,'Bold')
kx=x+230+60; key(kx,yk,150,130,'',64); arrow_down(kx+75,yk+65,64,BG)
text(540,1385,'Sütunda yazdıklarını listeler',40,AC,'ExtraBold')
text(540,1460,'Seç, Enter ile onayla.',40,WH,'Bold')
text(540,1530,'Hücre, dolu sütunun altında olsun.',32,GR,'SemiBold')

f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1612,76,54,fill=AC,r=14); text(x+38,1639,'MD',29,BG,'ExtraBold')
text(x+94,1639,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(D+'/story.png')
