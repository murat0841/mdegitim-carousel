from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
OUT='posts/2026-12-17-iki-liste-karsilastirma/'; os.makedirs(OUT,exist_ok=True)
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: sicak vizon + kobalt mavisi + fistik yesili
BGC=(58,48,45); BK=(0,0,0); OR=(108,158,255); OK=(192,224,104); WH=(250,248,245); GR=(198,188,180)
CARD=(76,64,59); LINE=(126,110,101); DARK=(31,25,23); HEAD=(98,83,76); RED=(255,112,96)
LOGO=Image.open('assets/logo.png').convert('RGB'); CROP=(40,105,870,1000)

def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(c,n,glow=(900,150),bg=BGC):
        c.n=n; c.im=Image.new('RGB',(W*S,H*S),bg)
        c.glow(glow[0],glow[1],430,OR,20); c.glow(80,1250,360,OK,14)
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
    def pill(c,x,y,t,fill=OR,col=DARK):
        f=font(26,'ExtraBold'); wd=c.tw(t,f)+44
        c.d.rounded_rectangle(s(x,y,x+wd,y+50),25*S,fill=fill); c.d.text(s(x+22,y+25),t,font=f,fill=col,anchor='lm')
    def logo(c,x,y,w,r=30):
        im=LOGO.crop(CROP); h=round(w*im.height/im.width)
        c.box(x-5,y-5,w+10,h+10,fill=OR,r=r+5)
        im=im.resize((w*S,h*S),Image.LANCZOS); m=Image.new('L',im.size,0)
        ImageDraw.Draw(m).rounded_rectangle([0,0,w*S-1,h*S-1],r*S,fill=255); c.im.paste(im,(x*S,y*S),m)
        return h
    def save(c,name):
        d=c.d
        d.line(s(70,1252,1010,1252),fill=LINE,width=S)
        d.rounded_rectangle(s(70,1272,134,1318),12*S,fill=OR); d.text(s(102,1295),'MD',font=font(25,'ExtraBold'),fill=DARK,anchor='mm')
        d.text(s(150,1295),'@mdegitim',font=font(27,'SemiBold'),fill=WH,anchor='lm')
        d.text(s(1010,1295),f'{c.n} / 7',font=font(26,'SemiBold'),fill=GR,anchor='rm')
        c.im.resize((W,H),Image.LANCZOS).save(OUT+name)


L1=['Ayşe','Mehmet','Zeynep','Can','Elif','Burak']
L2=['Elif','Ayşe','Burak','Can']
F1='=EĞER(EĞERSAY($D$2:$D$100;A2)=0;'

def chip(c,x,y,w,h,t,fill=CARD,col=WH,outline=LINE,sz=36):
    c.box(x,y,w,h,fill=fill,r=18,outline=outline,ow=3)
    c.text(x+w/2,y+h/2+sz*.36,t,sz,col,'ExtraBold','ms',maxw=w-20)

# 1 kapak: ustte dev kanca, ortada eslestirme cizgileri
c=C(1,(900,200),bg=BK)
c.pill(70,55,'EXCEL • LİSTE KARŞILAŞTIRMA',OK,DARK)
c.text(70,220,'İki liste var.',76,WH,'ExtraBold')
c.text(70,374,'KİM EKSİK?',150,OR,'Black',maxw=940)
c.text(90,446,'KAYITLI',28,GR,'ExtraBold'); c.text(990,446,'ÖDEYEN',28,GR,'ExtraBold','rs')
for j,n in enumerate(L2):
    i=L1.index(n); y1=465+i*82+34; y2=506+j*107+34
    c.d.line(s(400,y1,680,y2),fill=OK,width=5*S)
    for p in ((400,y1),(680,y2)): c.d.ellipse(s(p[0]-9,p[1]-9,p[0]+9,p[1]+9),fill=OK)
for i,n in enumerate(L1):
    miss=n not in L2; y=465+i*82
    chip(c,80,y,320,68,n,DARK if miss else CARD,RED if miss else WH,RED if miss else LINE,34)
    if miss: c.text(450,y+50,'?',50,RED,'Black','ms')
for j,n in enumerate(L2): chip(c,680,506+j*107,320,68,n,sz=34)
h=c.logo(70,995,215,24)
c.text(340,1070,'Gözle tek tek arama.',42,WH,'ExtraBold')
c.text(340,1128,'Tek formül: EĞERSAY',42,OK,'ExtraBold')
c.text(340,1195,'Kaydır  →',34,OR,'ExtraBold')
c.save('slide_01_cover.png')

# 2 sorun
c=C(2)
c.pill(70,60,'SORUN NE?',OK,DARK)
c.text(70,210,'200 kayıt,',84,WH,'ExtraBold'); c.text(70,310,'180 ödeme.',84,OR,'Black')
c.text(70,400,'Ödemeyen 20 kişi kim?',50,OK,'ExtraBold')
for i,t in enumerate(['İki listeyi yan\nyana gözle\ntaramak.','Ctrl + F ile\nisimleri tek tek\naramak.','Birini atlayıp\nbaştan\nbaşlamak.']):
    y=540+i*205; c.d.ellipse(s(75,y-30,105,y),fill=RED)
    for j,l in enumerate(t.split('\n')): c.text(130,y+j*50,l,40,WH,'Bold',maxw=470)
c.logo(640,530,370)
c.text(540,1200,'Formül her satıra cevabı yazsın.',42,OR,'ExtraBold','ms')
c.save('slide_02_problem.png')

# 3 formul
c=C(3,(950,100))
c.pill(70,50,'FORMÜL')
c.text(70,200,'B2 hücresine yaz,',72,WH,'ExtraBold'); c.text(70,292,'aşağı doldur',72,OR,'Black')
c.box(60,350,960,240,fill=DARK,outline=OR,ow=3)
c.rich(445,[('=EĞER(',WH),('EĞERSAY($D$2:$D$100;A2)',OK),('=0;',WH)],34)
c.rich(530,[('"Ödemedi";"Ödedi")',WH)],44)
for i,(a,b,col) in enumerate([('$D$2:$D$100','Ödeyenler listesi. $ işareti aralığı sabitler.',OK),
    ('A2','Listede aradığın isim.',OR),('=0','Hiç bulunamadıysa: Ödemedi',RED)]):
    y=640+i*165; c.box(70,y,940,140)
    c.text(105,y+60,a,42,col,'Black',mono=True); c.text(105,y+112,b,34,WH,'SemiBold',maxw=870)
c.text(540,1200,'EĞERSAY: aranan değer kaç kez geçiyor, onu sayar.',30,GR,'Medium','ms')
c.save('slide_03_main_info.png')

# 4 ornek tablo
c=C(4,(150,1100))
c.pill(70,50,'ÖRNEK',OK,DARK)
c.text(70,195,'Sonuç anında görünür',68,WH,'ExtraBold')
def table(x,y,cols,widths,rows):
    rh=90; W_=sum(widths)+60
    c.box(x,y,W_,rh*(len(rows)+2),fill=DARK,outline=LINE,r=20)
    c.d.rounded_rectangle(s(x+3,y+3,x+W_-3,y+rh*2),18*S,fill=HEAD,corners=(True,True,False,False))
    xx=x+60
    for k,(h_,wd) in enumerate(zip(cols,widths)):
        c.text(xx+wd/2,y+55,h_[0],28,GR,'ExtraBold','ms'); c.text(xx+wd/2,y+rh+58,h_[1],30,WH,'ExtraBold','ms'); xx+=wd
    for i,r in enumerate(rows):
        yy=y+rh*(i+2); c.d.line(s(x+3,yy,x+W_-3,yy),fill=LINE,width=S)
        c.text(x+30,yy+57,str(i+2),26,GR,'Bold','ms'); xx=x+60
        for t,wd in zip(r,widths):
            col=RED if t=='Ödemedi' else OK if t=='Ödedi' else WH
            c.text(xx+wd/2,yy+58,t,34,col,'ExtraBold' if col!=WH else 'SemiBold','ms'); xx+=wd
table(60,260,[('A','Kayıtlı'),('B','Durum')],[220,240],[(n,'Ödedi' if n in L2 else 'Ödemedi') for n in L1])
table(690,260,[('D','Ödeyen')],[270],[(n,) for n in L2])
c.box(70,1055,940,150,fill=CARD)
c.text(540,1117,'Mehmet ve Zeynep ödememiş.',44,OR,'Black','ms')
c.text(540,1172,'Liste uzasa da formül aynı kalır (100. satıra kadar).',30,GR,'Medium','ms',maxw=900)
c.save('slide_04_example.png')

# 5 puf nokta
c=C(5,(540,300))
c.pill(70,50,'PÜF NOKTA',OK,DARK)
c.text(70,190,'Eksikleri ayrı',76,WH,'ExtraBold'); c.text(70,285,'liste olarak al',76,OR,'Black')
c.pill(70,325,'Excel 2021 / Microsoft 365',OR,DARK)
c.box(60,400,960,200,fill=DARK,outline=OR,ow=3)
c.rich(485,[('=FİLTRE(A2:A7;',WH)],40)
c.rich(555,[('EĞERSAY(D2:D100;A2:A7)',OK),('=0;"Eksik yok")',WH)],34)
for i,n in enumerate(['Mehmet','Zeynep']): chip(c,190+i*370,630,330,85,n,CARD,WH,OK,40)
c.box(70,770,940,420)
c.text(540,850,'İsim var ama "Ödemedi" mi diyor?',44,RED,'ExtraBold','ms',maxw=890)
c.text(540,915,'Sonda ya da başta gizli boşluk olabilir.',34,WH,'SemiBold','ms')
c.text(540,980,'Boş bir sütunda temizle:',34,GR,'Medium','ms')
c.box(330,1015,420,90,fill=DARK,outline=LINE,r=18); c.rich(1074,[('=KIRP(A2)',OK)],42)
c.text(540,1155,'Sonra Değer olarak yapıştır. İki listede de yap.',30,GR,'Medium','ms',maxw=900)
c.save('slide_05_tip.png')

# 6 ozet
c=C(6,(150,900))
c.pill(70,50,'ÖZET')
c.text(70,195,'Aklında kalsın',80,WH,'ExtraBold')
for i,(a,b) in enumerate([('EĞERSAY = 0','Aranan isim diğer listede yok.'),
    ('Aralığı $ ile sabitle','Aşağı doldururken liste kaymasın.'),
    ('Büyük / küçük harf fark etmez','"ayşe" ile "AYŞE"... aynı sayılır.'),
    ('Aynı isimli kişiler varsa','İsim yerine numara ya da kod karşılaştır.')]):
    if i==2: b='"can" ile "CAN" aynı sayılır.'
    y=250+i*230; c.box(70,y,940,200); col=OK if i%2 else OR
    c.d.ellipse(s(100,y+42,156,y+98),fill=col); c.text(128,y+82,str(i+1),32,DARK,'ExtraBold','ms')
    c.text(185,y+86,a,42,WH,'ExtraBold',maxw=800); c.text(100,y+160,b,35,col,'SemiBold',maxw=890)
c.save('slide_06_summary.png')

# 7 CTA
c=C(7,(540,800))
c.text(540,185,'Gözle aramayı',84,WH,'Black','ms'); c.text(540,305,'bırak!',110,OR,'Black','ms')
c.box(110,370,860,170,fill=OK,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'Formül lazım olduğunda elinin altında olsun.',34,GR,'Medium','ms')
for i,(a,b) in enumerate([('Paylaş','Liste karşılaştıran iş arkadaşına gönder'),('Yorum yaz','Sen iki listeyi nasıl karşılaştırıyorsun?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=OR if i==2 else OK if i==0 else None,ow=3)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
