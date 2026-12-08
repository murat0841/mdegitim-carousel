from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
os.makedirs('stories/2026-12-08-cift-tikla-doldurma',exist_ok=True)
S=2; W,H=1080,1920; TOP,BOT=250,1670
OUT='stories/2026-12-08-cift-tikla-doldurma/story.png'
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold'):
    return ImageFont.truetype(F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf'),sz*S)
BG=(8,34,22); CARD=(16,54,36); EM=(255,190,60); GO=(240,230,200); WH=(250,248,240); GR=(156,190,170); LINE=(46,100,72)
def s(*v): return [int(x*S) for x in v]
im=Image.new('RGB',(W*S,H*S),BG)
for x,y,r,col,a in [(950,330,520,EM,42),(60,1600,460,GO,24)]:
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
box(540-wd/2,262,wd,60,fill=GO,r=30); text(540,292,'EXCEL İPUCU',30,BG,'ExtraBold','mm')
text(540,455,'Sürükleme,',124,WH,'Black')
text(540,590,'çift tıkla!',124,EM,'Black')

# mini sheet
X,Y,RH=90,660,92
cols=[X,X+330,X+520,X+710,X+900]  # Ürün | Adet | Fiyat | Tutar
box(X,Y,900,RH*5,r=24)
d.rounded_rectangle(s(X,Y,X+900,Y+RH),24*S,fill=(28,80,54))
d.rectangle(s(X,Y+RH-30,X+900,Y+RH),fill=(28,80,54))
for i in range(1,5): d.line(s(X,Y+RH*i,X+900,Y+RH*i),fill=LINE,width=2*S)
for cx in cols[1:-1]: d.line(s(cx,Y,cx,Y+RH*5),fill=LINE,width=2*S)
rows=[('Ürün','Adet','Fiyat','Tutar'),('Defter','4','50','200'),('Kalem','10','15','150'),('Dosya','6','30','180'),('Silgi','8','10','80')]
for i,row in enumerate(rows):
    cy=Y+RH*i+RH/2
    for j,v in enumerate(row):
        col=GR if i==0 else (EM if j==3 else WH)
        w='ExtraBold' if i==0 or j==3 else 'Medium'
        if j==0: text(cols[0]+34,cy,v,40,col,w,'lm')
        else: text((cols[j]+cols[j+1])/2,cy,v,40,col,w,'mm')
# selected cell + fill handle
x0,y0,x1,y1=cols[3],Y+RH,cols[4],Y+RH*2
d.rectangle(s(x0,y0,x1,y1),outline=EM,width=6*S)
d.rectangle(s(x1-16,y1-16,x1+16,y1+16),fill=EM,outline=BG,width=4*S)
d.ellipse(s(x1-38,y1-38,x1+38,y1+38),outline=WH,width=5*S)

text(540,1195,'Formülü yazdığın hücrenin',46,WH,'SemiBold')
text(540,1255,'sağ alt köşesindeki kareye',46,WH,'SemiBold')
box(110,1295,860,150,fill=CARD,r=30,outline=EM,ow=4)
text(540,1371,'ÇİFT TIKLA',88,EM,'Black','mm')
text(540,1515,'Yandaki veri bitene kadar dolar.',42,GO,'SemiBold')
text(540,1568,'Yandaki sütunda boşluk varsa orada durur.',34,GR,'SemiBold')

f=font(30,'SemiBold'); hw=d.textlength('@mdegitim',font=f)/S; total=76+18+hw; x=540-total/2
box(x,1606,76,56,fill=EM,r=14); text(x+38,1634,'MD',29,BG,'ExtraBold','mm')
text(x+94,1634,'@mdegitim',30,WH,'SemiBold','lm')
im.resize((W,H),Image.LANCZOS).save(OUT)
