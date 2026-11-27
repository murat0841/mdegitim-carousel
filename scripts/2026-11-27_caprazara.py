from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
BG=(0,0,0); EM=(22,199,132); DE=(7,52,38); GO=(255,196,61); WH=(245,248,246); GR=(158,176,168); RED=(255,99,99); CARD=(12,28,23); BL=(95,180,255)
LOGO=Image.open('assets/logo.png').convert('RGB')
def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(s_,n,glow=(900,150),bg=BG):
        s_.n=n; s_.im=Image.new('RGB',(W*S,H*S),bg)
        s_.glow(glow[0],glow[1],430,EM,70); s_.glow(80,1250,360,GO,26)
        s_.d=ImageDraw.Draw(s_.im)
        for x in range(0,W,72): s_.d.line(s(x,0,x,H),fill=(11,19,16),width=S) if n!=1 else None
        for y in range(0,H,72): s_.d.line(s(0,y,W,y),fill=(11,19,16),width=S) if n!=1 else None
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
        d.line(s(70,1252,1010,1252),fill=(38,66,55),width=S)
        d.rounded_rectangle(s(70,1272,134,1318),12*S,fill=EM); d.text(s(102,1295),'MD',font=font(25,'ExtraBold'),fill=BG,anchor='mm')
        d.text(s(150,1295),'@mdegitim',font=font(27,'SemiBold'),fill=WH,anchor='lm')
        d.text(s(1010,1295),f'{s_.n} / 7',font=font(26,'SemiBold'),fill=GR,anchor='rm')
        s_.im.resize((W,H),Image.LANCZOS).save('posts/2026-11-27/'+name)

# 1
c=C(1,(820,880))
c.pill(70,60,'EXCEL İPUCU')
c.text(70,212,"DÜŞEYARA’n",100,WH,'Black')
c.text(70,322,'yine mi',100,WH,'Black')
c.text(70,432,'hata verdi?',100,GO,'Black')
c.text(72,498,'ÇAPRAZARA ile daha sağlam arama',38,EM,'SemiBold')
c.logo(180,545,720,660,(0,120,1024,1059))
c.box(805,610,200,82,fill=RED,r=20); c.text(905,665,'#YOK',42,BG,'ExtraBold','ms')
c.box(70,1090,240,82,fill=GO,r=20); c.text(190,1143,'Kaydır  →',34,BG,'ExtraBold','ms')
c.save('slide_01_cover.png')

# 2
c=C(2)
c.pill(70,60,'SORUN NE?',RED)
c.text(70,200,'DÜŞEYARA nerede',72,WH,'ExtraBold'); c.text(70,284,'zorlar?',72,RED,'ExtraBold')
for i,(a,b) in enumerate([('Sola doğru arayamaz','Sonuç, arama sütununun sağında olmalı.'),('Araya sütun eklenirse','Sütun numarası sabit kalır, sonuç kayabilir.'),('Varsayılanı yaklaşık eşleşme','Sona 0 yazmazsan yanlış sonuç gelebilir.')]):
    y=340+i*160; c.box(70,y,940,138); c.check(130,y+69,RED,False)
    c.text(185,y+58,a,37,WH,'Bold',maxw=790); c.text(185,y+105,b,28,GR,'Medium',maxw=800)
c.logo(630,850,375,360,(0,105,1024,1088))
c.text(70,945,'Tanıdık',60,WH,'ExtraBold'); c.text(70,1018,'geldi mi?',60,GO,'ExtraBold')
c.text(70,1095,'Çözüm sıradaki',32,GR,'Medium'); c.text(70,1140,'slaytta  →',32,GR,'Medium')
c.save('slide_02_problem.png')

# 3
c=C(3,(150,150))
c.pill(70,60,'TEMEL MANTIK')
c.text(70,210,'Üç bilgi ver,',76,WH,'ExtraBold'); c.text(70,298,'sonucu al.',76,EM,'ExtraBold')
c.box(70,360,940,200,outline=EM)
c.rich(0,440,[('=ÇAPRAZARA(',WH),('aranan',GO),(';',WH)],44,center=True)
c.rich(0,515,[('arama_dizisi',EM),('; ',WH),('döndürülen_dizi',BL),(')',WH)],44,center=True)
for i,(col,a,b) in enumerate([(GO,'Aranan değer','Neyi arıyorsun?'),(EM,'Arama dizisi','Hangi aralıkta arayacaksın?'),(BL,'Döndürülen dizi','Sonuç hangi aralıktan gelecek?')]):
    y=620+i*180; c.box(70,y,940,150)
    c.d.ellipse(s(105,y+38,179,y+112),fill=col); c.text(142,y+89,str(i+1),38,BG,'ExtraBold','ms')
    c.text(215,y+65,a,40,col,'ExtraBold'); c.text(215,y+114,b,31,WH,'Medium')
c.text(540,1200,'Sütun saymaya gerek yok.',34,GR,'SemiBold','ms')
c.save('slide_03_main_info.png')

# 4
c=C(4,(900,1000))
c.pill(70,60,'UYGULAMA')
c.text(70,200,'Ada göre',72,WH,'ExtraBold'); c.text(70,284,'sicil numarası bul',72,GO,'ExtraBold')
X=[70,150,380,700,1010]; y0=335; rh=70
c.box(70,y0,940,rh*6,r=18)
for i,h in enumerate(['','A','B','C']):
    pass
rows=[('1','Sicil No','Ad Soyad','Departman'),('2','1041','Ayşe Kaya','Muhasebe'),('3','1042','Can Demir','Üretim'),('4','1043','Elif Şahin','Satın Alma'),('5','1044','Mert Aydın','Bakım'),('6','1045','Zeynep Ak','Kalite')]
for r,row in enumerate(rows):
    y=y0+r*rh
    if r==0: c.d.rounded_rectangle(s(70,y,1010,y+rh),18*S,fill=DE)
    if r==3:
        c.d.rectangle(s(150,y,380,y+rh),fill=(28,70,110)); c.d.rectangle(s(380,y,700,y+rh),fill=(14,92,62))
    for k,t in enumerate(row):
        col=GR if k==0 else (EM if r==0 else WH)
        c.text((X[k]+X[k+1])/2,y+46,t,30,col,'Bold' if r in(0,3) else 'Medium','ms',maxw=X[k+1]-X[k]-16)
    if r: c.d.line(s(70,y,1010,y),fill=(40,72,60),width=S)
for x in X[1:-1]: c.d.line(s(x,y0,x,y0+rh*6),fill=(40,72,60),width=S)
c.text(265,800,'Sonuç (A2:A6)',27,BL,'Bold','ms'); c.text(540,800,'Arama (B2:B6)',27,EM,'Bold','ms')
c.box(70,835,940,110); c.text(110,903,'E2 hücresi (aranan):',32,GR,'SemiBold'); c.text(970,903,'Elif Şahin',38,GO,'ExtraBold','rs')
c.box(70,970,940,120,outline=EM)
c.rich(0,1044,[('=ÇAPRAZARA(',WH),('E2',GO),('; ',WH),('B2:B6',EM),('; ',WH),('A2:A6',BL),(')',WH)],40,center=True)
c.box(70,1115,940,110,fill=EM); c.text(540,1184,'Sonuç: 1043  (sola arama!)',42,BG,'ExtraBold','ms')
c.save('slide_04_example.png')

# 5
c=C(5,(540,650))
c.pill(70,60,'PÜF NOKTA',GO)
c.text(70,215,'#YOK yerine',80,WH,'ExtraBold'); c.text(70,308,'anlamlı mesaj yaz',80,GO,'ExtraBold')
c.text(72,375,'4. bağımsız değişken: bulunamazsa',34,GR,'SemiBold')
c.box(70,430,940,210,outline=GO)
c.rich(0,510,[('=ÇAPRAZARA(',WH),('E2',GO),('; ',WH),('B2:B6',EM),('; ',WH),('A2:A6',BL),(';',WH)],40,center=True)
c.rich(0,588,[('"Bulunamadı"',GO),(')',WH)],48,center=True)
c.text(540,715,'E2 listede yoksa:',34,WH,'Bold','ms')
for x,col,top,val in [(70,RED,'Mesajsız','#YOK'),(555,EM,'Mesajlı','Bulunamadı')]:
    c.box(x,755,455,255,outline=col); c.text(x+227,825,top,32,GR,'SemiBold','ms'); c.text(x+227,935,val,60,col,'Black','ms',maxw=420)
c.box(70,1050,940,160,fill=DE)
c.text(540,1115,'Ayrıca EĞERHATA yazmana gerek kalmaz.',35,WH,'Bold','ms')
c.text(540,1170,'Diğer hata türlerini de gizlemez.',31,GR,'Medium','ms')
c.save('slide_05_tip.png')

# 6
c=C(6,(150,900))
c.pill(70,60,'ÖZET')
c.text(70,215,'Hangisi',80,WH,'ExtraBold'); c.text(70,308,'ne sunuyor?',80,EM,'ExtraBold')
c.box(70,370,940,700)
c.d.rounded_rectangle(s(70,370,1010,470),26*S,fill=DE)
c.text(110,433,'Özellik',32,GR,'Bold'); c.text(660,433,'DÜŞEYARA',30,WH,'ExtraBold','ms'); c.text(885,433,'ÇAPRAZARA',30,GO,'ExtraBold','ms')
for i,(t,a) in enumerate([('Sola arama',False),('Varsayılan tam eşleşme',False),('Sütun numarasız kullanım',False),('Yerleşik “bulunamazsa”',False),('Eski sürümlerde çalışma',True)]):
    y=470+i*120
    c.text(110,y+71,t,31,WH,'SemiBold',maxw=450)
    c.check(660,y+60,EM if a else RED,a); c.check(885,y+60,RED if a else EM,not a)
    if i: c.d.line(s(100,y,980,y),fill=(40,72,60),width=S)
c.box(70,1105,940,115,outline=GO)
c.text(540,1152,'ÇAPRAZARA: Microsoft 365, Excel 2021',31,GO,'Bold','ms'); c.text(540,1195,'ve sonraki sürümlerde kullanılabilir.',29,WH,'Medium','ms')
c.save('slide_06_summary.png')

# 7
c=C(7,(540,420))
d=c.d
c.box(430,100,220,220,fill=GO,r=55)
c.d.polygon(s(495,150,585,150,585,272,540,235,495,272),fill=BG)
c.text(540,465,'Kaydet,',112,WH,'Black','ms'); c.text(540,590,'lazım olacak!',112,GO,'Black','ms')
c.text(540,665,'Bir sonraki arama formülünde yanında olsun.',33,GR,'Medium','ms')
for i,(n,a,b) in enumerate([('1','Takip et','@mdegitim ile yeni Excel ipuçları'),('2','Paylaş','DÜŞEYARA ile boğuşan arkadaşına gönder'),('3','Yorum yaz','Sırada hangi formül olsun?')]):
    y=730+i*163; c.box(70,y,940,138,outline=EM if i==0 else None)
    c.d.ellipse(s(105,y+34,175,y+104),fill=EM); c.text(140,y+82,n,34,BG,'ExtraBold','ms')
    c.text(215,y+60,a,40,WH,'ExtraBold'); c.text(215,y+105,b,29,GR,'Medium')
c.save('slide_07_cta.png')
