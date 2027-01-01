from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
OUT='posts/2027-01-01-seriay-ay-sonu/'; os.makedirs(OUT,exist_ok=True)
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: koyu mahun / yeşim yeşili / şampanya
BGC=(38,20,18); BK=(0,0,0); OR=(0,201,167); OK=(255,214,165); WH=(250,245,240); GR=(190,172,165)
CARD=(58,34,30); LINE=(104,70,62); DARK=(20,10,9); HEAD=(82,50,44); RED=OR
LOGO=Image.open('assets/logo.png').convert('RGB'); CROP=(40,105,870,1000)
def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(c,n,glow=(900,150),bg=BGC):
        c.n=n; c.im=Image.new('RGB',(W*S,H*S),bg)
        c.glow(glow[0],glow[1],430,OR,16); c.glow(80,1250,360,OK,14)
        c.d=ImageDraw.Draw(c.im)
    def glow(c,x,y,r,col,a):
        m=Image.new('L',(W//4,H//4),0); ImageDraw.Draw(m).ellipse([(x-r*.6)/4,(y-r*.6)/4,(x+r*.6)/4,(y+r*.6)/4],fill=a)
        m=m.filter(ImageFilter.GaussianBlur(r/9)).resize(c.im.size,Image.BICUBIC)
        c.im.paste(Image.new('RGB',c.im.size,col),(0,0),m)
    def box(c,x,y,w,h,fill=CARD,r=26,outline=None,ow=2):
        c.d.rounded_rectangle(s(x,y,x+w,y+h),r*S,fill=fill,outline=outline,width=ow*S)
    def tw(c,t,f): return c.d.textlength(t,font=f)/S
    def text(c,x,y,t,sz,col=WH,w='Bold',anchor='ls',mono=False,maxw=None):
        f=font(sz,w,mono); width=c.tw(t,f)
        left=x-(width/2 if anchor[0]=='m' else width if anchor[0]=='r' else 0)
        assert left>=40 and left+width<=W-40 and (maxw is None or width<=maxw),(c.n,t,left,width)
        c.d.text(s(x,y),t,font=f,fill=col,anchor=anchor)
        return width
    def pill(c,x,y,t,fill=OR,col=DARK):
        f=font(26,'ExtraBold'); wd=c.tw(t,f)+44
        c.d.rounded_rectangle(s(x,y,x+wd,y+50),25*S,fill=fill); c.d.text(s(x+22,y+25),t,font=f,fill=col,anchor='lm')
    def logo(c,x,y,w,r=30):
        im=LOGO.crop(CROP); h=round(w*im.height/im.width)
        c.box(x-5,y-5,w+10,h+10,fill=OR,r=r+5)
        im=im.resize((w*S,h*S),Image.LANCZOS); m=Image.new('L',im.size,0)
        ImageDraw.Draw(m).rounded_rectangle([0,0,w*S-1,h*S-1],r*S,fill=255); c.im.paste(im,(x*S,y*S),m)
        return h
    def save(c,name):
        d=c.d
        d.line(s(70,1252,1010,1252),fill=LINE,width=S)
        d.rounded_rectangle(s(70,1272,134,1318),12*S,fill=OR); d.text(s(102,1295),'MD',font=font(25,'ExtraBold'),fill=DARK,anchor='mm')
        d.text(s(150,1295),'@mdegitim',font=font(27,'SemiBold'),fill=WH,anchor='lm')
        d.text(s(1010,1295),f'{c.n} / 7',font=font(26,'SemiBold'),fill=GR,anchor='rm')
        c.im.resize((W,H),Image.LANCZOS).save(OUT+name)
def mono(c,x,y,t,sz,col,maxw=None):
    f=font(sz,'Bold',True)
    if maxw: assert c.d.textlength(t,font=f)/S<=maxw,(t,)
    c.d.text(s(x,y),t,font=f,fill=col,anchor='ls')




# 1 kapak: üstte 28/30/31 çipleri, altta dev başlık, logo sağ üstte
c=C(1,(200,1000),bg=BK)
c.logo(840,50,170,20)
for i,(n,col) in enumerate([('28',OR),('30',OK),('31',OR)]):
    x=70+i*300; c.box(x,250,270,270,fill=DARK,outline=col,ow=5,r=40)
    c.text(x+135,430,n,150,col,'Black','ms')
c.text(70,690,'Ayın son günü',100,WH,'Black'); c.text(70,810,'kaç çeker?',130,OK,'Black')
c.text(70,930,'Excel senin yerine bulsun',52,OR,'ExtraBold')
c.box(70,1010,940,150,fill=CARD,outline=OR,ow=3)
mono(c,100,1105,'=SERİAY(A2;0)',68,OR,maxw=880)
c.save('slide_01_cover.png')

# 2 sorun
c=C(2)
c.pill(70,60,'SORUN NE?',OK,DARK)
c.text(70,215,'Ay sonunu',80,WH,'ExtraBold'); c.text(70,315,'elle bulma',88,OR,'Black')
for i,t in enumerate(['Takvime bakıp tarihi\nel ile yazıyorsun.','Şubat 28 mi 29 mu?\nHer ay şüphe var.','Fatura tarihi değişince\ntarih yanlış kalıyor.']):
    y=500+i*200; c.d.ellipse(s(75,y-30,105,y),fill=OR)
    for j,l in enumerate(t.split('\n')): c.text(130,y+j*52,l,38,WH,'Bold',maxw=540)
c.logo(700,500,310)
c.text(540,1200,'Çözüm: SERİAY',58,OK,'ExtraBold','ms')
c.save('slide_02_problem.png')

# 3 ana bilgi
c=C(3,(950,100))
c.pill(70,50,'NASIL ÇALIŞIR?')
c.text(70,205,'İki değer yaz',72,WH,'ExtraBold')
c.box(70,260,940,150,fill=DARK,outline=OR,ow=4)
mono(c,100,355,'=SERİAY(A2;0)',56,OR,maxw=880)
for i,(k,t,r,col) in enumerate([('1','A2','başlangıç tarihi (gerçek tarih)',OR),('2','0','ay sayısı: 0 aynı ay sonu',OK),('+','1 / -1','1 gelecek ay, -1 önceki ay sonu',OR)]):
    y=460+i*190; c.box(70,y,940,160,outline=col,ow=3)
    c.d.ellipse(s(100,y+40,180,y+120),fill=col); c.text(140,y+98,k,52,DARK,'Black','ms')
    mono(c,215,y+75,t,40,col,maxw=760)
    c.text(215,y+125,r,33,WH,'ExtraBold',maxw=760)
c.text(540,1110,'Şubatı ve artık yılı kendi bulur',38,GR,'SemiBold','ms',maxw=900)
c.text(540,1170,'Ayraç noktalı virgüldür (;)',34,GR,'SemiBold','ms',maxw=900)
c.save('slide_03_main_info.png')

# 4 örnek
c=C(4,(150,1100))
c.pill(70,50,'ÖRNEK',OK,DARK)
c.text(70,195,'Fatura ay sonu vadesi',66,WH,'ExtraBold')
rows=[('15.01.2027','31.01.2027'),('10.02.2027','28.02.2027'),('20.04.2027','30.04.2027')]
x=70; y=250; rh=80; cw=[470,470]; Wd=sum(cw)
c.box(x,y,Wd,rh*4,fill=DARK,outline=LINE,r=20)
c.d.rounded_rectangle(s(x+3,y+3,x+Wd-3,y+rh),18*S,fill=HEAD,corners=(True,True,False,False))
xs=[x,x+cw[0]]
for j,h in enumerate(['A: Fatura tarihi','B: Ay sonu']): c.text(xs[j]+24,y+54,h,32,GR,'ExtraBold',maxw=cw[j]-30)
for i,r in enumerate(rows):
    yy=y+rh*(i+1); c.d.line(s(x+3,yy,x+Wd-3,yy),fill=LINE,width=S)
    mono(c,xs[0]+24,yy+52,r[0],36,WH,maxw=cw[0]-30)
    mono(c,xs[1]+24,yy+52,r[1],36,OK,maxw=cw[1]-30)
c.d.line(s(xs[1],y+3,xs[1],y+rh*4-3),fill=LINE,width=S)
c.box(70,600,940,260,fill=DARK,outline=OK,ow=3)
c.text(100,650,'B2 hücresine yaz:',30,GR,'Medium')
mono(c,100,740,'=SERİAY(A2;0)',54,OK,maxw=880)
c.text(100,815,'Aşağı çek, her satır kendi ay sonunu bulur.',32,WH,'ExtraBold',maxw=880)
c.box(70,900,940,260,fill=DARK,outline=OR,ow=3)
c.text(100,950,'Gelecek ayın sonu (A2: 15.01.2027):',30,GR,'Medium')
mono(c,100,1040,'=SERİAY(A2;1)',54,OR,maxw=880)
c.text(100,1115,'Sonuç: 28.02.2027',34,WH,'ExtraBold',maxw=880)
c.save('slide_04_example.png')

# 5 püf
c=C(5,(540,300))
c.pill(70,50,'PÜF NOKTA',OK,DARK)
c.text(70,190,'Üç kritik',76,WH,'ExtraBold'); c.text(70,285,'nokta',76,OR,'Black')
c.box(70,350,940,250)
c.text(540,420,'1. Hücreye Tarih biçimi ver',42,OK,'ExtraBold','ms',maxw=890)
c.text(540,485,'Yoksa 46418 gibi bir sayı görürsün.',34,WH,'SemiBold','ms',maxw=890)
c.text(540,545,'Bu sayı tarihin seri numarasıdır.',32,GR,'Medium','ms',maxw=890)
c.box(70,630,940,270)
c.text(540,700,'2. Ayın ilk günü',44,OK,'ExtraBold','ms',maxw=890)
c.box(100,725,880,90,fill=DARK,r=20); mono(c,120,788,'=SERİAY(A2;-1)+1',42,OR,maxw=840)
c.text(540,868,'Önceki ay sonu + 1 gün',32,WH,'SemiBold','ms',maxw=890)
c.box(70,930,940,270)
c.text(540,1000,'3. Ay sonu + 30 gün vade',42,OK,'ExtraBold','ms',maxw=890)
c.box(100,1025,880,90,fill=DARK,r=20); mono(c,120,1088,'=SERİAY(A2;0)+30',42,OR,maxw=840)
c.text(540,1165,'Tarih metin değil, gerçek tarih olmalı.',30,GR,'Medium','ms',maxw=890)
c.save('slide_05_tip.png')

# 6 özet
c=C(6,(150,900))
c.pill(70,50,'ÖZET')
c.text(70,195,'Aklında kalsın',80,WH,'ExtraBold')
for i,(a,b) in enumerate([('SERİAY(A2;0)','Aynı ayın son günü.'),
    ('Ay sayısı','1 gelecek ay, -1 önceki ay sonu.'),
    ('Tarih biçimi ver','Yoksa seri sayı görünür.'),
    ('SERİAY(A2;-1)+1','Ayın ilk günü.')]):
    y=250+i*230; c.box(70,y,940,200); col=OK if i%2 else OR
    c.d.ellipse(s(100,y+42,156,y+98),fill=col); c.text(128,y+82,str(i+1),32,DARK,'ExtraBold','ms')
    if i in (0,3): mono(c,185,y+86,a,34,WH,maxw=800)
    else: c.text(185,y+86,a,36,WH,'ExtraBold',maxw=800)
    c.text(100,y+160,b,33,col,'SemiBold',maxw=890)
c.save('slide_06_summary.png')

# 7 CTA
c=C(7,(540,800))
c.text(540,185,'Ay sonunu elle',90,WH,'Black','ms'); c.text(540,305,'yazma!',110,OR,'Black','ms')
c.box(110,370,860,170,fill=OK,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'Vade hesabı yaparken formül elinin altında olsun.',27,GR,'Medium','ms',maxw=900)
for i,(a,b) in enumerate([('Paylaş','Fatura takibi yapan arkadaşına gönder'),('Yorum yaz','Vadeni ay sonuna göre mi hesaplıyorsun?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=OR if i==2 else OK if i==0 else None,ow=3)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
