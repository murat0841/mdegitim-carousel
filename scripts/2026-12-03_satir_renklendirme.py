from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: koyu kahve + bakır + nane + krem
BG=(0,0,0); WINE=(38,25,17); EM=(222,136,80); DE=(86,52,32); GO=(142,226,192); WH=(250,243,230); GR=(192,172,154); RED=(222,136,80); CARD=(58,40,28); LINE=(110,82,62)
import os; os.makedirs('posts/2026-12-03-satir-renklendirme',exist_ok=True)
LOGO=Image.open('assets/logo.png').convert('RGB')
def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(s_,n,glow=(900,150),bg=WINE):
        s_.n=n; s_.im=Image.new('RGB',(W*S,H*S),bg)
        s_.glow(glow[0],glow[1],430,EM,38); s_.glow(80,1250,360,EM,20)
        s_.d=ImageDraw.Draw(s_.im)
        for x in range(0,W,72): s_.d.line(s(x,0,x,H),fill=(50,35,25),width=S) if n!=1 else None
        for y in range(0,H,72): s_.d.line(s(0,y,W,y),fill=(50,35,25),width=S) if n!=1 else None
    def glow(s_,x,y,r,col,a):
        m=Image.new('L',(W//4,H//4),0); ImageDraw.Draw(m).ellipse([(x-r*.6)/4,(y-r*.6)/4,(x+r*.6)/4,(y+r*.6)/4],fill=a)
        m=m.filter(ImageFilter.GaussianBlur(r/9)).resize(s_.im.size,Image.BICUBIC)
        s_.im.paste(Image.new('RGB',s_.im.size,col),(0,0),m)
    def box(s_,x,y,w,h,fill=CARD,r=26,outline=None,ow=2,shadow=True):
        if shadow:
            m=Image.new('L',s_.im.size,0); ImageDraw.Draw(m).rounded_rectangle(s(x,y+14,x+w,y+h+14),r*S,fill=150)
            m=m.filter(ImageFilter.GaussianBlur(18*S)); s_.im.paste((0,0,0),(0,0),m); s_.d=ImageDraw.Draw(s_.im)
        s_.d.rounded_rectangle(s(x,y,x+w,y+h),r*S,fill=fill,outline=outline,width=ow*S)
    def tw(s_,t,f): return s_.d.textlength(t,font=f)/S
    def text(s_,x,y,t,sz,col=WH,w='Bold',anchor='ls',mono=False,maxw=None):
        f=font(sz,w,mono)
        width=s_.tw(t,f); left=x-(width/2 if anchor[0]=='m' else width if anchor[0]=='r' else 0)
        limit=maxw or W-60
        assert left>=40 and left+width<=W-40 and (maxw is None or width<=maxw),(s_.n,t,left,width)
        s_.d.text(s(x,y),t,font=f,fill=col,anchor=anchor)
        return width
    def rich(s_,x,y,parts,sz,mono=True,center=False,w='Bold'):
        f=font(sz,w,mono); total=sum(s_.tw(t,f) for t,_ in parts)
        if center: x=(W-total)/2
        assert x>=40 and x+total<=W-40,(s_.n,parts,total)
        for t,c in parts:
            s_.d.text(s(x,y),t,font=f,fill=c,anchor='ls'); x+=s_.tw(t,f)
    def pill(s_,x,y,t,fill=EM,col=BG):
        f=font(26,'ExtraBold'); wd=s_.tw(t,f)+44
        s_.d.rounded_rectangle(s(x,y,x+wd,y+50),25*S,fill=fill); s_.d.text(s(x+22,y+25),t,font=f,fill=col,anchor='lm')
    def check(s_,x,y,col=EM,ok=True):
        s_.d.ellipse(s(x-26,y-26,x+26,y+26),fill=col)
        if ok: s_.d.line(s(x-12,y+1,x-3,y+10,x+13,y-9),fill=BG,width=6*S,joint='curve')
        else:
            s_.d.line(s(x-9,y-9,x+9,y+9),fill=BG,width=6*S); s_.d.line(s(x-9,y+9,x+9,y-9),fill=BG,width=6*S)
    def logo(s_,x,y,w,h,crop,r=32):
        s_.box(x-5,y-5,w+10,h+10,fill=EM,r=r+5)
        im=LOGO.crop(crop); cw,ch=im.size; assert abs(cw/ch-w/h)<.02,(cw/ch,w/h)
        im=im.resize((w*S,h*S),Image.LANCZOS); m=Image.new('L',im.size,0)
        ImageDraw.Draw(m).rounded_rectangle([0,0,w*S-1,h*S-1],r*S,fill=255); s_.im.paste(im,(x*S,y*S),m)
    def save(s_,name):
        d=s_.d
        d.line(s(70,1252,1010,1252),fill=LINE,width=S)
        d.rounded_rectangle(s(70,1272,134,1318),12*S,fill=EM); d.text(s(102,1295),'MD',font=font(25,'ExtraBold'),fill=BG,anchor='mm')
        d.text(s(150,1295),'@mdegitim',font=font(27,'SemiBold'),fill=WH,anchor='lm')
        d.text(s(1010,1295),f'{s_.n} / 7',font=font(26,'SemiBold'),fill=GR,anchor='rm')
        s_.im.resize((W,H),Image.LANCZOS).save('posts/2026-12-03-satir-renklendirme/'+name)



def table(c,y,rows,hl,rh=86,sz=34,x=50,w=980,head=('A  Görev','B  Sorumlu','C  Tarih','D  Durum'),outline=None):
    c.box(x,y,w,rh*(len(rows)+1)+24,fill=(22,15,10),r=24,outline=outline or LINE)
    cols=[x+30,x+345,x+575,x+805]
    for cx,h in zip(cols,head): c.text(cx,y+62,h,30,GO,'ExtraBold')
    for i,r in enumerate(rows):
        top=y+rh*(i+1)+8
        if i in hl: c.d.rectangle(s(x+8,top+4,x+w-8,top+rh-4),fill=EM)
        else: c.d.line(s(x+20,top,x+w-20,top),fill=(62,45,33),width=S)
        for cx,t in zip(cols,r): c.text(cx,top+rh/2+12,t,sz,BG if i in hl else WH,'ExtraBold' if i in hl else 'SemiBold')
ROWS=[('Teklif hazırla','Ayşe','28.11.2026','Tamam'),('Fatura gönder','Can','30.11.2026','Gecikti'),('Stok sayımı','Ece','10.12.2026','Bekliyor')]

# 1 - kapak: üstte tam genişlik tablo, ortada kanca, sol altta logo
c=C(1,(900,100),bg=BG)
c.pill(60,50,'EXCEL • KOŞULLU BİÇİMLENDİRME',GO,BG)
table(c,135,ROWS,{1},rh=82,outline=EM)
c.text(60,565,'Tek hücre değil,',54,GR,'SemiBold')
c.text(60,735,'TÜM SATIR',138,WH,'Black'); c.text(60,865,'BOYANSIN!',138,EM,'Black')
c.logo(65,915,236,309,(35,40,990,1292),r=22)
c.text(360,1000,'Geciken işi gözle',50,WH,'ExtraBold'); c.text(360,1064,'arama.',50,WH,'ExtraBold')
c.text(360,1130,'Tek formül yeterli.',36,GO,'SemiBold')
c.text(360,1205,'Kaydır  →',38,EM,'ExtraBold')
c.save('slide_01_cover.png')

# 2 - sorun
c=C(2,(900,200))
c.pill(70,60,'SORUN NE?')
c.text(70,200,'Sadece hücre',76,WH,'ExtraBold'); c.text(70,290,'boyanıyor',76,EM,'ExtraBold')
for i,(a,b) in enumerate([('Satırı takip edemezsin','Renk yalnızca Durum sütununda kalır.'),('Elle boyamak yorar','Her değişiklikte yeniden boyarsın.'),('Hazır kural yetmez','“Eşittir” kuralı seçili hücreye bakar.')]):
    y=345+i*160; c.box(70,y,940,138); c.check(130,y+69,EM,False)
    c.text(185,y+58,a,38,WH,'Bold'); c.text(185,y+105,b,31,GR,'Medium',maxw=800)
c.logo(630,850,375,360,(0,105,1024,1088))
c.text(70,950,'Çözüm:',54,WH,'ExtraBold'); c.text(70,1022,'formüllü kural.',54,GO,'ExtraBold')
c.text(70,1105,'Formül sıradaki slaytta  →',31,GR,'Medium')
c.save('slide_02_problem.png')

# 3 - ana bilgi
c=C(3,(150,200))
c.pill(70,60,'FORMÜL',GO)
c.text(540,225,'Sütunu kilitle,',80,WH,'ExtraBold','ms'); c.text(540,318,'satırı serbest bırak.',70,EM,'ExtraBold','ms')
c.box(70,390,940,180,outline=EM,ow=3)
c.rich(540,505,[('=',WH),('$D',EM),('2',GO),('="Gecikti"',WH)],74,center=True)
for i,(a,b,col) in enumerate([('$D','Sütun sabit: hep Durum’a bakar',EM),('2','Satır serbest: her satırda değişir',GO),('" "','Aranan metin tırnak içinde yazılır',WH)]):
    y=620+i*145; c.box(70,y,940,120)
    c.text(115,y+76,a,46,col,'ExtraBold',mono=True); c.text(285,y+74,b,35,WH,'SemiBold',maxw=700)
c.box(70,1070,940,150,fill=DE)
c.text(540,1133,'2 = seçimin ilk satırı',40,WH,'ExtraBold','ms')
c.text(540,1186,'Seçim 5. satırdan başlıyorsa $D5 yaz.',31,GO,'Medium','ms')
c.save('slide_03_main_info.png')

# 4 - örnek
c=C(4,(900,1100))
c.pill(70,50,'UYGULAMA',GO)
c.text(70,178,'5 adımda kur',68,WH,'ExtraBold')
for i,(a,b) in enumerate([('A2:D4 aralığını seç','Başlık satırını seçme, A2’den başla.'),('Giriş > Koşullu Biçimlendirme','Ardından “Yeni Kural”.'),('Formül kullanan kural türü','“Biçimlendirilecek hücreleri belirlemek...”'),('Formülü yaz','=$D2="Gecikti"'),('Biçimlendir > Doldur','Rengi seç, Tamam’a bas.')]):
    y=215+i*118; c.box(70,y,940,104,r=20,shadow=False)
    c.d.ellipse(s(95,y+22,155,y+82),fill=EM); c.text(125,y+64,str(i+1),32,BG,'ExtraBold','ms')
    c.text(185,y+47,a,34,WH,'ExtraBold',maxw=800); c.text(185,y+87,b,28,GO if i==3 else GR,'Medium',maxw=800)
c.text(70,860,'Sonuç:',34,GR,'SemiBold')
table(c,885,ROWS,{1},rh=76,sz=32)
c.save('slide_04_example.png')

# 5 - püf
c=C(5,(540,300))
c.pill(70,60,'PÜF NOKTA')
c.text(70,215,'Tarihe göre',80,WH,'ExtraBold'); c.text(70,308,'otomatik uyarı',80,EM,'ExtraBold')
c.text(70,395,'Tarihi geçmiş ve bitmemiş işler:',36,GR,'SemiBold')
c.box(50,430,980,250,fill=(22,15,10),outline=GO,ow=3)
c.rich(90,520,[('=VE(',EM),('$C2<>""',WH),(';',GR)],52)
c.rich(150,590,[('$C2<BUGÜN()',WH),(';',GR)],52)
c.rich(150,650,[('$D2<>"Tamam"',WH),(')',EM)],52)
for i,(a,b) in enumerate([('$C2<>""','Boş satırlar boyanmaz.'),('$C2<BUGÜN()','Tarih bugünden önceyse.'),('$D2<>"Tamam"','İş henüz bitmemişse.')]):
    y=725+i*128; c.box(70,y,940,108)
    c.text(105,y+68,a,34,GO,'ExtraBold',mono=True); c.text(450,y+68,b,33,WH,'SemiBold',maxw=540)
c.box(70,1125,940,100,fill=DE)
c.text(540,1188,'VE: tüm şartlar doğruysa boyar.',36,WH,'ExtraBold','ms')
c.save('slide_05_tip.png')

# 6 - özet
c=C(6,(150,900))
c.pill(70,60,'ÖZET',GO)
c.text(70,215,'Çalışmıyorsa',80,WH,'ExtraBold'); c.text(70,308,'bunlara bak',80,EM,'ExtraBold')
for i,(a,b) in enumerate([('$ işareti doğru mu?','$D2 olmalı; $D$2 yazarsan tek hücreye bakar.'),('İlk satır uyuyor mu?','Seçim 2. satırdan başlıyorsa formülde 2.'),('Metin aynı mı?','Fazladan boşluk eşleşmeyi bozar.'),('Ayraç ve sürüm','Türkçe Excel’de ( ; ). Excel 2007 ve sonrası.')]):
    y=360+i*166; c.box(70,y,940,142); c.check(130,y+71,GO)
    c.text(185,y+60,a,39,WH,'ExtraBold'); c.text(185,y+110,b,31,GR,'Medium',maxw=800)
c.box(70,1055,940,160,fill=DE,outline=GO)
c.text(540,1120,'Aralığı seç  •  $ ile sütunu kilitle',35,WH,'ExtraBold','ms')
c.text(540,1175,'Renk, veri değiştikçe güncellenir.',31,GO,'Medium','ms')
c.save('slide_06_summary.png')

# 7 - CTA
c=C(7,(540,800))
c.text(540,185,'Elle boyamak',72,WH,'Black','ms'); c.text(540,310,'bitti!',128,EM,'Black','ms')
c.box(110,370,860,170,fill=EM,r=40); c.text(540,487,'KAYDET',90,BG,'Black','ms')
c.text(540,615,'Takip listesi hazırlarken lazım olacak.',34,GR,'Medium','ms')
for i,(a,b) in enumerate([('Paylaş','Satırları elle boyayan arkadaşına gönder'),('Yorum yaz','Sen en çok hangi satırları renklendiriyorsun?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=EM if i==2 else GO if i==0 else None)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
