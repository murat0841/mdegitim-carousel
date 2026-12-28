from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
OUT='posts/2026-12-28-soldan-bul-ad-soyad/'; os.makedirs(OUT,exist_ok=True)
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: koyu duman moru / kiremit / pudra mavisi
BGC=(33,30,46); BK=(0,0,0); OR=(236,98,72); OK=(170,205,255); WH=(246,246,252); GR=(190,186,210)
CARD=(52,47,72); LINE=(96,90,128); DARK=(16,14,26); HEAD=(78,72,108); RED=OR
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


# 1 kapak: bölünen hücre görseli
c=C(1,(300,1000),bg=BK)
c.logo(70,60,150,18)
c.pill(520,70,'EXCEL • SOLDAN + BUL',OK,DARK)
c.text(70,560,'Ad Soyad',150,WH,'Black')
c.text(70,720,'elle bölme!',150,OR,'Black')
c.box(70,790,940,120,fill=CARD,outline=LINE,ow=3)
c.text(540,872,'Ayşe Yılmaz',70,WH,'ExtraBold','ms')
for cx in (295,785):
    c.d.polygon(s(cx-30,935,cx+30,935,cx,985),fill=OR)
c.box(70,1000,450,110,fill=OK,r=22); c.text(295,1078,'Ayşe',64,DARK,'Black','ms')
c.box(560,1000,450,110,fill=OR,r=22); c.text(785,1078,'Yılmaz',64,DARK,'Black','ms')
c.text(540,1190,'Tek formülle ayır',40,GR,'ExtraBold','ms')
c.save('slide_01_cover.png')

# 2 sorun
c=C(2)
c.pill(70,60,'SORUN NE?',OK,DARK)
c.text(70,215,'Ad ve soyad',82,WH,'ExtraBold'); c.text(70,315,'aynı hücrede',82,OR,'Black')
for i,t in enumerate(['Ada göre sıralayamazsın.','Mail listesi için\nyalnızca ad gerekir.','Elle kesip yapıştırmak\nsaatler sürer.']):
    y=500+i*200; c.d.ellipse(s(75,y-30,105,y),fill=OR)
    for j,l in enumerate(t.split('\n')): c.text(130,y+j*52,l,38,WH,'Bold',maxw=520)
c.logo(680,500,330)
c.text(540,1200,'Çözüm: SOLDAN + BUL',48,OR,'ExtraBold','ms')
c.save('slide_02_problem.png')

# 3 ana bilgi
c=C(3,(950,100))
c.pill(70,50,'NASIL ÇALIŞIR?')
c.text(70,205,'Adı almak için',72,WH,'ExtraBold')
c.box(70,260,940,150,fill=DARK,outline=OR,ow=4)
mono(c,100,355,'=SOLDAN(A2;BUL(" ";A2)-1)',40,OR,maxw=880)
for i,(k,t,r,col) in enumerate([('1','BUL(" ";A2)','boşluğun sırası: 5',OR),('2','BUL(" ";A2)-1','boşluktan önce: 4',OK),('3','SOLDAN(A2;4)','soldan 4 harf: Ayşe',OR)]):
    y=460+i*190; c.box(70,y,940,160,outline=col,ow=3)
    c.d.ellipse(s(100,y+40,180,y+120),fill=col); c.text(140,y+98,k,52,DARK,'Black','ms')
    mono(c,215,y+75,t,38,col,maxw=760)
    c.text(215,y+125,r,34,WH,'ExtraBold',maxw=760)
c.text(540,1100,'A2 hücresi: Ayşe Yılmaz',36,GR,'SemiBold','ms')
c.text(540,1160,'Ayşe = 4 harf, boşluk = 5. sırada',34,GR,'SemiBold','ms',maxw=900)
c.save('slide_03_main_info.png')

# 4 örnek
c=C(4,(150,1100))
c.pill(70,50,'ÖRNEK',OK,DARK)
c.text(70,195,'Ad ve soyadı ayır',66,WH,'ExtraBold')
rows=[('Ayşe Yılmaz','Ayşe','Yılmaz'),('Can Demir','Can','Demir'),('Elif Şahin','Elif','Şahin'),('Burak Kaya','Burak','Kaya')]
x=70; y=250; rh=80; cw=[380,260,300]; Wd=sum(cw)
c.box(x,y,Wd,rh*5,fill=DARK,outline=LINE,r=20)
c.d.rounded_rectangle(s(x+3,y+3,x+Wd-3,y+rh),18*S,fill=HEAD,corners=(True,True,False,False))
xs=[x,x+cw[0],x+cw[0]+cw[1]]
for j,h in enumerate(['A  Ad Soyad','B  Ad','C  Soyad']): c.text(xs[j]+24,y+54,h,32,GR,'ExtraBold',maxw=cw[j]-30)
for i,r in enumerate(rows):
    yy=y+rh*(i+1); c.d.line(s(x+3,yy,x+Wd-3,yy),fill=LINE,width=S)
    for j,t in enumerate(r): c.text(xs[j]+24,yy+54,t,34,[WH,OK,OR][j],'ExtraBold' if j else 'Bold',maxw=cw[j]-30)
for j in (1,2): c.d.line(s(xs[j],y+3,xs[j],y+rh*5-3),fill=LINE,width=S)
c.box(70,700,940,200,fill=DARK,outline=OK,ow=3)
c.text(100,750,'B2 hücresine yaz (ad):',30,GR,'Medium')
mono(c,100,830,'=SOLDAN(A2;BUL(" ";A2)-1)',40,OK,maxw=880)
c.box(70,930,940,230,fill=DARK,outline=OR,ow=3)
c.text(100,980,'C2 hücresine yaz (soyad):',30,GR,'Medium')
mono(c,100,1060,'=SAĞDAN(A2;UZUNLUK(A2)-BUL(" ";A2))',38,OR,maxw=880)
c.text(100,1125,'Sonra aşağı doğru çift tıkla, hepsi dolsun.',30,GR,'Medium',maxw=880)
c.save('slide_04_example.png')

# 5 püf
c=C(5,(540,300))
c.pill(70,50,'PÜF NOKTA',OK,DARK)
c.text(70,190,'İki kritik',76,WH,'ExtraBold'); c.text(70,285,'nokta',76,OR,'Black')
c.box(70,360,940,400)
c.text(540,435,'1. Boşluk yoksa hata çıkar',46,OK,'ExtraBold','ms',maxw=890)
c.text(540,510,'#DEĞER! görmek istemezsen',36,WH,'SemiBold','ms')
c.text(540,565,'EĞERHATA ile sar.',36,WH,'SemiBold','ms')
c.box(100,610,880,100,fill=DARK,r=20)
mono(c,120,676,'=EĞERHATA(SOLDAN(A2;BUL(" ";A2)-1);A2)',30,OR,maxw=840)
c.box(70,800,940,400)
c.text(540,875,'2. İlk boşluğa göre böler',46,OK,'ExtraBold','ms',maxw=890)
c.text(540,950,'"Can Ali Demir" için ad: Can,',34,WH,'SemiBold','ms',maxw=890)
c.text(540,1000,'soyad kısmı: Ali Demir olur.',34,WH,'SemiBold','ms',maxw=890)
c.text(540,1100,'Ayraç Türkçe Excel\'de noktalı virgül (;)',30,GR,'Medium','ms',maxw=890)
c.text(540,1150,'Tüm Excel sürümlerinde çalışır.',30,GR,'Medium','ms')
c.save('slide_05_tip.png')

# 6 özet
c=C(6,(150,900))
c.pill(70,50,'ÖZET')
c.text(70,195,'Aklında kalsın',80,WH,'ExtraBold')
for i,(a,b) in enumerate([('BUL boşluğun yerini bulur','Ayşe Yılmaz için sonuç 5.'),
    ('SOLDAN ile ad','Boşluğun bir öncesine kadar al.'),
    ('SAĞDAN ile soyad','Toplam uzunluktan boşluk sırasını çıkar.'),
    ('EĞERHATA ile güvenli yap','Boşluk yoksa hata yerine ad kalsın.')]):
    y=250+i*230; c.box(70,y,940,200); col=OK if i%2 else OR
    c.d.ellipse(s(100,y+42,156,y+98),fill=col); c.text(128,y+82,str(i+1),32,DARK,'ExtraBold','ms')
    c.text(185,y+86,a,36,WH,'ExtraBold',maxw=800)
    c.text(100,y+160,b,33,col,'SemiBold',maxw=890)
c.save('slide_06_summary.png')

# 7 CTA
c=C(7,(540,800))
c.text(540,185,'Elle bölmek',90,WH,'Black','ms'); c.text(540,305,'tarih oldu!',110,OR,'Black','ms')
c.box(110,370,860,170,fill=OK,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'İsim listesi bölmen gerekince formül elinin altında olsun.',27,GR,'Medium','ms',maxw=900)
for i,(a,b) in enumerate([('Paylaş','Elle ayıran arkadaşına gönder'),('Yorum yaz','Hangi listeyi bölmek istersin?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=OR if i==2 else OK if i==0 else None,ow=3)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
