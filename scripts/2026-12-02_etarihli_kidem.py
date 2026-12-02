from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: kömür grisi + kırmızı + çelik gümüşü
BG=(0,0,0); WINE=(24,24,27); EM=(255,66,66); DE=(78,26,30); GO=(178,192,208); WH=(247,247,249); GR=(168,168,176); RED=(255,66,66); CARD=(41,41,46); LINE=(78,78,86)
import os; os.makedirs('posts/2026-12-02-etarihli-kidem',exist_ok=True)
LOGO=Image.open('assets/logo.png').convert('RGB')
def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(s_,n,glow=(900,150),bg=WINE):
        s_.n=n; s_.im=Image.new('RGB',(W*S,H*S),bg)
        s_.glow(glow[0],glow[1],430,EM,38); s_.glow(80,1250,360,EM,20)
        s_.d=ImageDraw.Draw(s_.im)
        for x in range(0,W,72): s_.d.line(s(x,0,x,H),fill=(36,36,40),width=S) if n!=1 else None
        for y in range(0,H,72): s_.d.line(s(0,y,W,y),fill=(36,36,40),width=S) if n!=1 else None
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
        s_.im.resize((W,H),Image.LANCZOS).save('posts/2026-12-02-etarihli-kidem/'+name)


# 1 - kapak: sağ üstte logo, dev kanca, altta sonuç kartı
c=C(1,(900,100),bg=BG)
c.logo(710,60,300,393,(35,40,990,1292),r=26)
c.pill(70,70,'EXCEL • ETARİHLİ',EM,BG)
c.text(70,200,'Yaş ve kıdemi',48,GR,'SemiBold'); c.text(70,262,'tek formülle bul',48,GR,'SemiBold')
c.text(70,640,'KIDEMİ',165,WH,'Black'); c.text(70,790,'ELLE',165,EM,'Black'); c.text(70,940,'SAYMA!',165,WH,'Black')
c.box(70,1000,940,190,fill=CARD,r=28,outline=EM,ow=3)
c.text(110,1075,'Giriş: 15.03.2019',40,GR,'SemiBold')
c.text(110,1148,'7 yıl 8 ay',70,EM,'Black')
c.text(970,1148,'→',70,WH,'Black','rs')
c.save('slide_01_cover.png')

# 2 - sorun
c=C(2,(900,200))
c.pill(70,60,'SORUN NE?',RED)
c.text(70,200,'Yıl farkı almak',76,WH,'ExtraBold'); c.text(70,290,'yanlış çıkarır',76,RED,'ExtraBold')
for i,(a,b) in enumerate([('Eksik ya da fazla yıl','=YIL(BUGÜN())-YIL(A2) günü saymaz.'),('Ay hesabı karışır','Yılı ve kalan ayı ayrı bulmak zor.'),('Her gün güncellemek','Elle yazdığın sonuç eskiyip kalır.')]):
    y=345+i*160; c.box(70,y,940,138); c.check(130,y+69,RED,False)
    c.text(185,y+58,a,38,WH,'Bold'); c.text(185,y+105,b,31,GR,'Medium',maxw=800)
c.logo(630,850,375,360,(0,105,1024,1088))
c.text(70,950,'Excel’in gizli',54,WH,'ExtraBold'); c.text(70,1022,'fonksiyonu var.',54,EM,'ExtraBold')
c.text(70,1105,'Adı sıradaki slaytta  →',31,GR,'Medium')
c.save('slide_02_problem.png')

# 3 - ana bilgi
c=C(3,(150,200))
c.pill(70,60,'TEMEL MANTIK')
c.text(540,225,'İki tarih arası',80,WH,'ExtraBold','ms'); c.text(540,318,'farkı bulur.',80,EM,'ExtraBold','ms')
c.box(70,385,940,150,outline=EM)
c.rich(540,478,[('=ETARİHLİ(',EM),('A2',WH),(';',GR),('B2',WH),(';',GR),('"Y"',GO),(')',EM)],46,center=True)
for i,(a,b,col) in enumerate([('A2','Başlangıç tarihi (giriş, doğum)',WH),('B2','Bitiş tarihi (ya da BUGÜN())',GO),('"Y"','Birim: tam yıl',EM)]):
    y=575+i*125; c.box(70,y,940,105)
    c.text(110,y+68,a,40,col,'ExtraBold',mono=True); c.text(290,y+66,b,32,WH,'Medium',maxw=700)
c.box(70,960,940,250,fill=DE)
c.text(110,1020,'Birimler',34,GR,'SemiBold')
for i,(a,b) in enumerate([('"Y"','tam yıl'),('"M"','tam ay'),('"D"','gün'),('"YM"','yıldan kalan ay')]):
    x=110+(i%2)*460; y=1085+(i//2)*70
    c.text(x,y,a,36,EM,'ExtraBold',mono=True); c.text(x+110 if len(a)==3 else x+135,y,b,34,WH,'SemiBold',maxw=300)
c.save('slide_03_main_info.png')

# 4 - örnek
c=C(4,(900,1100))
c.pill(70,50,'ÖRNEK',GO)
c.text(70,178,'Kıdemi yıl ve ay yaz',66,WH,'ExtraBold')
c.box(50,215,980,520,fill=(14,14,17),r=24,outline=GO)
cols=[70,370,670]; hd=['A  Giriş','B  Bitiş','C  Kıdem']
for x,h in zip(cols,hd): c.text(x+20,285,h,30,GO,'ExtraBold')
c.d.line(s(70,310,1010,310),fill=LINE,width=2*S)
rows=[('15.03.2019','02.12.2026','7 yıl 8 ay'),('01.09.2022','02.12.2026','4 yıl 3 ay'),('20.11.2025','02.12.2026','1 yıl 0 ay')]
for r,(a,b,k) in enumerate(rows):
    y=380+r*130
    if r%2==0: c.d.rectangle(s(70,y-62,1010,y+54),fill=(26,26,30))
    c.text(90,y+10,a,40,WH,'Bold'); c.text(390,y+10,b,40,WH,'Bold'); c.text(690,y+10,k,44,EM,'ExtraBold')
c.box(50,765,980,250,fill=CARD,r=24,outline=EM)
c.text(80,815,'C2 hücresine yaz:',30,GR,'SemiBold')
c.rich(80,880,[('=ETARİHLİ(A2;B2;',WH),('"Y"',GO),(')&',EM),('" yıl "',GO),('&',EM)],36)
c.rich(80,950,[('ETARİHLİ(A2;B2;',WH),('"YM"',GO),(')&',EM),('" ay"',GO)],36)
c.box(70,1055,940,150,fill=DE)
c.text(540,1118,'& işareti sayıyı yazıyla birleştirir.',36,WH,'ExtraBold','ms')
c.text(540,1172,'Aşağı sürükle, hepsi hazır.',34,EM,'SemiBold','ms')
c.save('slide_04_example.png')

# 5 - püf
c=C(5,(540,300))
c.pill(70,60,'PÜF NOKTA')
c.text(70,215,'4 dikkat',80,WH,'ExtraBold'); c.text(70,308,'noktası',80,EM,'ExtraBold')
for i,(a,b) in enumerate([('Listede çıkmaz','Fonksiyonu elle yazman gerekir.'),('Sıra önemli','Başlangıç, bitişten büyükse #SAYI! gelir.'),('"MD" kullanma','Hatalı sonuç verebilir. Gün için "D".'),('Gerçek tarih şart','Metin gibi duran tarihler çalışmaz.')]):
    y=360+i*166; c.box(70,y,940,142)
    c.d.ellipse(s(105,y+34,179,y+108),fill=EM if i%2==0 else GO); c.text(142,y+85,str(i+1),38,BG,'ExtraBold','ms')
    c.text(215,y+62,a,42,WH,'ExtraBold'); c.text(215,y+111,b,31,GR,'Medium',maxw=770)
c.box(70,1045,940,170,fill=DE)
c.text(540,1112,'Yaş için de aynısı:',38,WH,'ExtraBold','ms')
c.text(540,1175,'=ETARİHLİ(D2;BUGÜN();"Y")',40,EM,'ExtraBold','ms',mono=True)
c.save('slide_05_tip.png')

# 6 - özet
c=C(6,(150,900))
c.pill(70,60,'ÖZET',GO)
c.text(70,215,'Bilmen',80,WH,'ExtraBold'); c.text(70,308,'gerekenler',80,EM,'ExtraBold')
for i,(a,b) in enumerate([('Hangi sürümlerde?','Excel 2007 ve sonrası; hepsinde çalışır.'),('Ayraç nedir?','Türkçe Excel’de noktalı virgül ( ; ).'),('İngilizce Excel','Adı DATEDIF, ayraç virgül ( , ).'),('Güncel kalır mı?','BUGÜN() ile her açılışta yenilenir.')]):
    y=360+i*166; c.box(70,y,940,142); c.check(130,y+71,EM)
    c.text(185,y+60,a,39,WH,'ExtraBold'); c.text(185,y+110,b,31,GR,'Medium',maxw=800)
c.box(70,1055,940,160,fill=DE,outline=GO)
c.text(540,1120,'Tam yıl "Y"  •  Kalan ay "YM"',35,WH,'ExtraBold','ms')
c.text(540,1175,'Gün için "D" kullan.',31,GO,'Medium','ms')
c.save('slide_06_summary.png')

# 7 - CTA
c=C(7,(540,800))
c.text(540,185,'Elle saymak',72,WH,'Black','ms'); c.text(540,310,'bitti!',128,EM,'Black','ms')
c.box(110,370,860,170,fill=EM,r=40); c.text(540,487,'KAYDET',90,BG,'Black','ms')
c.text(540,615,'Bordro ve rapor günü formül elinin altında.',34,GR,'Medium','ms')
for i,(a,b) in enumerate([('Paylaş','Kıdemi elle sayan iş arkadaşına gönder'),('Yorum yaz','Sırada hangi Excel konusunu görmek istersin?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=EM if i==2 else GO if i==0 else None)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
