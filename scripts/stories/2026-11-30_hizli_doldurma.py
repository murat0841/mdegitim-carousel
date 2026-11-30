from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=2; W,H=1080,1920; TOP,BOT=250,1670
OUT='stories/2026-11-30-hizli-doldurma/story.png'
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(6,12,28); CARD=(13,24,50); EM=(255,138,61); GO=(122,196,255); WH=(246,248,252); GR=(164,176,200); LINE=(44,70,128)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(950,330,520,EM,60),(60,1600,460,GO,30)]:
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

# başlık
f=font(30,'ExtraBold'); wd=d.textlength('EXCEL İPUCU',font=f)/S+56
box(540-wd/2,262,wd,60,fill=GO,r=30); text(540,292,'EXCEL İPUCU',30,BG,'ExtraBold','mm')
text(540,455,'Formülsüz',120,WH,'Black')
text(540,585,'ad ayır!',120,EM,'Black')

# mini tablo
X,Y,RH=90,650,100
cols=[(X,520),(X+520,380)]
box(X,Y,900,RH*4,r=24)
d.rounded_rectangle(s(X,Y,X+900,Y+RH),24*S,fill=(22,42,86))
d.rectangle(s(X,Y+RH-30,X+900,Y+RH),fill=(22,42,86))
d.rectangle(s(X+520,Y+RH,X+898,Y+RH*4-24),fill=(60,36,30))
d.rounded_rectangle(s(X+520,Y+RH*3,X+898,Y+RH*4-2),22*S,fill=(60,36,30))
for i in range(1,4): d.line(s(X,Y+RH*i,X+900,Y+RH*i),fill=LINE,width=2*S)
d.line(s(X+520,Y,X+520,Y+RH*4),fill=LINE,width=2*S)
for (x,w),h in zip(cols,['Ad Soyad','Ad']): text(x+w/2,Y+RH/2,h,38,GO,'ExtraBold','mm')
for i,(a,b) in enumerate([('Ayşe Yılmaz','Ayşe'),('Mehmet Kaya','Mehmet'),('Elif Demir','Elif')]):
    cy=Y+RH*(i+1)+RH/2
    text(X+260,cy,a,44,WH,'Medium','mm')
    text(X+710,cy,b,44,WH if i==0 else EM,'ExtraBold','mm')
box(X+522,Y+RH+2,376,RH-4,fill=None,r=6,outline=EM,ow=5)

# adımlar
text(540,1135,'İlk adı yaz, alt hücreye geç,',48,WH,'SemiBold')
# tuşlar
for x,w,t in [(185,320,'Ctrl'),(645,250,'E')]:
    box(x,1190,w,200,fill=(120,60,28),r=36); box(x,1176,w,196,fill=EM,r=36)
    text(x+w/2,1274,t,110,BG,'Black','mm')
text(575,1274,'+',90,WH,'Black','mm')
text(540,1462,'Excel gerisini doldursun.',52,WH,'ExtraBold')
text(540,1530,'Mac’te: Veri > Hızlı Doldurma',36,GO,'SemiBold')
text(540,1578,'Windows: Excel 2013 ve sonrası',29,GR,'Medium')
# imza
f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1606,76,56,fill=EM,r=14); text(x+38,1634,'MD',29,BG,'ExtraBold','mm')
text(x+94,1634,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(OUT)
