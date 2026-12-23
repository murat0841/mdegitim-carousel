from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
OUT='posts/2026-12-23-topla-carpim/'; os.makedirs(OUT,exist_ok=True)
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: koyu çelik mavisi / ayçiçeği sarısı / şeker pembesi
BGC=(20,30,46); BK=(0,0,0); OR=(255,205,60); OK=(255,125,175); WH=(246,248,252); GR=(160,180,205)
CARD=(32,48,70); LINE=(70,96,130); DARK=(10,16,26); HEAD=(46,68,98); RED=(255,112,112)
LOGO=Image.open('assets/logo.png').convert('RGB'); CROP=(40,105,870,1000)
def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(c,n,glow=(900,150),bg=BGC):
        c.n=n; c.im=Image.new('RGB',(W*S,H*S),bg)
        c.glow(glow[0],glow[1],430,OR,18); c.glow(80,1250,360,OK,16)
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
    def key(c,x,y,w,h,t,sz,col=OR):
        c.box(x,y+14,w,h,fill=DARK,r=34)
        c.box(x,y,w,h,fill=CARD,r=34,outline=col,ow=5)
        c.text(x+w/2,y+h/2+sz*.36,t,sz,col,'Black','ms',maxw=w-30)
    def save(c,name):
        d=c.d
        d.line(s(70,1252,1010,1252),fill=LINE,width=S)
        d.rounded_rectangle(s(70,1272,134,1318),12*S,fill=OR); d.text(s(102,1295),'MD',font=font(25,'ExtraBold'),fill=DARK,anchor='mm')
        d.text(s(150,1295),'@mdegitim',font=font(27,'SemiBold'),fill=WH,anchor='lm')
        d.text(s(1010,1295),f'{c.n} / 7',font=font(26,'SemiBold'),fill=GR,anchor='rm')
        c.im.resize((W,H),Image.LANCZOS).save(OUT+name)
def mono(c,x,y,t,sz,col): c.d.text(s(x,y),t,font=font(sz,'Bold',True),fill=col,anchor='ls')


# 1 kapak
c=C(1,(300,1000),bg=BK)
c.pill(70,70,'EXCEL • TOPLA.ÇARPIM',OK,DARK)
c.logo(815,50,190,22)
c.text(70,330,'Adet × Fiyat',118,WH,'Black')
c.text(70,470,'yardımcı sütun',84,OR,'Black')
c.text(70,575,'olmadan.',84,OR,'Black')
c.box(70,700,940,150,fill=DARK,outline=OK,ow=4)
mono(c,100,795,'=TOPLA.ÇARPIM(B2:B5;C2:C5)',35,OK)
c.text(70,985,'Tek formül, toplam tutar hazır.',46,WH,'ExtraBold')
c.text(70,1060,'Tüm Excel sürümlerinde çalışır.',36,GR,'Medium')
c.save('slide_01_cover.png')

# 2 sorun
c=C(2)
c.pill(70,60,'SORUN NE?',OK,DARK)
c.text(70,215,'Toplam için',80,WH,'ExtraBold'); c.text(70,315,'ek sütun şart mı?',80,OR,'Black')
for i,t in enumerate(['Her satıra\nAdet × Fiyat yazmak.','Formülü aşağı\nçekmek.','Sonra o sütunu\ntoplamak.']):
    y=500+i*200; c.d.ellipse(s(75,y-30,105,y),fill=RED)
    for j,l in enumerate(t.split('\n')): c.text(130,y+j*52,l,42,WH,'Bold',maxw=470)
c.logo(640,500,370)
c.text(540,1200,'Tek formül yeter.',46,OR,'ExtraBold','ms')
c.save('slide_02_problem.png')

# 3 ana bilgi
c=C(3,(950,100))
c.pill(70,50,'NASIL ÇALIŞIR?')
c.text(70,200,'İki aralığı çarpar,',70,WH,'ExtraBold'); c.text(70,292,'sonucu toplar.',74,OR,'Black')
c.box(70,370,940,170,fill=DARK,outline=OR,ow=4)
mono(c,100,470,'=TOPLA.ÇARPIM(B2:B5;C2:C5)',35,OR)
steps=[('1','Adet aralığını seç: B2:B5'),('2','Noktalı virgül koy ( ; )'),('3','Fiyat aralığını seç: C2:C5')]
for i,(n,t) in enumerate(steps):
    y=590+i*180; c.box(70,y,940,150); col=OK if i%2 else OR
    c.d.ellipse(s(105,y+35,185,y+115),fill=col); c.text(145,y+92,n,48,DARK,'Black','ms')
    c.text(225,y+90,t,36,WH,'ExtraBold',maxw=760)
c.text(540,1190,'Satır satır çarpar, hepsini toplar.',34,GR,'Medium','ms')
c.save('slide_03_main_info.png')

# 4 örnek
c=C(4,(150,1100))
c.pill(70,50,'ÖRNEK',OK,DARK)
c.text(70,195,'Sipariş toplamı',68,WH,'ExtraBold')
rows=[('Kalem','10','5'),('Defter','4','20'),('Silgi','6','3'),('Bant','3','12')]
widths=[340,270,330]; x=70; y=250; rh=100; W_=sum(widths)
c.box(x,y,W_,rh*(len(rows)+1),fill=DARK,outline=LINE,r=20)
c.d.rounded_rectangle(s(x+3,y+3,x+W_-3,y+rh),18*S,fill=HEAD,corners=(True,True,False,False))
xx=x
for h_,wd in zip(['Ürün (A)','Adet (B)','Fiyat (C)'],widths):
    c.text(xx+wd/2,y+64,h_,32,GR,'ExtraBold','ms'); xx+=wd
for i,r_ in enumerate(rows):
    yy=y+rh*(i+1); c.d.line(s(x+3,yy,x+W_-3,yy),fill=LINE,width=S)
    xx=x
    for v,wd in zip(r_,widths):
        c.text(xx+wd/2,yy+66,v,40,WH,'ExtraBold','ms'); xx+=wd
c.box(70,800,940,200,fill=DARK,outline=OR,ow=3)
c.text(100,860,'E2 hücresine yaz:',30,GR,'Medium')
mono(c,100,935,'=TOPLA.ÇARPIM(B2:B5;C2:C5)',35,OR)
c.box(70,1040,940,160,fill=CARD)
c.text(540,1135,'Sonuç: 184',72,OK,'Black','ms',maxw=900)
c.save('slide_04_example.png')

# 5 püf
c=C(5,(540,300))
c.pill(70,50,'PÜF NOKTA',OK,DARK)
c.text(70,190,'İki kritik',76,WH,'ExtraBold'); c.text(70,285,'nokta',76,OR,'Black')
c.box(70,360,940,400)
c.text(540,435,'1. Şart ekleyebilirsin',46,OK,'ExtraBold','ms',maxw=890)
c.text(540,505,'Sadece Defter toplamı:',36,WH,'SemiBold','ms')
c.box(100,540,880,100,fill=DARK,r=20)
mono(c,115,607,'=TOPLA.ÇARPIM((A2:A5="Defter")*B2:B5*C2:C5)',30,OR)
c.text(540,715,'Sonuç: 80',46,OR,'Black','ms')
c.box(70,800,940,400)
c.text(540,875,'2. Aralık boyutu eşit olsun',46,OK,'ExtraBold','ms',maxw=890)
c.text(540,955,'B2:B5 ile C2:C6 olmaz.',38,WH,'SemiBold','ms')
c.text(540,1020,'Excel #DEĞER! hatası verir.',38,WH,'SemiBold','ms')
c.text(540,1130,'İki aralık da aynı satır sayısında.',36,OR,'ExtraBold','ms',maxw=890)
c.save('slide_05_tip.png')

# 6 özet
c=C(6,(150,900))
c.pill(70,50,'ÖZET')
c.text(70,195,'Aklında kalsın',80,WH,'ExtraBold')
for i,(a,b) in enumerate([('TOPLA.ÇARPIM','Çarpar ve toplar, tek formülde.'),
    ('Yardımcı sütun gerekmez','Adet × Fiyat toplamı direkt çıkar.'),
    ('Şart için * kullan','(A2:A5="Defter")*B2:B5*C2:C5'),
    ('Aralıklar aynı boyutta','Yoksa #DEĞER! hatası gelir.')]):
    y=250+i*230; c.box(70,y,940,200); col=OK if i%2 else OR
    c.d.ellipse(s(100,y+42,156,y+98),fill=col); c.text(128,y+82,str(i+1),32,DARK,'ExtraBold','ms')
    c.text(185,y+86,a,38,WH,'ExtraBold',maxw=800)
    if i==2: c.d.text(s(100,y+160),b,font=font(30,'Bold',True),fill=col,anchor='ls')
    else: c.text(100,y+160,b,35,col,'SemiBold',maxw=890)
c.save('slide_06_summary.png')

# 7 CTA
c=C(7,(540,800))
c.text(540,185,'Ek sütunu',84,WH,'Black','ms'); c.text(540,305,'sil!',110,OR,'Black','ms')
c.box(110,370,860,170,fill=OK,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'TOPLA.ÇARPIM lazım olduğunda elinin altında olsun.',30,GR,'Medium','ms',maxw=900)
for i,(a,b) in enumerate([('Paylaş','Toplamı ek sütunla bulan arkadaşına gönder'),('Yorum yaz','Hangi toplamı tek formülle bulurdun?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=OR if i==2 else OK if i==0 else None,ow=3)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
