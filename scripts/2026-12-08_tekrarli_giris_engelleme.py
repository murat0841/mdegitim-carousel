from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: koyu zeytin + şeftali + peygamber çiçeği mavisi
BG=(0,0,0); WINE=(32,36,14); EM=(255,164,122); DE=(74,84,30); GO=(122,168,255); WH=(251,249,236); GR=(192,196,160); CARD=(52,59,23); LINE=(108,118,56); DARK=(17,20,6)
import os; os.makedirs('posts/2026-12-08-tekrarli-giris-engelleme',exist_ok=True)
LOGO=Image.open('assets/logo.png').convert('RGB')
def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(s_,n,glow=(900,150),bg=WINE):
        s_.n=n; s_.im=Image.new('RGB',(W*S,H*S),bg)
        s_.glow(glow[0],glow[1],430,EM,38); s_.glow(80,1250,360,EM,20)
        s_.d=ImageDraw.Draw(s_.im)
        for x in range(0,W,72): s_.d.line(s(x,0,x,H),fill=(45,50,21),width=S) if n!=1 else None
        for y in range(0,H,72): s_.d.line(s(0,y,W,y),fill=(45,50,21),width=S) if n!=1 else None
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
        s_.im.resize((W,H),Image.LANCZOS).save('posts/2026-12-08-tekrarli-giris-engelleme/'+name)





def dialog(c,x,y,w,h):
    c.box(x,y,w,h,fill=(244,244,240),r=20)
    c.d.rounded_rectangle(s(x,y,x+w,y+76),20*S,fill=(222,222,214)); c.d.rectangle(s(x,y+50,x+w,y+76),fill=(222,222,214))
    c.text(x+32,y+51,'Tekrarlı Giriş',34,DARK,'Bold'); c.text(x+w-32,y+51,'×',40,DARK,'Medium','rs')
    cx,cy=x+80,y+148
    c.d.ellipse(s(cx-42,cy-42,cx+42,cy+42),fill=(204,40,40))
    for p in [(-17,-17,17,17),(-17,17,17,-17)]: c.d.line(s(cx+p[0],cy+p[1],cx+p[2],cy+p[3]),fill=(255,255,255),width=9*S)
    c.text(x+150,y+162,'Bu kayıt zaten var!',46,DARK,'ExtraBold',maxw=w-180)
    for i,(t,f) in enumerate([('Yeniden Dene',GO),('İptal',(206,206,198))]):
        bx=x+w-520+i*260 
        c.d.rounded_rectangle(s(bx,y+h-90,bx+235,y+h-28),12*S,fill=f)
        c.text(bx+117,y+h-49,t,30,DARK,'Bold','ms')

def cells(c,x,y,w,rows,hl=(),rh=64,col=EM):
    c.box(x,y,w,rh*(len(rows)+1)+24,fill=DARK,r=22,outline=LINE)
    c.d.rounded_rectangle(s(x+12,y+12,x+w-12,y+12+rh),12*S,fill=DE)
    c.text(x+36,y+12+int(rh*.68),'A   Fatura No',30,GO,'ExtraBold')
    for i,v in enumerate(rows):
        yy=y+12+rh*(i+1)
        if i in hl: c.d.rounded_rectangle(s(x+12,yy+4,x+w-12,yy+rh-2),12*S,fill=col)
        c.text(x+36,yy+int(rh*.68),f'{i+2}',28,DARK if i in hl else GR,'SemiBold')
        c.text(x+100,yy+int(rh*.68),v,34,DARK if i in hl else WH,'ExtraBold' if i in hl else 'SemiBold')

# 1 kapak
c=C(1,(900,1000),bg=BG)
c.pill(60,48,'EXCEL • VERİ DOĞRULAMA',GO,BG)
dialog(c,60,130,960,330)
c.text(60,582,'AYNI FATURA',112,WH,'Black')
c.text(60,728,'2 KEZ Mİ?',138,EM,'Black')
c.logo(610,760,405,455,(35,70,925,1070),r=26)
c.text(65,830,'Excel daha',50,WH,'ExtraBold')
c.text(65,892,'yazarken',50,WH,'ExtraBold')
c.text(65,954,'engellesin.',50,GO,'ExtraBold')
c.text(65,1038,'Makro yok.',36,GR,'SemiBold')
c.text(65,1088,'Tek kısa formül.',36,GR,'SemiBold')
c.text(65,1200,'Kaydır  →',40,EM,'ExtraBold')
c.save('slide_01_cover.png')
# 2 sorun
c=C(2,(900,200))
c.pill(70,60,'SORUN NE?')
c.text(70,200,'Tekrar eden kayıt',70,WH,'ExtraBold'); c.text(70,285,'sessizce girer',70,EM,'ExtraBold')
for i,(a,b) in enumerate([('Excel kendiliğinden uyarmaz','Aynı numarayı ikinci kez yazabilirsin.'),('Toplamlar şişer','Aynı tutar rapora iki kez girer.'),('Sonradan ayıklamak yorar','Hangisi doğru, tek tek bakman gerekir.')]):
    y=345+i*160; c.box(70,y,940,138); c.check(130,y+69,EM,False)
    c.text(185,y+58,a,36,WH,'Bold',maxw=800); c.text(185,y+105,b,30,GR,'Medium',maxw=800)
c.logo(630,850,375,360,(0,105,1024,1088))
c.text(70,950,'Çözüm:',54,WH,'ExtraBold'); c.text(70,1022,'girişte engelle.',54,GO,'ExtraBold')
c.text(70,1105,'Formül sırada  →',32,GR,'Medium')
c.save('slide_02_problem.png')
# 3 formül
c=C(3,(150,200))
c.pill(70,60,'FORMÜL',GO,BG)
c.text(540,225,'“Bir kez varsa izin ver”',64,WH,'ExtraBold','ms')
c.box(40,290,1000,170,fill=DARK,outline=EM,ow=3)
c.rich(0,395,[('=EĞERSAY(',WH),('$A$2:$A$100',GO),(';',WH),('A2',EM),(')=1',WH)],48,center=True)
for i,(a,b,d,col) in enumerate([('$A$2:$A$100','Bakılacak liste','$ ile sabit kalır',GO),('A2','Yazdığın hücre','Her satırda kayar',EM),('=1','Listede tek olmalı','2 olursa giriş reddedilir',WH)]):
    y=510+i*175; c.box(70,y,940,148)
    c.text(105,y+88,a,36,col,'ExtraBold',mono=True)
    c.text(420,y+65,b,38,WH,'ExtraBold',maxw=560); c.text(420,y+112,d,30,GR,'Medium',maxw=560)
c.box(70,1055,940,160,fill=DE)
c.text(540,1122,'EĞERSAY, değerin listede',36,WH,'Bold','ms')
c.text(540,1175,'kaç kez geçtiğini sayar.',36,WH,'Bold','ms')
c.save('slide_03_main_info.png')
# 4 uygulama
c=C(4,(900,1100))
c.pill(70,60,'UYGULAMA',GO,BG)
c.text(70,210,'4 adımda kur',76,WH,'ExtraBold')
for i,(a,b) in enumerate([('A2:A100 aralığını seç','Seçime A2’den başla.'),('Veri > Veri Doğrulama','“Ayarlar” sekmesi açık olsun.'),('İzin Verilen: Özel','Listeden “Özel” seçeneğini seç.'),('Formülü yaz, Tamam de','Formül kutusuna:')]):
    y=265+i*165; h=140 if i<3 else 250; c.box(70,y,940,h)
    c.d.ellipse(s(104,y+44,156,y+96),fill=EM); c.text(130,y+82,str(i+1),32,DARK,'ExtraBold','ms')
    c.text(190,y+60,a,39,WH,'ExtraBold',maxw=800); c.text(190,y+108,b,30,GR,'Medium',maxw=800)
c.box(100,900,880,90,fill=DARK,outline=GO,r=16,shadow=False)
c.rich(0,958,[('=EĞERSAY($A$2:$A$100;A2)=1',WH)],39,center=True)
c.box(70,1050,940,170,fill=DE)
c.text(540,1122,'Artık A sütununda aynı fatura',36,WH,'Bold','ms')
c.text(540,1175,'numarası ikinci kez yazılamaz.',36,GO,'ExtraBold','ms')
c.save('slide_04_example.png')
# 5 püf
c=C(5,(540,300))
c.pill(70,60,'PÜF NOKTA')
c.text(70,200,'Uyarıyı',76,WH,'ExtraBold'); c.text(70,288,'sen yaz',76,EM,'ExtraBold')
c.text(70,372,'“Hata Uyarısı” sekmesinde:',38,GR,'SemiBold')
c.box(70,405,940,310,fill=DARK,outline=GO,ow=3)
for i,(a,b) in enumerate([('Stil','Durdur'),('Başlık','Tekrarlı Giriş'),('Hata iletisi','Bu kayıt zaten var!')]):
    y=490+i*90; c.text(110,y,a,34,GR,'SemiBold'); c.text(430,y,b,40,WH,'ExtraBold',maxw=550)
c.text(70,795,'Stil farkı önemli:',40,WH,'ExtraBold')
for i,(a,b,ok) in enumerate([('Durdur','Tekrarlı girişi engeller.',True),('Uyarı / Bilgi','Mesaj verir ama girişe izin verebilir.',False)]):
    y=830+i*165; c.box(70,y,940,140); c.check(130,y+70,GO if ok else EM,ok)
    c.text(185,y+58,a,39,WH,'ExtraBold',maxw=800); c.text(185,y+108,b,31,GR,'Medium',maxw=800)
c.text(540,1200,'Engellemek istiyorsan “Durdur” kalsın.',32,GO,'Bold','ms')
c.save('slide_05_tip.png')
# 6 özet
c=C(6,(150,900))
c.pill(70,50,'ÖZET',GO,BG)
c.text(70,180,'Bunu unutma',72,WH,'ExtraBold')
c.text(70,250,'Eski tekrarlar ve yapıştırma',38,EM,'ExtraBold')
for i,(a,b) in enumerate([('Yapıştırınca uyarı çıkmaz','Kural, elle yazılan girişi denetler.'),('Eski tekrarlar durur','Kural onları kendiliğinden silmez.')]):
    y=290+i*158; c.box(70,y,940,134); c.check(130,y+67,EM,False)
    c.text(185,y+56,a,38,WH,'ExtraBold',maxw=800); c.text(185,y+103,b,30,GR,'Medium',maxw=800)
c.text(70,660,'Onları bulmak için:',36,WH,'Bold')
c.box(70,690,940,190,fill=DARK,outline=GO,ow=3)
c.text(540,755,'Veri > Veri Doğrulama’nın yanındaki oktan:',34,GR,'SemiBold','ms')
c.text(540,835,'Geçersiz Veriyi Daire İçine Al',46,GO,'ExtraBold','ms',maxw=900)
cells(c,70,915,500,['FT-1001','FT-1002','FT-1001'],rh=66)
for yy in (915+12+66, 915+12+66*3): c.d.ellipse(s(150,yy+3,380,yy+63),outline=(255,70,70),width=5*S)
c.text(610,1020,'İki FT-1001',36,WH,'ExtraBold'); c.text(610,1072,'kırmızı daire',36,GR,'SemiBold'); c.text(610,1124,'içine alınır.',36,GR,'SemiBold')
c.save('slide_06_summary.png')
# 7 CTA
c=C(7,(540,800))
c.text(540,185,'Çift kayda',80,WH,'Black','ms'); c.text(540,310,'dur de!',128,EM,'Black','ms')
c.box(110,370,860,170,fill=EM,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'Liste hazırlarken lazım olacak.',34,GR,'Medium','ms')
for i,(a,b) in enumerate([('Paylaş','Fatura veya stok listesi tutan arkadaşına gönder'),('Yorum yaz','Hangi listede tekrarı engelleyeceksin?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=EM if i==2 else GO if i==0 else None)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
