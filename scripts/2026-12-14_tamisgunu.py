from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, datetime as dt
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
OUT='posts/2026-12-14-tamisgunu-is-gunu/'; os.makedirs(OUT,exist_ok=True)
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: koyu ahududu + buz camgobegi + safran
BGC=(84,5,48); BK=(0,0,0); CY=(92,232,255); AM=(255,188,36); WH=(255,247,250); GR=(238,196,216)
CARD=(116,14,70); LINE=(174,54,112); DARK=(46,0,26); HEAD=(146,24,90)
LOGO=Image.open('assets/logo.png').convert('RGB'); CROP=(40,105,870,1000)

# Ornek hesaplari (Ocak 2027)
A=dt.date(2027,1,1); B=dt.date(2027,1,31); TATIL={dt.date(2027,1,1)}
days=[A+dt.timedelta(i) for i in range((B-A).days+1)]
assert (B-A).days==30
assert sum(d.weekday()<5 and d not in TATIL for d in days)==20       # TAMISGUNU
assert sum(d.weekday()!=6 and d not in TATIL for d in days)==25      # .ULUSL, 11
assert sum(d.weekday()>=5 for d in days)==10
d,n=A,0
while n<10:
    d+=dt.timedelta(1); n+= d.weekday()<5 and d not in TATIL
assert d==dt.date(2027,1,15)                                          # ISGUNU

def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(c,n,glow=(900,150),bg=BGC):
        c.n=n; c.im=Image.new('RGB',(W*S,H*S),bg)
        c.glow(glow[0],glow[1],430,AM,24); c.glow(80,1250,360,CY,16)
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
        assert x>=75,(c.n,parts,total)
        for t,col in parts:
            c.d.text(s(x,y),t,font=f,fill=col,anchor='ls'); x+=c.tw(t,f)
    def pill(c,x,y,t,fill=AM,col=DARK,center=False):
        f=font(26,'ExtraBold'); wd=c.tw(t,f)+44
        if center: x=(W-wd)/2
        c.d.rounded_rectangle(s(x,y,x+wd,y+50),25*S,fill=fill); c.d.text(s(x+22,y+25),t,font=f,fill=col,anchor='lm')
    def logo(c,x,y,w,r=30):
        im=LOGO.crop(CROP); h=round(w*im.height/im.width)
        c.box(x-5,y-5,w+10,h+10,fill=CY,r=r+5)
        im=im.resize((w*S,h*S),Image.LANCZOS); m=Image.new('L',im.size,0)
        ImageDraw.Draw(m).rounded_rectangle([0,0,w*S-1,h*S-1],r*S,fill=255); c.im.paste(im,(x*S,y*S),m)
        return h
    def save(c,name):
        d=c.d
        d.line(s(70,1252,1010,1252),fill=LINE,width=S)
        d.rounded_rectangle(s(70,1272,134,1318),12*S,fill=AM); d.text(s(102,1295),'MD',font=font(25,'ExtraBold'),fill=DARK,anchor='mm')
        d.text(s(150,1295),'@mdegitim',font=font(27,'SemiBold'),fill=WH,anchor='lm')
        d.text(s(1010,1295),f'{c.n} / 7',font=font(26,'SemiBold'),fill=GR,anchor='rm')
        c.im.resize((W,H),Image.LANCZOS).save(OUT+name)

# 1 kapak: buyuk takvim
c=C(1,(940,1050),bg=BK)
c.pill(70,45,'EXCEL • İŞ GÜNÜ HESABI')
c.text(70,188,'İş günlerini hâlâ',76,WH,'ExtraBold')
c.text(70,292,'parmakla mı',100,CY,'Black')
c.text(70,394,'sayıyorsun?',100,CY,'Black')
c.text(70,462,'OCAK 2027',32,AM,'ExtraBold')
c.text(1010,462,'mavi = iş günü  •  sarı = tatil',26,GR,'SemiBold','rs')
cw=134; 
for i,g in enumerate(['Pzt','Sal','Çar','Per','Cum','Cmt','Paz']):
    c.text(71+i*cw+cw/2,512,g,28,GR,'ExtraBold','ms')
for dd in days:
    k=dd.day-1+A.weekday(); col,row=k%7,k//7
    x=74+col*cw; y=530+row*66
    if dd in TATIL: c.box(x,y,cw-8,58,fill=AM,r=14); tc=DARK
    elif dd.weekday()>=5:
        c.box(x,y,cw-8,58,fill=(28,28,30),r=14); tc=(118,110,116)
    else: c.box(x,y,cw-8,58,fill=CY,r=14); tc=DARK
    c.text(x+(cw-8)/2,y+39,str(dd.day),28,tc,'ExtraBold','ms')
c.logo(75,890,310)
c.text(440,1000,'20',150,CY,'Black'); c.text(640,942,'iş günü,',52,WH,'ExtraBold'); c.text(640,1000,'tek formül.',52,AM,'ExtraBold')
c.text(440,1080,'Hafta sonu ve tatil',36,GR,'SemiBold')
c.text(440,1128,'kendiliğinden düşer.',36,GR,'SemiBold')
c.text(440,1212,'Kaydır  →',42,AM,'ExtraBold')
c.save('slide_01_cover.png')

# 2 sorun
c=C(2)
c.pill(70,60,'SORUN NE?')
c.text(70,210,'Tarih çıkarmak',84,WH,'ExtraBold'); c.text(70,310,'iş günü vermez',84,CY,'Black')
c.box(70,365,940,215,fill=DARK,outline=LINE)
c.d.rounded_rectangle(s(82,377,998,447),14*S,fill=HEAD)
c.text(305,424,'A  Başlangıç',34,WH,'ExtraBold','ms'); c.text(775,424,'B  Bitiş',34,WH,'ExtraBold','ms')
c.text(305,535,'01.01.2027',50,WH,'Bold','ms'); c.text(775,535,'31.01.2027',50,WH,'Bold','ms')
c.box(70,615,940,135,fill=DARK,outline=AM,ow=4)
c.text(110,700,'=B2-A2',52,WH,mono=True); c.text(970,710,'30',80,AM,'Black','rs')
c.logo(650,800,355)
c.text(70,870,'Bu 30 günün',50,WH,'ExtraBold'); c.text(70,932,'içinde hafta',50,WH,'ExtraBold'); c.text(70,994,'sonu ve tatil',50,WH,'ExtraBold'); c.text(70,1056,'de var.',50,WH,'ExtraBold')
c.text(70,1135,'Gerçek iş günü: 20',44,CY,'ExtraBold')
c.text(70,1205,'Formül sırada  →',34,GR,'SemiBold')
c.save('slide_02_problem.png')

# 3 ana bilgi
c=C(3,(150,200))
c.pill(70,60,'FORMÜL',CY,DARK)
c.text(70,215,'TAMİŞGÜNÜ',104,WH,'Black')
c.text(70,285,'iki tarih arasındaki iş günlerini sayar',36,GR,'SemiBold')
c.box(60,330,960,150,fill=DARK,outline=CY,ow=4)
c.rich(420,[('=TAMİŞGÜNÜ(',WH),('A2',CY),(';',WH),('B2',AM),(';',WH),('D2:D10',GR),(')',WH)],44)
for i,(k,a,col) in enumerate([('A2','Başlangıç tarihi',CY),('B2','Bitiş tarihi',AM),('D2:D10','Tatil listesi (isteğe bağlı)',GR)]):
    y=515+i*135; c.box(70,y,940,115)
    c.text(200,y+75,k,48,col,'Black','ms',maxw=250); c.text(355,y+73,a,40,WH,'Bold')
for i,t in enumerate(['Cumartesi ve Pazar otomatik düşer.','Başlangıç ve bitiş günü de sayılır.','Tatilleri listeye sen yazarsın.']):
    y=975+i*72
    c.d.ellipse(s(80,y-24,104,y),fill=AM); c.text(128,y,t,38,WH,'SemiBold')
c.text(70,1210,'Excel 2016, 2019, 2021, 2024 ve Microsoft 365',28,GR,'Medium')
c.save('slide_03_main_info.png')

# 4 ornek
c=C(4,(900,1100))
c.pill(70,50,'ÖRNEK',CY,DARK)
c.text(70,190,'Ocak 2027',84,WH,'ExtraBold')
c.box(70,230,940,205,fill=DARK,outline=LINE)
c.d.rounded_rectangle(s(82,242,998,310),14*S,fill=HEAD)
for x,h,v in [(225,'A  Başlangıç','01.01.2027'),(540,'B  Bitiş','31.01.2027'),(855,'D  Tatil','01.01.2027')]:
    c.text(x,288,h,32,WH,'ExtraBold','ms'); c.text(x,392,v,42,WH,'Bold','ms')
c.text(70,510,'Kaç iş günü var?',40,CY,'ExtraBold')
c.box(70,535,940,120,fill=DARK,outline=CY,ow=3)
c.text(100,607,'=TAMİŞGÜNÜ(A2;B2;D2:D10)',36,WH,mono=True,maxw=740); c.text(975,625,'20',72,CY,'Black','rs')
c.text(540,715,'31 gün − 10 hafta sonu − 1 tatil = 20',36,GR,'SemiBold','ms')
c.d.line(s(70,765,1010,765),fill=LINE,width=2*S)
c.text(70,845,'10 iş günü sonrası hangi tarih?',40,AM,'ExtraBold')
c.box(70,875,940,200,fill=DARK,outline=AM,ow=3)
c.text(540,945,'=İŞGÜNÜ(A2;10;D2:D10)',40,WH,anchor='ms',mono=True)
c.text(540,1043,'15.01.2027',72,AM,'Black','ms')
c.text(540,1140,'İŞGÜNÜ başlangıç gününü saymaz.',34,WH,'Bold','ms')
c.text(540,1198,'Sayı görürsen hücre biçimini Tarih yap.',32,GR,'Medium','ms')
c.save('slide_04_example.png')

# 5 puf nokta
c=C(5,(540,300))
c.pill(70,60,'PÜF NOKTA')
c.text(70,210,'Cumartesi de mi',84,WH,'ExtraBold'); c.text(70,310,'çalışıyorsun?',84,AM,'Black')
c.text(70,385,'TAMİŞGÜNÜ.ULUSL ile tatil gününü seç:',36,GR,'SemiBold')
c.box(60,420,960,200,fill=DARK,outline=CY,ow=4)
c.rich(497,[('=TAMİŞGÜNÜ.ULUSL(',WH)],46)
c.rich(575,[('A2',CY),(';B2;',WH),('11',AM),(';D2:D10)',WH)],46)
c.text(540,685,'11 = yalnız Pazar tatil',46,AM,'ExtraBold','ms')
for x,h,val,col,t in [(70,'TAMİŞGÜNÜ','20',CY,'Cmt + Paz tatil'),(550,'.ULUSL ve 11','25',AM,'yalnız Paz tatil')]:
    c.box(x,725,460,290,fill=DARK,outline=col,ow=4)
    c.text(x+230,788,h,36,col,'ExtraBold','ms'); c.text(x+230,925,val,128,WH,'Black','ms'); c.text(x+230,983,t,32,GR,'SemiBold','ms')
c.box(70,1045,940,125)
c.text(540,1098,'Diğer kodlar: 1 = Cmt + Paz (varsayılan)',32,WH,'SemiBold','ms')
c.text(540,1145,'7 = Cuma + Cmt',32,WH,'SemiBold','ms')
c.text(540,1218,'.ULUSL sürümü Excel 2010 ve sonrasında var.',28,GR,'Medium','ms')
c.save('slide_05_tip.png')

# 6 ozet
c=C(6,(150,900))
c.pill(70,50,'ÖZET',CY,DARK)
c.text(70,195,'Aklında kalsın',84,WH,'ExtraBold')
for i,(a,b,m) in enumerate([('İş günü say','=TAMİŞGÜNÜ(A2;B2;D2:D10)',True),('Teslim tarihi bul','=İŞGÜNÜ(A2;10;D2:D10)',True),
    ('Cumartesi çalışılıyorsa','=TAMİŞGÜNÜ.ULUSL(A2;B2;11;D2:D10)',True),('Formülü kopyalayacaksan','Tatil aralığını sabitle: $D$2:$D$10',False)]):
    y=250+i*215; c.box(70,y,940,188)
    col=AM if i%2 else CY
    c.d.ellipse(s(100,y+38,156,y+94),fill=col); c.text(128,y+78,str(i+1),32,DARK,'ExtraBold','ms')
    c.text(185,y+82,a,46,WH,'ExtraBold',maxw=800); c.text(100,y+152,b,34,col,'SemiBold',mono=m,maxw=890)
c.text(540,1180,'Resmî ve dinî tatilleri listeye her yıl güncelle.',32,GR,'Medium','ms')
c.save('slide_06_summary.png')

# 7 CTA
c=C(7,(540,800))
c.text(540,185,'Gün saymayı',92,WH,'Black','ms'); c.text(540,305,"Excel'e bırak!",100,CY,'Black','ms')
c.box(110,370,860,170,fill=AM,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'Termin ve izin planlarken elinin altında olsun.',34,GR,'Medium','ms')
for i,(a,b) in enumerate([('Paylaş','Teslim tarihi takip eden arkadaşına gönder'),('Yorum yaz','Senin iş yerinde Cumartesi çalışılıyor mu?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=AM if i==2 else CY if i==0 else None,ow=3)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
