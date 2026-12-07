from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: derin mor + fuşya + limon yeşili
BG=(0,0,0); WINE=(22,10,46); EM=(255,56,160); DE=(70,30,120); GO=(196,255,86); WH=(250,244,255); GR=(186,170,214); CARD=(38,20,76); LINE=(88,56,140); DARK=(12,5,28)
import os; os.makedirs('posts/2026-12-07-filtre-fonksiyonu',exist_ok=True)
LOGO=Image.open('assets/logo.png').convert('RGB')
def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(s_,n,glow=(900,150),bg=WINE):
        s_.n=n; s_.im=Image.new('RGB',(W*S,H*S),bg)
        s_.glow(glow[0],glow[1],430,EM,38); s_.glow(80,1250,360,EM,20)
        s_.d=ImageDraw.Draw(s_.im)
        for x in range(0,W,72): s_.d.line(s(x,0,x,H),fill=(34,18,70),width=S) if n!=1 else None
        for y in range(0,H,72): s_.d.line(s(0,y,W,y),fill=(34,18,70),width=S) if n!=1 else None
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
        s_.im.resize((W,H),Image.LANCZOS).save('posts/2026-12-07-filtre-fonksiyonu/'+name)




ROWS=[('Ayşe','İzmir','4.200'),('Can','Ankara','3.100'),('Deniz','İzmir','5.750'),('Elif','Bursa','2.900'),('Mert','İzmir','1.800'),('Selin','Ankara','6.400')]
def table(c,x,y,rows,hl=(),cw=(250,250,250),rh=66,hdr=('Ad','Şehir','Tutar'),col=GO,fs=34):
    tw=sum(cw)+40
    c.box(x,y,tw,rh*(len(rows)+1)+30,fill=DARK,r=22,outline=LINE)
    cx=x+20
    c.d.rounded_rectangle(s(x+14,y+12,x+tw-14,y+12+rh),12*S,fill=DE)
    for j,h in enumerate(hdr): c.text(cx+sum(cw[:j])+16,y+12+int(rh*.68),h,fs-4,col,'ExtraBold')
    for i,r in enumerate(rows):
        yy=y+12+rh*(i+1)
        if i in hl: c.d.rounded_rectangle(s(x+14,yy+4,x+tw-14,yy+rh-2),12*S,fill=col)
        for j,v in enumerate(r): c.text(cx+sum(cw[:j])+16,yy+int(rh*.68),v,fs,DARK if i in hl else WH,'ExtraBold' if i in hl else 'SemiBold')
    return tw
IZ=[0,2,4]
# 1 kapak
c=C(1,(900,1000),bg=BG)
c.logo(60,55,270,354,(35,40,990,1292),r=24)
c.pill(385,62,'EXCEL • YENİ NESİL',GO,BG)
c.text(385,190,'İzmir’deki',64,GR,'SemiBold'); c.text(385,270,'tüm müşteriler',64,WH,'ExtraBold'); c.text(385,350,'tek formülde',64,WH,'ExtraBold')
c.text(55,632,'FİLTRE',215,EM,'Black')
c.text(60,712,'DÜŞEYARA yalnız ilkini getirir.',44,GO,'ExtraBold')
c.box(60,750,960,110,fill=DARK,outline=EM,ow=3)
c.rich(0,825,[('=FİLTRE(',WH),('A2:C7',GO),(';',WH),('B2:B7="İzmir"',EM),(')',WH)],42,center=True)
table(c,60,900,[ROWS[i] for i in IZ],hl=(0,1,2),cw=(300,300,300),rh=62,fs=34)
c.text(1020,1228,'Kaydır  →',36,EM,'ExtraBold','rs')
c.save('slide_01_cover.png')
# 2 sorun
c=C(2,(900,200))
c.pill(70,60,'SORUN NE?')
c.text(70,200,'İzmir’de 3 kişi var,',70,WH,'ExtraBold'); c.text(70,285,'formül 1’ini getirir',70,EM,'ExtraBold')
for i,(a,b) in enumerate([('DÜŞEYARA ilk eşleşmede durur','Diğer iki müşteri sonuca girmez.'),('Elle süzmek zaman alır','Filtre uygula, kopyala, yapıştır.'),('Veri değişince liste eskir','Yeni satır eklenince yeniden yapman gerekir.')]):
    y=345+i*160; c.box(70,y,940,138); c.check(130,y+69,EM,False)
    c.text(185,y+58,a,36,WH,'Bold',maxw=800); c.text(185,y+105,b,30,GR,'Medium',maxw=800)
c.logo(630,850,375,360,(0,105,1024,1088))
c.text(70,950,'Çözüm:',54,WH,'ExtraBold'); c.text(70,1022,'FİLTRE işlevi.',54,GO,'ExtraBold')
c.text(70,1105,'Nasıl yazılır?  →',32,GR,'Medium')
c.save('slide_02_problem.png')
# 3 ana bilgi
c=C(3,(150,200))
c.pill(70,60,'FORMÜL',GO)
c.text(540,225,'Üç parça yeter',76,WH,'ExtraBold','ms')
c.box(40,285,1000,170,fill=DARK,outline=EM,ow=3)
c.rich(0,395,[('=FİLTRE(',WH),('dizi',GO),(';',WH),('içerir',EM),(';',WH),('boşsa',GR),(')',WH)],58,center=True)
for i,(a,b,col) in enumerate([('dizi','Getirilecek tüm sütunlar',GO),('içerir','Şartı sağlayan satırlar (DOĞRU/YANLIŞ)',EM),('boşsa','Eşleşme yoksa yazılacak metin',GR)]):
    y=500+i*140; c.box(70,y,940,118)
    c.text(110,y+72,a,40,col,'ExtraBold',mono=True); c.text(330,y+71,b,32,WH,'SemiBold',maxw=660)
c.box(70,945,940,260,fill=DE)
c.text(540,1015,'Sonuç otomatik dökülür',42,WH,'ExtraBold','ms')
c.text(540,1072,'Tek hücreye yaz, alttaki hücreleri',33,GO,'Medium','ms')
c.text(540,1118,'Excel kendisi doldurur.',33,GO,'Medium','ms')
c.text(540,1175,'Satır ekledikçe liste güncellenir.',30,GR,'Medium','ms')
c.save('slide_03_main_info.png')
# 4 örnek
c=C(4,(900,1100))
c.pill(70,50,'ÖRNEK',GO)
c.text(70,178,'Sadece İzmir',68,WH,'ExtraBold')
table(c,70,215,ROWS,hl=IZ,cw=(280,280,280),rh=58,fs=32)
c.text(70,710,'E2 hücresine yaz:',34,GR,'SemiBold')
c.box(40,735,1000,110,fill=DARK,outline=GO,ow=3)
c.rich(0,805,[('=FİLTRE(',WH),('A2:C7',GO),(';',WH),('B2:B7="İzmir"',EM),(';"Kayıt yok")',WH)],38,center=True)
c.text(70,908,'Sonuç:',34,GR,'SemiBold')
table(c,70,925,[ROWS[i] for i in IZ],hl=(),cw=(280,280,280),rh=54,fs=30,col=EM)
c.save('slide_04_example.png')
# 5 püf
c=C(5,(540,300))
c.pill(70,60,'PÜF NOKTA')
c.text(70,215,'İki şart',80,WH,'ExtraBold'); c.text(70,308,'birlikte?',80,EM,'ExtraBold')
c.text(70,400,'İzmir ve tutar 3.000’den büyük:',38,GR,'SemiBold')
c.box(30,440,1020,200,fill=DARK,outline=GO,ow=3)
c.rich(0,520,[('=FİLTRE(',WH),('A2:C7',GO),(';',WH)],46,center=True)
c.rich(0,600,[('(B2:B7="İzmir")',EM),('*',GO),('(C2:C7>3000)',EM),(')',WH)],42,center=True)
c.box(70,675,940,120,fill=DE)
c.text(540,752,'*  =  VE (ikisi de doğru olmalı)',40,WH,'ExtraBold','ms')
c.box(70,825,940,120,fill=DE)
c.text(540,902,'+  =  VEYA (biri yeter)',40,WH,'ExtraBold','ms')
c.text(70,1005,'Sonuç:',34,GR,'SemiBold')
table(c,70,1030,[ROWS[0],ROWS[2]],hl=(),cw=(280,280,280),rh=56,fs=32,col=EM)
c.save('slide_05_tip.png')
# 6 özet
c=C(6,(150,900))
c.pill(70,60,'ÖZET',GO)
c.text(70,215,'Hata alırsan',80,WH,'ExtraBold'); c.text(70,308,'bunlara bak',80,EM,'ExtraBold')
for i,(a,b) in enumerate([('Sürüm','Excel 2021 veya Microsoft 365 gerekir.'),('#AD? hatası mı?','Eski sürümde FİLTRE tanınmaz.'),('Alt hücreler boş mu?','Sonuç dökülecek yer dolu olmamalı.'),('Aralık boyu aynı mı?','dizi ve içerir satır sayısı eşit olsun.')]):
    y=360+i*166; c.box(70,y,940,142); c.check(130,y+71,GO)
    c.text(185,y+60,a,39,WH,'ExtraBold',maxw=800); c.text(185,y+110,b,31,GR,'Medium',maxw=800)
c.box(70,1055,940,160,fill=DE,outline=GO)
c.text(540,1120,'Dizi  •  Şart  •  Boşsa',40,WH,'ExtraBold','ms')
c.text(540,1175,'Türkçe Excel’de ayraç ; (noktalı virgül).',30,GO,'Medium','ms')
c.save('slide_06_summary.png')
# 7 CTA
c=C(7,(540,800))
c.text(540,185,'Elle süzmeye',72,WH,'Black','ms'); c.text(540,310,'son!',128,EM,'Black','ms')
c.box(110,370,860,170,fill=EM,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'Raporlarken lazım olacak.',34,GR,'Medium','ms')
for i,(a,b) in enumerate([('Paylaş','Hâlâ elle filtreleyen arkadaşına gönder'),('Yorum yaz','Hangi listeyi otomatik süzeceksin?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=EM if i==2 else GO if i==0 else None)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
