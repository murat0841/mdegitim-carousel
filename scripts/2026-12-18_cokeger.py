from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
OUT='posts/2026-12-18-cokeger/'; os.makedirs(OUT,exist_ok=True)
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: koyu murekkep yesili + seftali pembe + sari
BGC=(10,52,50); BK=(0,0,0); OR=(255,128,150); OK=(255,214,90); WH=(250,248,245); GR=(178,200,196)
CARD=(20,76,72); LINE=(54,116,110); DARK=(5,30,29); HEAD=(34,98,92); RED=(255,96,96)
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


def chip(c,x,y,w,h,t,fill=CARD,col=WH,outline=LINE,sz=36):
    c.box(x,y,w,h,fill=fill,r=18,outline=outline,ow=3)
    c.text(x+w/2,y+h/2+sz*.36,t,sz,col,'ExtraBold','ms',maxw=w-20)

# 1 kapak: eger merdiveni ustu cizili, altta dev ÇOKEĞER
c=C(1,(540,1000),bg=BK)
c.pill(70,55,'EXCEL • ÇOKEĞER',OK,DARK)
c.text(70,200,'Bu merdiveni',70,WH,'ExtraBold'); c.text(70,280,'hâlâ mı yazıyorsun?',70,WH,'ExtraBold')
ladder=['=EĞER(','EĞER(','EĞER(','EĞER(']
for i,t in enumerate(ladder):
    x=90+i*70; y=390+i*92; w=c.text(x,y,t,68,GR,'Bold','ls',mono=True)
    c.d.line(s(x-10,y-24,x+w+10,y-24),fill=RED,width=6*S)
c.text(70,860,')))) ',60,RED,'Bold','ls',mono=True)
c.text(70,1010,'TEK İŞLEV:',50,OK,'ExtraBold')
c.text(70,1150,'ÇOKEĞER',150,OR,'Black',maxw=940)
c.logo(740,420,270,24)
c.save('slide_01_cover.png')

# 2 sorun
c=C(2)
c.pill(70,60,'SORUN NE?',OK,DARK)
c.text(70,210,'İç içe EĞER',84,WH,'ExtraBold'); c.text(70,310,'karışır.',84,OR,'Black')
c.text(70,400,'Parantezi kim sayacak?',50,OK,'ExtraBold')
for i,t in enumerate(['Her şart için\nbir EĞER daha\nyazmak.','Sonunda\nparantez\nsaymak.','Bir parantez\neksikse formül\nhata verir.']):
    y=540+i*205; c.d.ellipse(s(75,y-30,105,y),fill=RED)
    for j,l in enumerate(t.split('\n')): c.text(130,y+j*50,l,40,WH,'Bold',maxw=470)
c.logo(640,530,370)
c.text(540,1200,'Şartları alt alta, sade yaz.',42,OR,'ExtraBold','ms')
c.save('slide_02_problem.png')

# 3 formul
c=C(3,(950,100))
c.pill(70,50,'YAPI')
c.text(70,200,'Şart, sonuç;',72,WH,'ExtraBold'); c.text(70,292,'şart, sonuç...',72,OR,'Black')
c.box(60,350,960,240,fill=DARK,outline=OR,ow=3)
c.rich(445,[('=ÇOKEĞER(',WH),('şart1',OK),(';',WH),('sonuç1',OR),(';',WH)],36)
c.rich(530,[('şart2',OK),(';',WH),('sonuç2',OR),(';...)',WH)],44)
for i,(a,b,col) in enumerate([('şart','Doğru ya da yanlış çıkan sınama.',OK),
    ('sonuç','Şart doğruysa hücreye yazılan değer.',OR),('Sıra','İlk doğru şart kazanır, gerisine bakılmaz.',RED)]):
    y=640+i*165; c.box(70,y,940,140)
    c.text(105,y+60,a,42,col,'Black',mono=True); c.text(105,y+112,b,34,WH,'SemiBold',maxw=870)
c.text(540,1200,'Excel 2019, 2021 ve Microsoft 365\'te çalışır.',30,GR,'Medium','ms')
c.save('slide_03_main_info.png')

# 4 ornek tablo
c=C(4,(150,1100))
c.pill(70,50,'ÖRNEK',OK,DARK)
c.text(70,195,'Satışa göre prim grubu',68,WH,'ExtraBold')
rows=[('Ali','120.000','Altın'),('Ayşe','65.000','Gümüş'),('Can','22.000','Bronz'),('Elif','8.000','Prim yok')]
widths=[210,280,330]; x=60; y=250; rh=90; W_=sum(widths)+60
c.box(x,y,W_,rh*(len(rows)+1),fill=DARK,outline=LINE,r=20)
c.d.rounded_rectangle(s(x+3,y+3,x+W_-3,y+rh),18*S,fill=HEAD,corners=(True,True,False,False))
xx=x+30
for h_,wd in zip(['Ad','Satış (B)','Grup (C)'],widths):
    c.text(xx+wd/2,y+58,h_,30,GR,'ExtraBold','ms'); xx+=wd
cols={'Altın':OK,'Gümüş':WH,'Bronz':OR,'Prim yok':RED}
for i,r in enumerate(rows):
    yy=y+rh*(i+1); c.d.line(s(x+3,yy,x+W_-3,yy),fill=LINE,width=S); xx=x+30
    for k,(t,wd) in enumerate(zip(r,widths)):
        c.text(xx+wd/2,yy+58,t,36,cols[t] if k==2 else WH,'ExtraBold','ms'); xx+=wd
c.box(60,730,960,330,fill=DARK,outline=OR,ow=3)
c.text(90,790,'C2 hücresine:',30,GR,'Medium')
c.d.text(s(90,850),'=ÇOKEĞER(B2>=100000;"Altın";',font=font(31,'Bold',True),fill=OK,anchor='ls')
c.d.text(s(90,905),'B2>=50000;"Gümüş";',font=font(31,'Bold',True),fill=OK,anchor='ls')
c.d.text(s(90,960),'B2>=20000;"Bronz";',font=font(31,'Bold',True),fill=OK,anchor='ls')
c.d.text(s(90,1015),'DOĞRU;"Prim yok")',font=font(31,'Bold',True),fill=OR,anchor='ls')
c.box(70,1090,940,120,fill=CARD)
c.text(540,1165,'Büyükten küçüğe yazdık.',44,OK,'Black','ms')
c.save('slide_04_example.png')

# 5 puf nokta
c=C(5,(540,300))
c.pill(70,50,'PÜF NOKTA',OK,DARK)
c.text(70,190,'Son çifte',76,WH,'ExtraBold'); c.text(70,285,'DOĞRU yaz',76,OR,'Black')
c.box(60,360,960,250,fill=DARK,outline=OR,ow=3)
c.rich(450,[('...;',WH),('DOĞRU',OK),(';"Prim yok")',WH)],44)
c.text(540,540,'Hiçbir şart tutmazsa bu değer çıkar.',32,GR,'Medium','ms',maxw=880)
c.box(70,650,940,540)
c.text(540,730,'DOĞRU yazmazsan?',46,RED,'ExtraBold','ms',maxw=890)
chip(c,330,770,420,100,'#YOK',DARK,RED,RED,60)
c.text(540,940,'Hiçbir şart tutmazsa hata görürsün.',34,WH,'SemiBold','ms',maxw=880)
c.text(540,1010,'Sırayı da bozma:',34,GR,'Medium','ms')
c.text(540,1070,'>=20000 başa gelirse',38,OK,'ExtraBold','ms'); c.text(540,1125,'herkes Bronz çıkar.',38,OK,'ExtraBold','ms')
c.save('slide_05_tip.png')

# 6 ozet
c=C(6,(150,900))
c.pill(70,50,'ÖZET')
c.text(70,195,'Aklında kalsın',80,WH,'ExtraBold')
for i,(a,b) in enumerate([('Şart; sonuç çiftleri','İç içe EĞER yerine alt alta.'),
    ('Büyükten küçüğe sırala','İlk doğru şart kazanır.'),
    ('Sona DOĞRU ekle','Hiçbir şart tutmazsa #YOK çıkar.'),
    ('Excel 2019 ve üstü','Daha eskide iç içe EĞER kullan.')]):
    y=250+i*230; c.box(70,y,940,200); col=OK if i%2 else OR
    c.d.ellipse(s(100,y+42,156,y+98),fill=col); c.text(128,y+82,str(i+1),32,DARK,'ExtraBold','ms')
    c.text(185,y+86,a,42,WH,'ExtraBold',maxw=800); c.text(100,y+160,b,35,col,'SemiBold',maxw=890)
c.save('slide_06_summary.png')

# 7 CTA
c=C(7,(540,800))
c.text(540,185,'Parantez saymayı',84,WH,'Black','ms'); c.text(540,305,'bırak!',110,OR,'Black','ms')
c.box(110,370,860,170,fill=OK,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'Formül lazım olduğunda elinin altında olsun.',34,GR,'Medium','ms')
for i,(a,b) in enumerate([('Paylaş','İç içe EĞER yazan iş arkadaşına gönder'),('Yorum yaz','En uzun EĞER formülün kaç şartlıydı?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=OR if i==2 else OK if i==0 else None,ow=3)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
