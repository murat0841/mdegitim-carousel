from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
OUT='posts/2026-12-11-alttoplam/'; os.makedirs(OUT,exist_ok=True)
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: koyu hardal + gul pembesi + akuamarin
BGC=(66,52,0); BK=(0,0,0); PK=(255,142,178); AQ=(112,240,214); WH=(255,253,244); GR=(222,210,165)
CARD=(92,74,6); LINE=(148,122,28); DARK=(34,26,0); HEAD=(118,96,12)
LOGO=Image.open('assets/logo.png').convert('RGB')
def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(c,n,glow=(900,150),bg=BGC):
        c.n=n; c.im=Image.new('RGB',(W*S,H*S),bg)
        c.glow(glow[0],glow[1],430,PK,30); c.glow(80,1250,360,AQ,18)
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
    def rich(c,y,parts,sz):
        f=font(sz,'Bold',True); total=sum(c.tw(t,f) for t,_ in parts); x=(W-total)/2
        assert x>=60,(c.n,parts,total)
        for t,col in parts:
            c.d.text(s(x,y),t,font=f,fill=col,anchor='ls'); x+=c.tw(t,f)
    def pill(c,x,y,t,fill=PK,col=DARK,center=False):
        f=font(26,'ExtraBold'); wd=c.tw(t,f)+44
        if center: x=(W-wd)/2
        c.d.rounded_rectangle(s(x,y,x+wd,y+50),25*S,fill=fill); c.d.text(s(x+22,y+25),t,font=f,fill=col,anchor='lm')
    def mark(c,x,y,col,ok=True):
        c.d.ellipse(s(x-28,y-28,x+28,y+28),fill=col)
        if ok: c.d.line(s(x-13,y+1,x-3,y+11,x+14,y-10),fill=DARK,width=7*S,joint='curve')
        else:
            c.d.line(s(x-10,y-10,x+10,y+10),fill=DARK,width=7*S); c.d.line(s(x-10,y+10,x+10,y-10),fill=DARK,width=7*S)
    def logo(c,x,y,w,crop,r=30):
        im=LOGO.crop(crop); h=round(w*im.height/im.width)
        c.box(x-5,y-5,w+10,h+10,fill=AQ,r=r+5)
        im=im.resize((w*S,h*S),Image.LANCZOS); m=Image.new('L',im.size,0)
        ImageDraw.Draw(m).rounded_rectangle([0,0,w*S-1,h*S-1],r*S,fill=255); c.im.paste(im,(x*S,y*S),m)
        return h
    def save(c,name):
        d=c.d
        d.line(s(70,1252,1010,1252),fill=LINE,width=S)
        d.rounded_rectangle(s(70,1272,134,1318),12*S,fill=PK); d.text(s(102,1295),'MD',font=font(25,'ExtraBold'),fill=DARK,anchor='mm')
        d.text(s(150,1295),'@mdegitim',font=font(27,'SemiBold'),fill=WH,anchor='lm')
        d.text(s(1010,1295),f'{c.n} / 7',font=font(26,'SemiBold'),fill=GR,anchor='rm')
        c.im.resize((W,H),Image.LANCZOS).save(OUT+name)

DATA=[(2,'İzmir','400'),(3,'Ankara','250'),(4,'İzmir','300'),(5,'Bursa','150'),(6,'Ankara','100')]
def table(c,x,y,w,rows,rh=58,filt=False):
    c.box(x,y,w,rh*(len(rows)+1)+20,fill=DARK,r=22,outline=LINE)
    c.d.rounded_rectangle(s(x+10,y+10,x+w-10,y+10+rh),12*S,fill=HEAD)
    base=y+10+int(rh*.68)
    c.text(x+110,base,'A  Şehir',28,WH,'ExtraBold'); c.text(x+w-34,base,'B  Tutar',28,WH,'ExtraBold','rs')
    if filt:  # filtre simgesi
        fx,fy=x+270,y+10+rh/2
        c.d.polygon(s(fx-14,fy-12,fx+14,fy-12,fx+3,fy+1,fx+3,fy+14,fx-3,fy+10,fx-3,fy+1),fill=AQ)
    for i,(n,a,b) in enumerate(rows):
        base=y+10+rh*(i+1)+int(rh*.68)
        c.text(x+34,base,str(n),26,AQ if filt else GR,'SemiBold')
        c.text(x+110,base,a,31,WH,'SemiBold'); c.text(x+w-34,base,b,31,WH,'SemiBold','rs')
    return rh*(len(rows)+1)+20

# 1 kapak: ortali, ust kanca + iki dev sonuc karsilastirmasi
c=C(1,(540,640),bg=BK)
c.pill(0,55,'EXCEL • ALTTOPLAM',AQ,DARK,center=True)
c.text(540,205,'Filtreledin ama',74,WH,'ExtraBold','ms')
c.text(540,325,'toplam değişmedi mi?',88,PK,'Black','ms')
c.text(540,395,'Listede yalnız İzmir görünüyor: 400 + 300',34,GR,'SemiBold','ms')
for x,fn,val,col,ok in [(60,'TOPLA','1200',PK,False),(560,'ALTTOPLAM','700',AQ,True)]:
    c.box(x,445,460,300,fill=DARK,r=36,outline=col,ow=5)
    c.text(x+230,515,fn,42,col,'ExtraBold','ms')
    c.text(x+230,665,val,150,WH,'Black','ms')
    c.mark(x+230,745,col,ok)
c.logo(70,825,370,(40,105,870,1000))
c.text(520,925,'Doğru toplam',52,WH,'ExtraBold')
c.text(520,990,'tek formülde.',52,AQ,'ExtraBold')
c.text(520,1070,'Filtre değişince',34,GR,'Medium')
c.text(520,1115,'sonuç da değişir.',34,GR,'Medium')
c.text(520,1210,'Kaydır  →',42,PK,'ExtraBold')
c.save('slide_01_cover.png')

# 2 sorun
c=C(2)
c.pill(70,60,'SORUN NE?')
c.text(70,200,'TOPLA, gizlenen',72,WH,'ExtraBold'); c.text(70,285,'satırı da toplar',72,PK,'ExtraBold')
c.text(70,365,'Filtre: yalnız İzmir',34,AQ,'Bold')
table(c,70,390,940,[DATA[0],DATA[2]],rh=70,filt=True)
c.box(70,630,940,120,fill=DARK,outline=PK,ow=3)
c.text(105,706,'=TOPLA(B2:B6)',40,WH,mono=True); c.text(975,710,'1200',56,PK,'Black','rs')
c.logo(615,800,390,(40,105,870,1000))
c.text(70,880,'Ekrandaki',52,WH,'ExtraBold'); c.text(70,945,'toplam 700,',52,AQ,'ExtraBold')
c.text(70,1035,'formül 1200',52,WH,'ExtraBold'); c.text(70,1100,'diyor.',52,PK,'ExtraBold')
c.text(70,1190,'Çözüm sırada  →',34,GR,'SemiBold')
c.save('slide_02_problem.png')

# 3 ana bilgi
c=C(3,(150,200))
c.pill(70,60,'FORMÜL',AQ,DARK)
c.text(70,205,'ALTTOPLAM yaz',80,WH,'ExtraBold')
c.box(60,265,960,160,fill=DARK,outline=AQ,ow=4)
c.rich(365,[('=ALTTOPLAM(',WH),('9',PK),(';',WH),('B2:B6',AQ),(')',WH)],56)
for x,k,a,col in [(60,'9','işlem numarası (TOPLA)',PK),(550,'B2:B6','toplanacak aralık',AQ)]:
    c.box(x,455,470,150); c.text(x+235,525,k,56,col,'Black','ms'); c.text(x+235,576,a,30,WH,'SemiBold','ms',maxw=440)
c.text(70,675,'Sık kullanılan numaralar',38,WH,'ExtraBold')
c.box(60,700,960,390,fill=DARK,outline=LINE)
c.text(100,760,'İşlem',30,GR,'ExtraBold'); c.text(690,760,'Numara',30,PK,'ExtraBold','ms'); c.text(890,760,'veya',30,AQ,'ExtraBold','ms')
for i,(a,b,d) in enumerate([('TOPLA','9','109'),('ORTALAMA','1','101'),('MAK','4','104'),('MİN','5','105')]):
    y=835+i*75
    c.d.line(s(90,y-52,990,y-52),fill=LINE,width=S)
    c.text(100,y,a,36,WH,'Bold'); c.text(690,y,b,40,PK,'ExtraBold','ms'); c.text(890,y,d,40,AQ,'ExtraBold','ms')
c.text(540,1150,'100’lü numaralar, elle gizlenen satırı da atlar.',32,WH,'SemiBold','ms')
c.text(540,1210,'Excel 2016, 2019, 2021, 2024 ve Microsoft 365',30,GR,'Medium','ms')
c.save('slide_03_main_info.png')

# 4 ornek
c=C(4,(900,1100))
c.pill(70,50,'ÖRNEK',AQ,DARK)
c.text(70,180,'Filtreyle toplam',70,WH,'ExtraBold')
c.text(70,240,'Filtre yokken',34,GR,'Bold')
table(c,70,260,940,DATA,rh=54)
def result(y,val,col):
    c.box(70,y,940,100,fill=DARK,outline=col,ow=3)
    c.text(105,y+63,'=ALTTOPLAM(9;B2:B6)',36,WH,mono=True); c.text(975,y+70,val,56,col,'Black','rs')
result(620,'1200',PK)
c.text(70,790,'İzmir filtrelenince',34,AQ,'Bold')
table(c,70,810,940,[DATA[0],DATA[2]],rh=60,filt=True)
result(1030,'700',AQ)
c.text(540,1200,'Aynı formül, yalnız görünen satırlar.',36,WH,'Bold','ms')
c.save('slide_04_example.png')

# 5 puf nokta
c=C(5,(540,300))
c.pill(70,60,'PÜF NOKTA')
c.text(70,200,'9 mu, 109 mu?',90,WH,'ExtraBold')
c.text(70,275,'Fark, elle gizlenen satırda çıkar.',36,PK,'Bold')
c.text(70,350,'Filtre yok. 3. satır (250) sağ tık > Gizle:',32,GR,'SemiBold')
table(c,70,375,940,[DATA[0],DATA[2],DATA[3],DATA[4]],rh=60)
for x,fn,val,col,t in [(70,'ALTTOPLAM(9;…)','1200',PK,'gizliyi de sayar'),(550,'ALTTOPLAM(109;…)','950',AQ,'gizliyi saymaz')]:
    c.box(x,720,460,280,fill=DARK,outline=col,ow=4)
    c.text(x+230,785,fn,34,col,'ExtraBold','ms'); c.text(x+230,910,val,110,WH,'Black','ms'); c.text(x+230,970,t,32,GR,'SemiBold','ms')
c.box(70,1040,940,170,fill=CARD)
c.text(540,1110,'Filtreyle gizlenen satırı',38,WH,'Bold','ms')
c.text(540,1170,'ikisi de saymaz.',44,AQ,'ExtraBold','ms')
c.save('slide_05_tip.png')

# 6 ozet
c=C(6,(150,900))
c.pill(70,50,'ÖZET',AQ,DARK)
c.text(70,195,'Aklında kalsın',80,WH,'ExtraBold')
for i,(a,b) in enumerate([('Filtreli listede: 9','=ALTTOPLAM(9;B2:B6)'),('Elle gizliyorsan: 109','=ALTTOPLAM(109;B2:B6)'),('Kısayol: Alt + =','Filtreli listede ALTTOPLAM yazar (Windows).'),('Çift sayma yok','İçerideki ALTTOPLAM sonuçlarını atlar.')]):
    y=255+i*215; c.box(70,y,940,188)
    c.d.ellipse(s(100,y+62,164,y+126),fill=PK if i%2==0 else AQ); c.text(132,y+107,str(i+1),36,DARK,'ExtraBold','ms')
    c.text(195,y+80,a,46,WH,'ExtraBold',maxw=790); c.text(195,y+143,b,32,AQ if i<2 else GR,'Medium',mono=i<2,maxw=790)
c.text(540,1185,'Not: 109 gizli satırı atlar, gizli sütunu atlamaz.',32,GR,'Medium','ms')
c.save('slide_06_summary.png')

# 7 CTA
c=C(7,(540,800))
c.text(540,185,'Yanlış toplama',84,WH,'Black','ms'); c.text(540,305,'son ver!',124,PK,'Black','ms')
c.box(110,370,860,170,fill=AQ,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'Rapor hazırlarken elinin altında olsun.',34,GR,'Medium','ms')
for i,(a,b) in enumerate([('Paylaş','Filtreyle rapor hazırlayan arkadaşına gönder'),('Yorum yaz','Sen listelerinde hangi toplamı alıyorsun?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=PK if i==2 else AQ if i==0 else None,ow=3)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
