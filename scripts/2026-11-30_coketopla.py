from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: gece laciverti + turuncu + buz mavisi
BG=(0,0,0); NAVY=(6,12,28); EM=(255,138,61); DE=(22,42,86); GO=(122,196,255); WH=(246,248,252); GR=(164,176,200); RED=(255,92,112); CARD=(13,24,50)
LOGO=Image.open('assets/logo.png').convert('RGB')
def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(s_,n,glow=(900,150),bg=NAVY):
        s_.n=n; s_.im=Image.new('RGB',(W*S,H*S),bg)
        s_.glow(glow[0],glow[1],430,EM,70); s_.glow(80,1250,360,GO,26)
        s_.d=ImageDraw.Draw(s_.im)
        for x in range(0,W,72): s_.d.line(s(x,0,x,H),fill=(13,23,47),width=S) if n!=1 else None
        for y in range(0,H,72): s_.d.line(s(0,y,W,y),fill=(13,23,47),width=S) if n!=1 else None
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
        d.line(s(70,1252,1010,1252),fill=(40,64,118),width=S)
        d.rounded_rectangle(s(70,1272,134,1318),12*S,fill=EM); d.text(s(102,1295),'MD',font=font(25,'ExtraBold'),fill=BG,anchor='mm')
        d.text(s(150,1295),'@mdegitim',font=font(27,'SemiBold'),fill=WH,anchor='lm')
        d.text(s(1010,1295),f'{s_.n} / 7',font=font(26,'SemiBold'),fill=GR,anchor='rm')
        s_.im.resize((W,H),Image.LANCZOS).save('posts/2026-11-30-coketopla/'+name)

LINE=(44,70,128)
rows=[('Ankara','Kalem',120),('İzmir','Defter',200),('Ankara','Defter',150),('Ankara','Kalem',80),
      ('İzmir','Kalem',90),('Ankara','Defter',250),('İzmir','Defter',110),('Ankara','Kalem',100)]
hit=[i for i,(a,b,_) in enumerate(rows) if a=='Ankara' and b=='Kalem']
assert sum(rows[i][2] for i in hit)==300
assert sum(t for a,_,t in rows if a=='Ankara' and t>=100)==620

# 1 - kapak: üstte dev başlık, altta solda filtre akışı, sağda logo
c=C(1,(1000,60),bg=BG)
c.d.rectangle(s(0,0,22,1220),fill=EM)
c.pill(70,55,'EXCEL FORMÜLÜ',GO)
c.text(70,262,'FİLTRELE,',132,WH,'Black')
c.text(70,402,'SEÇ, TOPLA…',116,WH,'Black')
c.text(70,545,'YETER!',150,EM,'Black')
c.text(72,615,'Şartlı toplamı tek formülle al: ÇOKETOPLA',36,GO,'SemiBold')
for i,(a,b) in enumerate([('1. ŞART','Ankara'),('2. ŞART','Kalem')]):
    y=665+i*165; c.box(70,y,400,128,fill=CARD,outline=GO)
    c.text(105,y+45,a,25,GR,'Bold'); c.text(105,y+100,b,48,WH,'ExtraBold')
    c.text(270,y+158,'+' if i==0 else '=',40,EM,'Black','ms')
c.box(70,995,400,128,fill=EM)
c.text(270,1083,'300',76,BG,'Black','ms')
c.logo(525,655,485,540,(65,95,905,1030))
c.text(70,1195,'Kaydır  →',36,EM,'ExtraBold')
c.save('slide_01_cover.png')

c=C(2,(900,200))
c.pill(70,60,'SORUN NE?',RED)
c.text(70,200,'Her rapor için',76,WH,'ExtraBold'); c.text(70,290,'yeniden filtre mi?',76,RED,'ExtraBold')
for i,(a,b) in enumerate([('Zaman alır','Her şehir ve ürün için baştan seçersin.'),('Sonuç kaybolur','Filtre değişince alttaki toplam da değişir.'),('Hata riski','Elle kopyalanan toplam güncellenmez.')]):
    y=345+i*160; c.box(70,y,940,138); c.check(130,y+69,RED,False)
    c.text(185,y+58,a,38,WH,'Bold'); c.text(185,y+105,b,29,GR,'Medium',maxw=800)
c.logo(630,850,375,360,(0,105,1024,1088))
c.text(70,950,'Şartları yaz,',54,WH,'ExtraBold'); c.text(70,1022,'Excel toplasın.',54,EM,'ExtraBold')
c.text(70,1105,'Formül sıradaki slaytta  →',31,GR,'Medium')
c.save('slide_02_problem.png')

c=C(3,(150,200))
c.pill(70,60,'TEMEL MANTIK')
c.text(540,225,'Önce toplanacak,',76,WH,'ExtraBold','ms'); c.text(540,315,'sonra şartlar.',76,GO,'ExtraBold','ms')
c.box(70,385,940,290,outline=EM)
c.rich(0,470,[('=ÇOKETOPLA(',WH),('toplam_aralığı',EM),(';',WH)],46,center=True)
c.rich(0,545,[('ölçüt_aralığı1',GO),('; ',WH),('ölçüt1',GO),(';',WH)],46,center=True)
c.rich(0,620,[('ölçüt_aralığı2; ölçüt2',GR),(')',WH)],46,center=True)
for i,(a,b,col) in enumerate([('Toplam aralığı','Hangi sayılar toplanacak?',EM),('Ölçüt aralığı','Şart hangi sütunda aranacak?',GO),('Ölçüt','Hangi değere uyan satırlar?',GO)]):
    y=720+i*170; c.box(70,y,940,142)
    c.d.ellipse(s(105,y+34,179,y+108),fill=col); c.text(142,y+85,str(i+1),38,BG,'ExtraBold','ms')
    c.text(215,y+62,a,40,WH,'ExtraBold'); c.text(215,y+111,b,30,GR,'Medium')
c.save('slide_03_main_info.png')

c=C(4,(900,1000))
c.pill(70,60,'UYGULAMA',GO)
c.text(70,200,'Ankara’da kaç TL',72,WH,'ExtraBold'); c.text(70,285,'kalem satıldı?',72,EM,'ExtraBold')
x0=70; cols=[(70,110,''),(180,300,'A: Şehir'),(480,280,'B: Ürün'),(760,250,'C: Tutar')]
y0=320; rh=66
c.box(70,y0,940,rh*9,r=18)
c.d.rounded_rectangle(s(70,y0,1010,y0+rh),18*S,fill=DE)
for x,w,h in cols:
    if h: c.text(x+w/2,y0+44,h,31,GO,'ExtraBold','ms')
c.text(125,y0+44,'1',27,GR,'Bold','ms')
for i,(a,b,t) in enumerate(rows):
    y=y0+rh*(i+1); on=i in hit
    if on: c.d.rectangle(s(180,y,1008,y+rh),fill=(92,50,30))
    c.d.line(s(70,y,1010,y),fill=LINE,width=S)
    c.text(125,y+44,str(i+2),27,GR,'Medium','ms')
    for (x,w,_),v in zip(cols[1:],(a,b,str(t))):
        c.text(x+w/2,y+44,v,32,EM if on and x==760 else WH,'ExtraBold' if on else 'Medium','ms')
c.box(70,935,940,180,outline=EM)
c.rich(0,1010,[('=ÇOKETOPLA(',WH),('C2:C9',EM),(';',WH)],42,center=True)
c.rich(0,1080,[('A2:A9',GO),('; "Ankara"; ',WH),('B2:B9',GO),('; "Kalem")',WH)],42,center=True)
c.box(70,1135,940,90,fill=EM)
c.text(540,1195,'120 + 80 + 100 = 300 TL',42,BG,'ExtraBold','ms')
c.save('slide_04_example.png')

c=C(5,(540,300))
c.pill(70,60,'PÜF NOKTA')
c.text(70,215,'Ölçütü formüle',76,WH,'ExtraBold'); c.text(70,305,'gömme, hücreden al',72,EM,'ExtraBold')
c.text(70,385,'F2: Şehir      G2: Ürün',34,GR,'SemiBold')
c.box(70,420,940,200,outline=GO)
c.rich(0,505,[('=ÇOKETOPLA(',WH),('C2:C9',EM),(';',WH)],44,center=True)
c.rich(0,575,[('A2:A9; ',WH),('F2',GO),('; B2:B9; ',WH),('G2',GO),(')',WH)],44,center=True)
c.text(70,720,'“100 ve üzeri” gibi şartlar için',38,WH,'ExtraBold')
c.text(70,775,'H2 hücresine 100 yaz:',32,GR,'Medium')
c.box(70,810,940,200,outline=EM)
c.rich(0,895,[('=ÇOKETOPLA(C2:C9; A2:A9; F2;',WH)],40,center=True)
c.rich(0,965,[('C2:C9; ',WH),('">="&H2',EM),(')',WH)],44,center=True)
c.box(70,1055,940,160,fill=DE)
c.text(540,1118,'F2 = Ankara, H2 = 100 ise',34,GR,'Medium','ms')
c.text(540,1178,'sonuç: 620 TL',44,GO,'ExtraBold','ms')
c.save('slide_05_tip.png')

c=C(6,(150,900))
c.pill(70,60,'ÖZET',GO)
c.text(70,215,'ETOPLA mı,',76,WH,'ExtraBold'); c.text(70,305,'ÇOKETOPLA mı?',76,EM,'ExtraBold')
for y,name,desc,parts,col in [(370,'ETOPLA','Tek şart. Toplam aralığı sonda.',[('=ETOPLA(aralık; ölçüt; ',WH),('toplam_aralığı',EM),(')',WH)],GO),
    (630,'ÇOKETOPLA','1 – 127 şart. Toplam aralığı başta.',[('=ÇOKETOPLA(',WH),('toplam_aralığı',EM),('; …)',WH)],EM)]:
    c.box(70,y,940,230,outline=col)
    c.text(110,y+65,name,46,col,'Black'); c.text(110,y+118,desc,32,GR,'Medium')
    c.rich(0,y+190,parts,34,center=True)
c.box(70,900,940,150,fill=DE)
c.text(540,958,'Tüm aralıklar aynı boyutta olmalı.',36,WH,'ExtraBold','ms')
c.text(540,1012,'Farklı olursa #DEĞER! hatası alırsın.',32,GO,'Medium','ms')
c.box(70,1085,940,130)
c.text(540,1140,'Şartların hepsi aynı satırda sağlanmalı (VE).',31,WH,'SemiBold','ms')
c.text(540,1187,'ÇOKETOPLA: Excel 2007 ve sonrası',29,GR,'Medium','ms')
c.save('slide_06_summary.png')

c=C(7,(540,800))
c.text(540,190,'Filtreyle',92,WH,'Black','ms'); c.text(540,300,'vedalaş!',112,EM,'Black','ms')
c.box(110,370,860,170,fill=EM,r=40); c.text(540,487,'KAYDET',90,BG,'Black','ms')
c.text(540,615,'Rapor hazırlarken formül elinin altında olsun.',33,GR,'Medium','ms')
for i,(a,b) in enumerate([('Paylaş','Her gün filtre yapan arkadaşına gönder'),('Yorum yaz','Hangi raporda zorlanıyorsun?'),('Takip et','@mdegitim ile yeni Excel ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=EM if i==2 else None)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,30,GR,'Medium','ms')
c.save('slide_07_cta.png')
