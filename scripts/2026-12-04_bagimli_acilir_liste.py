from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: petrol mavisi + mercan + vanilya sarısı
BG=(0,0,0); WINE=(6,44,52); EM=(255,116,104); DE=(14,78,90); GO=(255,224,138); WH=(240,249,249); GR=(160,194,198); CARD=(13,65,76); LINE=(48,112,122); DARK=(3,27,33)
import os; os.makedirs('posts/2026-12-04-bagimli-acilir-liste',exist_ok=True)
LOGO=Image.open('assets/logo.png').convert('RGB')
def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(s_,n,glow=(900,150),bg=WINE):
        s_.n=n; s_.im=Image.new('RGB',(W*S,H*S),bg)
        s_.glow(glow[0],glow[1],430,EM,38); s_.glow(80,1250,360,EM,20)
        s_.d=ImageDraw.Draw(s_.im)
        for x in range(0,W,72): s_.d.line(s(x,0,x,H),fill=(10,56,65),width=S) if n!=1 else None
        for y in range(0,H,72): s_.d.line(s(0,y,W,y),fill=(10,56,65),width=S) if n!=1 else None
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
        s_.im.resize((W,H),Image.LANCZOS).save('posts/2026-12-04-bagimli-acilir-liste/'+name)



def drop(c,x,y,w,label,value,col,items=None,sel=-1,ih=70):
    c.text(x+4,y-18,label,30,GR,'SemiBold')
    c.box(x,y,w,92,fill=DARK,r=18,outline=col,ow=3)
    c.text(x+28,y+60,value,40,WH,'ExtraBold',maxw=w-120)
    c.d.polygon(s(x+w-62,y+38,x+w-30,y+38,x+w-46,y+58),fill=col)
    if items:
        c.box(x,y+104,w,ih*len(items)+20,fill=CARD,r=18)
        for i,t in enumerate(items):
            top=y+114+i*ih
            if i==sel: c.d.rounded_rectangle(s(x+10,top,x+w-10,top+ih),12*S,fill=col)
            c.text(x+28,top+ih/2+13,t,36,DARK if i==sel else WH,'Bold')
def grid(c,x,y,cols,rows,cw,rh=70,letters='EFG'):
    c.box(x,y,cw*len(cols)+90,rh*(len(rows)+2)+20,fill=DARK,r=22,outline=LINE)
    for j,h in enumerate(cols):
        cx=x+80+j*cw
        c.text(cx+cw/2,y+48,letters[j],28,GR,'SemiBold','ms')
        c.d.rectangle(s(cx+4,y+rh+8,cx+cw-4,y+2*rh+4),fill=DE)
        c.text(cx+cw/2,y+rh+52,h,34,GO,'ExtraBold','ms',maxw=cw-20)
        for i,r in enumerate(rows): c.text(cx+cw/2,y+rh*(i+2)+52,r[j],32,WH,'SemiBold','ms',maxw=cw-16)
    for i in range(len(rows)+1): c.text(x+42,y+rh*(i+1)+52,str(i+1),28,GR,'SemiBold','ms')
CITY=['Ankara','İzmir','Bursa']
ILCE=[('Çankaya','Bornova','Nilüfer'),('Keçiören','Karşıyaka','Osmangazi'),('Mamak','Konak','Yıldırım')]

# 1 - kapak: sağ üstte logo, solda dev kanca, altta yan yana iki açılır liste
c=C(1,(150,1000),bg=BG)
c.logo(745,55,270,354,(35,40,990,1292),r=24)
c.pill(60,60,'EXCEL • VERİ DOĞRULAMA',GO,BG)
c.text(60,225,'İzmir seçtin,',66,GR,'SemiBold')
c.text(60,305,'listede hâlâ',66,WH,'ExtraBold')
c.text(60,385,'Çankaya mı?',66,WH,'ExtraBold')
c.text(60,575,'LİSTE',170,WH,'Black'); c.text(60,745,'LİSTEYE',150,EM,'Black'); c.text(60,908,'UYSUN!',150,EM,'Black')
drop(c,60,990,440,'1. liste: Şehir','İzmir',GO)
drop(c,580,990,440,'2. liste: İlçe','Karşıyaka',EM)
c.text(540,1052,'→',56,GO,'ExtraBold','ms')
c.text(60,1192,'Tek fonksiyon: DOLAYLI',40,GO,'ExtraBold')
c.text(1020,1192,'Kaydır  →',40,EM,'ExtraBold','rs')
c.save('slide_01_cover.png')

# 2 - sorun
c=C(2,(900,200))
c.pill(70,60,'SORUN NE?')
c.text(70,200,'Tek uzun liste,',76,WH,'ExtraBold'); c.text(70,290,'yanlış seçim',76,EM,'ExtraBold')
for i,(a,b) in enumerate([('Her ilçe birden görünür','Seçilen şehirle ilgisi olmayanlar da.'),('Hatalı kayıt kolaylaşır','İzmir satırına Çankaya girilebilir.'),('Aramak zaman alır','Liste uzadıkça kaydırma da uzar.')]):
    y=345+i*160; c.box(70,y,940,138); c.check(130,y+69,EM,False)
    c.text(185,y+58,a,38,WH,'Bold'); c.text(185,y+105,b,31,GR,'Medium',maxw=800)
c.logo(630,850,375,360,(0,105,1024,1088))
c.text(70,950,'Çözüm:',54,WH,'ExtraBold'); c.text(70,1022,'bağımlı liste.',54,GO,'ExtraBold')
c.text(70,1105,'Nasıl kurulur?  →',32,GR,'Medium')
c.save('slide_02_problem.png')

# 3 - ana bilgi
c=C(3,(150,200))
c.pill(70,60,'FORMÜL',GO)
c.text(540,225,'2. listenin kaynağı',76,WH,'ExtraBold','ms'); c.text(540,315,'tek satır:',76,EM,'ExtraBold','ms')
c.box(70,380,940,190,fill=DARK,outline=EM,ow=3)
c.rich(0,505,[('=DOLAYLI(',WH),('$A2',GO),(')',WH)],76,center=True)
for i,(a,b) in enumerate([('A2','Şehrin seçildiği hücre: “İzmir”'),('İzmir','Aynı adı taşıyan aralık: ilçeler'),('DOLAYLI','Metni gerçek başvuruya çevirir')]):
    y=620+i*145; c.box(70,y,940,120)
    c.text(110,y+75,a,40,GO,'ExtraBold',mono=True); c.text(370,y+74,b,34,WH,'SemiBold',maxw=610)
c.box(70,1070,940,150,fill=DE)
c.text(540,1133,'Şart: aralığın adı = şehrin adı',40,WH,'ExtraBold','ms')
c.text(540,1186,'Bu adları sıradaki slaytta oluşturuyoruz.',31,GO,'Medium','ms')
c.save('slide_03_main_info.png')

# 4 - örnek
c=C(4,(900,1100))
c.pill(70,50,'UYGULAMA',GO)
c.text(70,178,'4 adımda kur',68,WH,'ExtraBold')
grid(c,70,215,CITY,ILCE,283,rh=68)
for i,(a,b) in enumerate([('E1:G4 aralığını seç','Formüller > Seçimden Oluştur > yalnız “Üst satır”'),('A2’ye şehir listesi','Veri > Veri Doğrulama > Liste: =$E$1:$G$1'),('B2’ye ilçe listesi','Aynı yol > Liste: =DOLAYLI($A2)'),('A2’den şehri seç','B2’de yalnızca o şehrin ilçeleri çıkar.')]):
    y=670+i*140; c.box(70,y,940,122,r=20,shadow=False)
    c.d.ellipse(s(95,y+31,155,y+91),fill=EM); c.text(125,y+73,str(i+1),32,DARK,'ExtraBold','ms')
    c.text(185,y+54,a,36,WH,'ExtraBold',maxw=800); c.text(185,y+98,b,29,GO,'Medium',maxw=800)
c.save('slide_04_example.png')

# 5 - püf
c=C(5,(540,300))
c.pill(70,60,'PÜF NOKTA')
c.text(70,215,'Adda boşluk',80,WH,'ExtraBold'); c.text(70,308,'varsa?',80,EM,'ExtraBold')
c.text(70,400,'Excel adlarında boşluk olamaz.',38,GR,'SemiBold')
c.box(70,445,940,150)
c.text(540,540,'Beyaz Eşya  →  Beyaz_Eşya',48,WH,'ExtraBold','ms')
c.text(70,680,'B2 için liste kaynağı:',38,GR,'SemiBold')
c.box(50,715,980,250,fill=DARK,outline=GO,ow=3)
c.rich(0,820,[('=DOLAYLI(',WH),('YERİNEKOY(',EM)],58,center=True)
c.rich(0,915,[('$A2',GO),(';" ";"_"',WH),(')',EM),(')',WH)],58,center=True)
c.box(70,1030,940,180,fill=DE)
c.text(540,1100,'YERİNEKOY boşluğu alt çizgiye',38,WH,'ExtraBold','ms')
c.text(540,1160,'çevirir, ad eşleşir.',38,WH,'ExtraBold','ms')
c.save('slide_05_tip.png')

# 6 - özet
c=C(6,(150,900))
c.pill(70,60,'ÖZET',GO)
c.text(70,215,'Takılırsan',80,WH,'ExtraBold'); c.text(70,308,'bunlara bak',80,EM,'ExtraBold')
for i,(a,b) in enumerate([('Adlar eşleşiyor mu?','Formüller > Ad Yöneticisi’nden kontrol et.'),('“Kaynak hata” uyarısı mı?','A2 boşken çıkabilir; Evet deyip devam et.'),('Şehri sonradan değiştirdin mi?','Eski ilçe hücrede kalır; yeniden seç.'),('Ayraç ve sürüm','Türkçe Excel’de ( ; ). Eski sürümlerde de olur.')]):
    y=360+i*166; c.box(70,y,940,142); c.check(130,y+71,GO)
    c.text(185,y+60,a,39,WH,'ExtraBold',maxw=800); c.text(185,y+110,b,31,GR,'Medium',maxw=800)
c.box(70,1055,940,160,fill=DE,outline=GO)
c.text(540,1120,'Adlandır  •  Listele  •  DOLAYLI',38,WH,'ExtraBold','ms')
c.text(540,1175,'Bağımlı açılır listen hazır.',31,GO,'Medium','ms')
c.save('slide_06_summary.png')

# 7 - CTA
c=C(7,(540,800))
c.text(540,185,'Yanlış seçime',72,WH,'Black','ms'); c.text(540,310,'son!',128,EM,'Black','ms')
c.box(110,370,860,170,fill=EM,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'Form hazırlarken lazım olacak.',34,GR,'Medium','ms')
for i,(a,b) in enumerate([('Paylaş','Excel’de form hazırlayan arkadaşına gönder'),('Yorum yaz','Sen hangi listeleri birbirine bağlayacaksın?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=EM if i==2 else GO if i==0 else None)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
