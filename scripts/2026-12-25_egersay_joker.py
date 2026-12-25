from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
OUT='posts/2026-12-25-egersay-joker/'; os.makedirs(OUT,exist_ok=True)
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: koyu patlıcan-vişne / bal sarısı / buz turkuazı
BGC=(44,14,34); BK=(0,0,0); OR=(255,184,48); OK=(90,230,215); WH=(252,246,250); GR=(204,178,198)
CARD=(72,27,58); LINE=(120,62,100); DARK=(24,6,18); HEAD=(96,40,78); RED=(255,100,120)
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

# 1 kapak: dev yıldız + sola dayalı alt metin
c=C(1,(760,420),bg=BK)
c.logo(70,60,150,18)
c.pill(560,70,'EXCEL • EĞERSAY',OK,DARK)
c.d.text(s(760,640),'*',font=font(900,'Black'),fill=OR,anchor='mm')
c.text(70,930,'Yarısını yaz,',112,WH,'Black')
c.text(70,1060,'tamamını say.',112,OR,'Black')
c.text(70,1150,'EĞERSAY + joker karakter',40,OK,'ExtraBold')
c.save('slide_01_cover.png')

# 2 sorun
c=C(2)
c.pill(70,60,'SORUN NE?',OK,DARK)
c.text(70,215,'Tam eşleşme',82,WH,'ExtraBold'); c.text(70,315,'yetmiyor mu?',82,OR,'Black')
for i,t in enumerate(['"Kalem" yazarsan yalnızca\ntam "Kalem" sayılır.','"Kırmızı Kalem" ve\n"Kalem Kutusu" sayılmaz.','Sonuç 0 çıkar.']):
    y=500+i*200; c.d.ellipse(s(75,y-30,105,y),fill=RED)
    for j,l in enumerate(t.split('\n')): c.text(130,y+j*52,l,38,WH,'Bold',maxw=520)
c.logo(680,500,330)
c.text(540,1200,'Çözüm: joker karakter *',48,OR,'ExtraBold','ms')
c.save('slide_02_problem.png')

# 3 ana bilgi
c=C(3,(950,100))
c.pill(70,50,'NASIL ÇALIŞIR?')
c.text(70,205,'Üç joker karakter',72,WH,'ExtraBold')
c.box(70,260,940,150,fill=DARK,outline=OR,ow=4)
mono(c,100,355,'=EĞERSAY(A2:A7;"*Kalem*")',40,OR,maxw=880)
for i,(k,t,col) in enumerate([('*','Sınırsız sayıda karakter',OR),('?','Tam 1 karakter',OK),('~','Jokeri düz karaktere çevirir',OR)]):
    y=460+i*190; c.box(70,y,940,160,outline=col,ow=3)
    c.d.rounded_rectangle(s(105,y+25,215,y+135),24*S,fill=col)
    c.d.text(s(160,y+95-(22 if k=='~' else 0)),k,font=font(80,'Black'),fill=DARK,anchor='mm')
    c.text(250,y+95,t,36,WH,'ExtraBold',maxw=730)
c.text(540,1100,'"Kalem*"  ile başlayan',36,GR,'SemiBold','ms')
c.text(540,1160,'"*Kalem"  ile biten    "*Kalem*"  içeren',34,GR,'SemiBold','ms',maxw=900)
c.save('slide_03_main_info.png')

# 4 örnek
c=C(4,(150,1100))
c.pill(70,50,'ÖRNEK',OK,DARK)
c.text(70,195,'İçinde Kalem geçenler',66,WH,'ExtraBold')
rows=[('Kırmızı Kalem',1),('Mavi Kalem',1),('Defter A4',0),('Kalem Kutusu',1),('Silgi',0),('Kalemtraş',1)]
x=70; y=250; rh=80; Wd=560
c.box(x,y,Wd,rh*7,fill=DARK,outline=LINE,r=20)
c.d.rounded_rectangle(s(x+3,y+3,x+Wd-3,y+rh),18*S,fill=HEAD,corners=(True,True,False,False))
c.text(x+Wd/2,y+54,'Ürün (A)',32,GR,'ExtraBold','ms')
for i,(n,m) in enumerate(rows):
    yy=y+rh*(i+1); c.d.line(s(x+3,yy,x+Wd-3,yy),fill=LINE,width=S)
    if m: c.d.rounded_rectangle(s(x+8,yy+6,x+Wd-8,yy+rh-6),12*S,fill=CARD,outline=OR,width=3*S)
    c.text(x+30,yy+54,n,34,OR if m else WH,'ExtraBold' if m else 'Bold',maxw=500)
c.box(670,250,340,rh*7,fill=CARD,outline=OK,ow=3)
c.text(840,400,'Sonuç',34,GR,'ExtraBold','ms'); c.text(840,570,'4',200,OK,'Black','ms')
c.text(840,640,'ürün bulundu',30,GR,'Medium','ms')
c.box(70,860,940,170,fill=DARK,outline=OR,ow=3)
c.text(100,915,'D2 hücresine yaz:',30,GR,'Medium')
mono(c,100,990,'=EĞERSAY(A2:A7;"*Kalem*")',40,OR,maxw=880)
c.box(70,1070,940,130,fill=CARD)
c.text(540,1150,'"Kalem*" yazsaydık: 2',44,OK,'ExtraBold','ms',maxw=900)
c.save('slide_04_example.png')

# 5 püf
c=C(5,(540,300))
c.pill(70,50,'PÜF NOKTA',OK,DARK)
c.text(70,190,'İki kritik',76,WH,'ExtraBold'); c.text(70,285,'nokta',76,OR,'Black')
c.box(70,360,940,400)
c.text(540,435,'1. Kelime hücredeyse',46,OK,'ExtraBold','ms',maxw=890)
c.text(540,510,'Jokeri & ile hücreye bağla.',36,WH,'SemiBold','ms')
c.text(540,565,'D1\'i değiştir, sonuç güncellensin.',36,WH,'SemiBold','ms')
c.box(100,610,880,100,fill=DARK,r=20)
mono(c,120,676,'=EĞERSAY(A2:A7;"*"&D1&"*")',34,OR,maxw=840)
c.box(70,800,940,400)
c.text(540,875,'2. Gerçek ? veya * ara',46,OK,'ExtraBold','ms',maxw=890)
c.text(540,950,'Önüne ~ koy: içinde ? geçenleri say.',34,WH,'SemiBold','ms',maxw=890)
c.box(100,990,880,100,fill=DARK,r=20)
mono(c,120,1056,'=EĞERSAY(A2:A7;"*~?*")',34,OR,maxw=840)
c.text(540,1150,'Tüm Excel sürümlerinde çalışır.',32,GR,'Medium','ms')
c.save('slide_05_tip.png')

# 6 özet
c=C(6,(150,900))
c.pill(70,50,'ÖZET')
c.text(70,195,'Aklında kalsın',80,WH,'ExtraBold')
for i,(a,b) in enumerate([('* sınırsız, ? tam 1 karakter','~ jokeri düz karakter yapar.'),
    ('"*Kalem*" içinde Kalem geçeni sayar','Başı için "Kalem*", sonu için "*Kalem".'),
    ('"*"&D1&"*" ile hücreye bağla','Aranan kelimeyi tek yerden değiştir.'),
    ('Aynı jokerler başka yerde de','ETOPLA, ÇOKETOPLA, DÜŞEYARA, KAÇINCI.')]):
    y=250+i*230; c.box(70,y,940,200); col=OK if i%2 else OR
    c.d.ellipse(s(100,y+42,156,y+98),fill=col); c.text(128,y+82,str(i+1),32,DARK,'ExtraBold','ms')
    c.text(185,y+86,a,33,WH,'ExtraBold',maxw=800)
    c.text(100,y+160,b,33,col,'SemiBold',maxw=890)
c.save('slide_06_summary.png')

# 7 CTA
c=C(7,(540,800))
c.text(540,185,'Yarısı',90,WH,'Black','ms'); c.text(540,305,'yeter!',110,OR,'Black','ms')
c.box(110,370,860,170,fill=OK,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'Joker karakterler lazım olduğunda elinin altında olsun.',29,GR,'Medium','ms',maxw=900)
for i,(a,b) in enumerate([('Paylaş','Tek tek sayan arkadaşına gönder'),('Yorum yaz','Hangi kelimeyi saydırırdın?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=OR if i==2 else OK if i==0 else None,ow=3)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
