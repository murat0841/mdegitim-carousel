from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D='stories/2026-12-22-ctrl-shift-noktalivirgul-tarih'
os.makedirs(D,exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(10,28,40); CARD=(18,48,66); CELL=(22,58,80); AC=(255,107,107); GO=(94,226,208); WH=(240,250,252); GR=(160,190,200); LINE=(50,100,125)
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
text(540,420,'Bugünün tarihini',88,WH,'Black')
text(540,535,'yazmayın, tek tuş',84,GO,'Black')

cx,cy,cw,ch=290,640,500,64
for i,(a,b) in enumerate([('Tarih','Not'),('22.12.2026','Sipariş')]):
    y=cy+i*ch
    d.rectangle(s(cx,y,cx+250,y+ch),fill=(30,90,110) if i==0 else CELL,outline=LINE,width=2*S)
    d.rectangle(s(cx+250,y,cx+cw,y+ch),fill=(30,90,110) if i==0 else CELL,outline=LINE,width=2*S)
    text(cx+24,y+ch/2,a,32,GO if i==0 else WH,'Bold','lm'); text(cx+274,y+ch/2,b,32,GO if i==0 else WH,'Bold','lm')
d.rectangle(s(cx,cy+ch,cx+250,cy+2*ch),outline=AC,width=5*S)

text(540,860,'Windows kısayolu',32,GR,'SemiBold')
ks=[('Ctrl',210),('Shift',230),(';',130)]; gap=60; tot=sum(w for _,w in ks)+gap*2; x=540-tot/2; yk=905
for i,(k,w) in enumerate(ks):
    key(x,yk,w,130,k,60); x+=w
    if i<2: text(x+gap/2,yk+65,'+',54,GR,'Bold'); x+=gap
text(540,1130,'Bugünün tarihi hücreye yazılır',40,GO,'ExtraBold')
text(540,1205,'Bu tarih sabit kalır.',40,WH,'Bold')
text(540,1300,'Her gün güncellensin mi?',36,GR,'SemiBold')
text(540,1375,'=BUGÜN() yazın',48,AC,'ExtraBold')
text(540,1480,'Saat için Ctrl + Shift + :',32,GR,'SemiBold')

f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1612,76,54,fill=AC,r=14); text(x+38,1639,'MD',29,BG,'ExtraBold')
text(x+94,1639,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(D+'/story.png')
