from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
OUT='posts/2026-12-15-metinbirlestir/'; os.makedirs(OUT,exist_ok=True)
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: koyu civit + elma yesili + kum bej
BGC=(22,24,92); BK=(0,0,0); GN=(158,232,92); SD=(240,214,168); WH=(246,247,255); GR=(184,190,238)
CARD=(34,38,128); LINE=(76,82,176); DARK=(10,12,58); HEAD=(50,56,152); EMP=(18,20,70)
LOGO=Image.open('assets/logo.png').convert('RGB'); CROP=(40,105,870,1000)

# Veri ve dogrulama (Excel mantiginin Python karsiligi)
names=['Ayşe','Mehmet','','Zeynep','Ali']; cities=['Ankara','İzmir','','Ankara','Ankara']
R1=', '.join(n for n in names if n)                     # DOGRU: bos hucreler atlanir
R2=', '.join(names)                                     # YANLIS: bos hucre de ayraclanir
R3=', '.join(n for n,c in zip(names,cities) if c=='Ankara')
assert R1=='Ayşe, Mehmet, Zeynep, Ali'
assert R2=='Ayşe, Mehmet, , Zeynep, Ali'
assert R3=='Ayşe, Zeynep, Ali'
amp=names[0]+', '+names[1]+', '+names[2]+', '+names[3]+', '+names[4]
assert amp==R2   # & ile birlestirme bos hucrede cift virgul uretir

def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(c,n,glow=(900,150),bg=BGC):
        c.n=n; c.im=Image.new('RGB',(W*S,H*S),bg)
        c.glow(glow[0],glow[1],430,GN,22); c.glow(80,1250,360,SD,14)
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
    def pill(c,x,y,t,fill=GN,col=DARK):
        f=font(26,'ExtraBold'); wd=c.tw(t,f)+44
        c.d.rounded_rectangle(s(x,y,x+wd,y+50),25*S,fill=fill); c.d.text(s(x+22,y+25),t,font=f,fill=col,anchor='lm')
    def logo(c,x,y,w,r=30):
        im=LOGO.crop(CROP); h=round(w*im.height/im.width)
        c.box(x-5,y-5,w+10,h+10,fill=GN,r=r+5)
        im=im.resize((w*S,h*S),Image.LANCZOS); m=Image.new('L',im.size,0)
        ImageDraw.Draw(m).rounded_rectangle([0,0,w*S-1,h*S-1],r*S,fill=255); c.im.paste(im,(x*S,y*S),m)
        return h
    def save(c,name):
        d=c.d
        d.line(s(70,1252,1010,1252),fill=LINE,width=S)
        d.rounded_rectangle(s(70,1272,134,1318),12*S,fill=GN); d.text(s(102,1295),'MD',font=font(25,'ExtraBold'),fill=DARK,anchor='mm')
        d.text(s(150,1295),'@mdegitim',font=font(27,'SemiBold'),fill=WH,anchor='lm')
        d.text(s(1010,1295),f'{c.n} / 7',font=font(26,'SemiBold'),fill=GR,anchor='rm')
        c.im.resize((W,H),Image.LANCZOS).save(OUT+name)

# 1 kapak: liste -> tek hucre
c=C(1,(940,1050),bg=BK)
c.pill(70,45,'EXCEL • METİN BİRLEŞTİR')
c.text(70,188,'Listeyi virgülle',76,WH,'ExtraBold')
c.text(70,292,'elle mi',100,GN,'Black')
c.text(70,394,'yazıyorsun?',100,GN,'Black')
for i,n in enumerate(names):
    y=490+i*70
    c.box(70,y,300,60,fill=(30,32,110) if n else EMP,r=14,outline=LINE,ow=2)
    if n: c.text(100,y+43,n,36,WH,'ExtraBold')
c.text(430,640,'→',100,SD,'Black','ls')
c.box(530,490,480,300,fill=GN,r=30)
c.text(560,580,R1.split(', ')[0]+', '+R1.split(', ')[1]+',',44,DARK,'Black')
c.text(560,640,R1.split(', ')[2]+', '+R1.split(', ')[3],44,DARK,'Black')
c.text(560,740,'tek hücre, tek formül',30,DARK,'ExtraBold')
c.logo(75,880,280)
c.text(440,1000,'Boş hücreler',44,WH,'ExtraBold'); c.text(440,1058,'kendiliğinden atlanır.',44,GN,'ExtraBold')
c.text(440,1160,'Kaydır  →',42,SD,'ExtraBold')
c.save('slide_01_cover.png')

# 2 sorun
c=C(2)
c.pill(70,60,'SORUN NE?')
c.text(70,210,'& ile birleştirmek',80,WH,'ExtraBold'); c.text(70,305,'hem uzun hem hatalı',80,GN,'Black')
c.box(70,360,520,445,fill=DARK,outline=LINE)
c.d.rounded_rectangle(s(82,372,578,432),14*S,fill=HEAD); c.text(330,415,'A  İsim',34,WH,'ExtraBold','ms')
for i,n in enumerate(names):
    y=450+i*70; c.d.line(s(82,y,578,y),fill=LINE,width=S)
    c.text(110,y+48,n if n else '(boş)',36,WH if n else LINE,'Bold')
c.logo(650,372,355)
c.box(70,840,940,120,fill=DARK,outline=LINE)
c.text(100,915,'=A2&", "&A3&", "&A4&", "&A5…',34,WH,mono=True,maxw=890)
c.box(70,985,940,125,fill=DARK,outline=SD,ow=4)
c.text(110,1062,R2,46,SD,'Black',maxw=880)
c.text(70,1175,'Boş hücre yüzünden çift virgül çıktı.',36,GR,'SemiBold')
c.save('slide_02_problem.png')

# 3 ana bilgi
c=C(3,(150,200))
c.pill(70,60,'FORMÜL',SD,DARK)
c.text(70,215,'METİNBİRLEŞTİR',92,WH,'Black')
c.text(70,285,'aralıktaki metinleri tek hücrede toplar',34,GR,'SemiBold')
c.box(60,330,960,150,fill=DARK,outline=GN,ow=4)
c.rich(420,[('=METİNBİRLEŞTİR(',WH),('", "',GN),(';',WH),('DOĞRU',SD),(';',WH),('A2:A6',GR),(')',WH)],34)
for i,(k,a,col) in enumerate([('", "','Araya girecek ayraç',GN),('DOĞRU','Boş hücreleri atla',SD),('A2:A6','Birleşecek aralık',GR)]):
    y=515+i*135; c.box(70,y,940,115)
    c.text(110,y+74,k,44,col,'Black',maxw=250,mono=(i==0)); c.text(370,y+73,a,40,WH,'Bold')
for i,t in enumerate(['YANLIŞ yazarsan boşlar da ayraçlanır.','Ayraç yerine " - " veya "; " yazabilirsin.','Sonuç en çok 32.767 karakter olur.']):
    y=975+i*72
    c.d.ellipse(s(80,y-24,104,y),fill=SD); c.text(128,y,t,36,WH,'SemiBold')
c.text(70,1210,'Excel 2019, 2021, 2024 ve Microsoft 365',30,GR,'Medium')
c.save('slide_03_main_info.png')

# 4 ornek
c=C(4,(900,1100))
c.pill(70,50,'ÖRNEK',SD,DARK)
c.text(70,190,'Aynı liste, tek formül',72,WH,'ExtraBold')
c.box(70,230,940,100,fill=DARK,outline=GN,ow=3)
c.text(540,297,'=METİNBİRLEŞTİR(", ";DOĞRU;A2:A6)',34,WH,anchor='ms',mono=True,maxw=900)
c.text(70,400,'DOĞRU',44,GN,'Black'); c.text(70,452,'boş hücre atlanır',34,GR,'SemiBold')
c.box(70,480,940,110,fill=GN,r=28); c.text(540,552,R1,46,DARK,'Black','ms',maxw=900)
c.d.line(s(70,650,1010,650),fill=LINE,width=2*S)
c.text(70,730,'YANLIŞ',44,SD,'Black'); c.text(70,782,'boş hücre de ayraçlanır',34,GR,'SemiBold')
c.box(70,810,940,110,fill=SD,r=28); c.text(540,882,R2,46,DARK,'Black','ms',maxw=900)
c.text(540,1040,'İsim listesi, e-posta, etiket, ürün kodu…',36,WH,'Bold','ms')
c.text(540,1100,'Hepsini tek hücreye dökmek için aynı formül.',34,GR,'SemiBold','ms')
c.text(540,1190,'Sonucu hücre biçimi Genel iken kontrol et.',30,GR,'Medium','ms')
c.save('slide_04_example.png')

# 5 puf nokta
c=C(5,(540,300))
c.pill(70,60,'PÜF NOKTA')
c.text(70,210,'Sadece Ankara',84,WH,'ExtraBold'); c.text(70,310,'olanları birleştir',84,SD,'Black')
c.box(60,360,960,130,fill=DARK,outline=GN,ow=4)
c.rich(412,[('=METİNBİRLEŞTİR(", ";DOĞRU;',WH)],34)
c.rich(462,[('EĞER(B2:B6="Ankara";A2:A6;""))',GN)],34)
c.box(70,520,520,360,fill=DARK,outline=LINE)
c.d.rounded_rectangle(s(82,532,578,592),14*S,fill=HEAD); c.text(205,575,'A  İsim',30,WH,'ExtraBold','ms'); c.text(460,575,'B  Şehir',30,WH,'ExtraBold','ms')
for i,(n,ct) in enumerate(zip(names,cities)):
    y=592+i*56; c.d.line(s(82,y,578,y),fill=LINE,width=S)
    col=GN if ct=='Ankara' else GR
    c.text(110,y+40,n if n else '(boş)',32,col if n else LINE,'Bold'); c.text(335,y+40,ct,32,col,'Bold')
c.text(790,640,'Sonuç',36,GR,'ExtraBold','ms')
c.box(620,670,390,210,fill=GN,r=28); c.text(815,745,'Ayşe,',46,DARK,'Black','ms'); c.text(815,805,'Zeynep, Ali',46,DARK,'Black','ms')
c.box(70,930,940,230)
c.text(540,990,'Excel 2021 ve 365: Enter yeterli.',38,WH,'Bold','ms')
c.text(540,1045,'Excel 2019: Ctrl + Shift + Enter ile gir.',38,SD,'ExtraBold','ms')
c.text(540,1115,'EĞER dizi döndürdüğü için bu fark var.',32,GR,'Medium','ms')
c.save('slide_05_tip.png')

# 6 ozet
c=C(6,(150,900))
c.pill(70,50,'ÖZET',SD,DARK)
c.text(70,195,'Aklında kalsın',84,WH,'ExtraBold')
for i,(a,b) in enumerate([('Listeyi tek hücreye','=METİNBİRLEŞTİR(", ";DOĞRU;A2:A6)'),('Şarta göre birleştir','…;DOĞRU;EĞER(B2:B6="Ankara";A2:A6;""))'),
    ('Boşlar da görünsün','=METİNBİRLEŞTİR(", ";YANLIŞ;A2:A6)'),('Sürüm','Excel 2019, 2021, 2024 ve Microsoft 365')]):
    y=250+i*215; c.box(70,y,940,188)
    col=SD if i%2 else GN
    c.d.ellipse(s(100,y+38,156,y+94),fill=col); c.text(128,y+78,str(i+1),32,DARK,'ExtraBold','ms')
    c.text(185,y+82,a,46,WH,'ExtraBold',maxw=800); c.text(100,y+152,b,29 if i!=3 else 32,col,'SemiBold',mono=(i!=3),maxw=890)
c.text(540,1180,'Excel 2016 ve öncesinde bu işlev yok.',32,GR,'Medium','ms')
c.save('slide_06_summary.png')

# 7 CTA
c=C(7,(540,800))
c.text(540,185,'Virgülle elle yazmayı',84,WH,'Black','ms'); c.text(540,305,'bırak!',110,GN,'Black','ms')
c.box(110,370,860,170,fill=SD,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'Liste birleştirirken elinin altında olsun.',34,GR,'Medium','ms')
for i,(a,b) in enumerate([('Paylaş','Listeleri elle birleştiren arkadaşına gönder'),('Yorum yaz','Sen bu formülü hangi listede kullanırdın?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=GN if i==2 else SD if i==0 else None,ow=3)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
