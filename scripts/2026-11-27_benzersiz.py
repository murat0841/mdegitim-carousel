from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
BG=(0,0,0); EM=(45,226,214); DE=(38,20,72); GO=(178,132,255); WH=(245,248,246); GR=(172,166,192); RED=(255,99,99); CARD=(21,15,38); BL=(95,180,255)
LOGO=Image.open('assets/logo.png').convert('RGB')
def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(s_,n,glow=(900,150),bg=BG):
        s_.n=n; s_.im=Image.new('RGB',(W*S,H*S),bg)
        s_.glow(glow[0],glow[1],430,EM,70); s_.glow(80,1250,360,GO,26)
        s_.d=ImageDraw.Draw(s_.im)
        for x in range(0,W,72): s_.d.line(s(x,0,x,H),fill=(18,13,30),width=S) if n!=1 else None
        for y in range(0,H,72): s_.d.line(s(0,y,W,y),fill=(18,13,30),width=S) if n!=1 else None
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
        d.line(s(70,1252,1010,1252),fill=(58,42,96),width=S)
        d.rounded_rectangle(s(70,1272,134,1318),12*S,fill=EM); d.text(s(102,1295),'MD',font=font(25,'ExtraBold'),fill=BG,anchor='mm')
        d.text(s(150,1295),'@mdegitim',font=font(27,'SemiBold'),fill=WH,anchor='lm')
        d.text(s(1010,1295),f'{s_.n} / 7',font=font(26,'SemiBold'),fill=GR,anchor='rm')
        s_.im.resize((W,H),Image.LANCZOS).save('posts/2026-11-27-benzersiz/'+name)

LINE=(64,46,104)
def table(c,x,y,w,head,vals,rh,col,hi=()):
    c.box(x,y,w,rh*(len(vals)+1),r=18)
    c.d.rounded_rectangle(s(x,y,x+w,y+rh),18*S,fill=DE)
    c.text(x+w/2,y+rh/2+11,head,30,col,'ExtraBold','ms',maxw=w-20)
    for i,v in enumerate(vals):
        yy=y+rh*(i+1); c.d.line(s(x,yy,x+w,yy),fill=LINE,width=S)
        c.text(x+w/2,yy+rh/2+11,v,29,GO if i in hi else WH,'Bold' if i in hi else 'Medium','ms',maxw=w-20)
data=['Üretim','Bakım','Muhasebe','Üretim','Kalite','Bakım','Üretim','Muhasebe','Kalite']
uni=list(dict.fromkeys(data))

c=C(1,(180,800))
c.pill(70,60,'EXCEL FORMÜLÜ',GO)
c.text(540,215,'Aynı isim listede',88,WH,'Black','ms')
c.text(540,340,'5 KEZ Mİ VAR?',112,EM,'Black','ms')
c.text(540,410,'Tek formülle benzersiz liste: BENZERSİZ',36,GO,'SemiBold','ms')
c.logo(530,465,480,740,(85,90,870,1300))
for i in range(5):
    y=480+i*122; x=70+(i%2)*55
    c.box(x,y,390,96,fill=DE if i else CARD,outline=GO,r=20)
    c.text(x+30,y+62,'Ahmet Yılmaz',36,WH,'Bold'); c.text(x+360,y+62,f'×{i+1}',34,EM,'ExtraBold','rs')
c.text(70,1180,'Kaydır  →',36,EM,'ExtraBold')
c.save('slide_01_cover.png')

c=C(2,(900,200))
c.pill(70,60,'SORUN NE?',RED)
c.text(70,200,'Tekrarları elle',76,WH,'ExtraBold'); c.text(70,290,'silmek mi?',76,RED,'ExtraBold')
for i,(a,b) in enumerate([('Zaman alır','Liste uzadıkça kontrol zorlaşır.'),('Veri kaybı riski','Yanlış satırı silmek kolaydır.'),('İş tekrar eder','Yeni kayıt gelince baştan başlarsın.')]):
    y=345+i*160; c.box(70,y,940,138); c.check(130,y+69,RED,False)
    c.text(185,y+58,a,38,WH,'Bold'); c.text(185,y+105,b,29,GR,'Medium')
c.logo(630,850,375,360,(0,105,1024,1088))
c.text(70,950,'Bırak bunu',58,WH,'ExtraBold'); c.text(70,1022,'Excel yapsın.',58,EM,'ExtraBold')
c.text(70,1105,'Formül sıradaki slaytta  →',31,GR,'Medium')
c.save('slide_02_problem.png')

c=C(3,(150,200))
c.pill(70,60,'TEMEL MANTIK')
c.text(540,225,'Aralığı ver,',80,WH,'ExtraBold','ms'); c.text(540,320,'listeyi al.',80,GO,'ExtraBold','ms')
c.box(70,400,940,190,outline=EM)
c.rich(0,515,[('=BENZERSİZ(',WH),('A2:A10',EM),(')',WH)],62,center=True)
for i,(a,b) in enumerate([('Tek hücreye yaz','Sonuçlar aşağıdaki hücrelere kendiliğinden yayılır.'),('Kaynak veriye dokunmaz','Orijinal listen olduğu gibi kalır.'),('Güncel kalır','Aralıktaki veri değişince sonuç da değişir.')]):
    y=650+i*180; c.box(70,y,940,150)
    c.d.ellipse(s(105,y+38,179,y+112),fill=GO if i%2==0 else EM); c.text(142,y+89,str(i+1),38,BG,'ExtraBold','ms')
    c.text(215,y+65,a,40,WH,'ExtraBold'); c.text(215,y+114,b,29,GR,'Medium',maxw=770)
c.save('slide_03_main_info.png')

c=C(4,(900,1000))
c.pill(70,60,'UYGULAMA',GO)
c.text(70,200,'9 satırdan',76,WH,'ExtraBold'); c.text(70,290,'4 departmana',76,EM,'ExtraBold')
table(c,70,340,420,'A: Departman',data,68,WH)
table(c,590,340,420,'C: Sonuç',uni,68,EM,range(4))
c.text(540,540,'→',70,GO,'Bold','ms')
c.text(800,760,'C2 hücresine',34,WH,'Bold','ms'); c.text(800,810,'tek formül yazıldı.',34,GR,'Medium','ms')
c.box(70,1075,940,140,outline=EM)
c.rich(0,1163,[('C2:  ',GR),('=BENZERSİZ(',WH),('A2:A10',EM),(')',WH)],42,center=True)
c.save('slide_04_example.png')

c=C(5,(540,300))
c.pill(70,60,'PÜF NOKTA')
c.text(70,215,'Listeyi aynı anda',76,WH,'ExtraBold'); c.text(70,305,'alfabetik sırala',76,EM,'ExtraBold')
c.box(70,370,940,170,outline=GO)
c.rich(0,473,[('=SIRALA(',GO),('BENZERSİZ(',WH),('A2:A10',EM),(')',WH),(')',GO)],48,center=True)
table(c,290,590,500,'Sonuç (A → Z)',sorted(uni),82,EM)
c.box(70,1060,940,155,fill=DE)
c.text(540,1122,'#TAŞMA! hatası mı aldın?',38,GO,'ExtraBold','ms')
c.text(540,1176,'Sonucun yayılacağı hücreleri boşalt.',31,WH,'Medium','ms')
c.save('slide_05_tip.png')

c=C(6,(150,900))
c.pill(70,60,'ÖZET',GO)
c.text(70,215,'Hangi yöntem',76,WH,'ExtraBold'); c.text(70,305,'ne sunuyor?',76,EM,'ExtraBold')
c.box(70,370,940,640)
c.d.rounded_rectangle(s(70,370,1010,490),26*S,fill=DE)
c.text(110,443,'Özellik',32,GR,'Bold')
c.text(640,425,'Yinelenenleri',28,WH,'ExtraBold','ms'); c.text(640,463,'Kaldır',28,WH,'ExtraBold','ms')
c.text(875,443,'BENZERSİZ',30,EM,'ExtraBold','ms')
for i,(t,a,b) in enumerate([('Kaynak veriyi korur',False,True),('Sonuç otomatik güncellenir',False,True),('Formülle birleştirilir',False,True),('Eski sürümlerde çalışır',True,False)]):
    y=490+i*130
    c.text(110,y+76,t,31,WH,'SemiBold',maxw=440)
    for x,v in [(640,a),(875,b)]: c.check(x,y+65,EM if v else RED,v)
    if i: c.d.line(s(100,y,980,y),fill=LINE,width=S)
c.box(70,1055,940,160,outline=GO)
c.text(540,1120,'BENZERSİZ ve SIRALA: Microsoft 365,',33,GO,'Bold','ms')
c.text(540,1172,'Excel 2021 ve sonraki sürümler',31,WH,'Medium','ms')
c.save('slide_06_summary.png')

c=C(7,(540,800))
c.text(540,190,'Listen artık',92,WH,'Black','ms'); c.text(540,300,'tertemiz!',112,EM,'Black','ms')
c.box(110,370,860,170,fill=GO,r=40); c.text(540,478,'KAYDET',90,BG,'Black','ms')
c.text(540,615,'İhtiyaç anında formül elinin altında olsun.',33,GR,'Medium','ms')
for i,(a,b) in enumerate([('Paylaş','Listelerle boğuşan arkadaşına gönder'),('Yorum yaz','Sırada hangi formülü görmek istersin?'),('Takip et','@mdegitim ile yeni Excel ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=EM if i==2 else None)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,30,GR,'Medium','ms')
c.save('slide_07_cta.png')
