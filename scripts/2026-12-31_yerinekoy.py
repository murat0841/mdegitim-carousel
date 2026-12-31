from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
OUT='posts/2026-12-31-yerinekoy-telefon-temizle/'; os.makedirs(OUT,exist_ok=True)
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: koyu kaktüs grisi-yeşil / karpuz kırmızısı / gök mavisi
BGC=(23,29,26); BK=(0,0,0); OR=(255,77,109); OK=(125,211,252); WH=(244,247,245); GR=(168,182,176)
CARD=(36,46,41); LINE=(72,92,84); DARK=(12,16,14); HEAD=(52,66,60); RED=OR
LOGO=Image.open('assets/logo.png').convert('RGB'); CROP=(40,105,870,1000)
def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(c,n,glow=(900,150),bg=BGC):
        c.n=n; c.im=Image.new('RGB',(W*S,H*S),bg)
        c.glow(glow[0],glow[1],430,OR,16); c.glow(80,1250,360,OK,14)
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
def mono(c,x,y,t,sz,col,maxw=None):
    f=font(sz,'Bold',True)
    if maxw: assert c.d.textlength(t,font=f)/S<=maxw,(t,)
    c.d.text(s(x,y),t,font=f,fill=col,anchor='ls')



# 1 kapak: sol hizalı, dağınık -> temiz
c=C(1,(900,1000),bg=BK)
c.logo(70,50,170,20)
c.text(70,400,'Dağınık',140,WH,'Black'); c.text(70,540,'numaralar',140,WH,'Black')
c.text(70,650,'tek formülle temiz',66,OR,'Black')
for i,t in enumerate(['0532-123 45 67','0533 456 78 90','0534-789-01-23']):
    y=730+i*95; c.box(70,y,560,76,fill=DARK,outline=LINE,r=18)
    mono(c,100,y+52,t,38,GR,maxw=500)
    c.d.line(s(95,y+38,600,y+38),fill=OR,width=4*S)
c.d.polygon(s(790,745,850,745,850,880,885,880,820,990,755,880,790,880),fill=OK)
c.box(70,1040,940,120,fill=CARD,outline=OK,ow=3)
mono(c,100,1118,'05321234567',60,OK,maxw=880)
c.save('slide_01_cover.png')

# 2 sorun
c=C(2)
c.pill(70,60,'SORUN NE?',OK,DARK)
c.text(70,215,'Aynı numara,',76,WH,'ExtraBold'); c.text(70,315,'farklı yazım',82,OR,'Black')
for i,t in enumerate(['Tire, boşluk ve parantez\nkarışık yazılmış.','Filtre ve DÜŞEYARA\naynı numarayı bulamaz.','Tek tek silmek\nsaatler sürer.']):
    y=500+i*200; c.d.ellipse(s(75,y-30,105,y),fill=OR)
    for j,l in enumerate(t.split('\n')): c.text(130,y+j*52,l,38,WH,'Bold',maxw=540)
c.logo(700,500,310)
c.text(540,1200,'Çözüm: YERİNEKOY',54,OK,'ExtraBold','ms')
c.save('slide_02_problem.png')

# 3 ana bilgi
c=C(3,(950,100))
c.pill(70,50,'NASIL ÇALIŞIR?')
c.text(70,205,'Üç parça yaz',72,WH,'ExtraBold')
c.box(70,260,940,150,fill=DARK,outline=OR,ow=4)
mono(c,100,355,'=YERİNEKOY(A2;"-";"")',48,OR,maxw=880)
for i,(k,t,r,col) in enumerate([('1','A2','metnin bulunduğu hücre',OR),('2','"-"','silinecek karakter',OK),('3','""','boş tırnak: yerine hiçbir şey koyma',OR)]):
    y=460+i*190; c.box(70,y,940,160,outline=col,ow=3)
    c.d.ellipse(s(100,y+40,180,y+120),fill=col); c.text(140,y+98,k,52,DARK,'Black','ms')
    mono(c,215,y+75,t,40,col,maxw=760)
    c.text(215,y+125,r,34,WH,'ExtraBold',maxw=760)
c.text(540,1100,'Boş tırnak, karakteri siler',38,GR,'SemiBold','ms',maxw=900)
c.text(540,1160,'Ayraç noktalı virgüldür (;)',34,GR,'SemiBold','ms',maxw=900)
c.save('slide_03_main_info.png')

# 4 örnek
c=C(4,(150,1100))
c.pill(70,50,'ÖRNEK',OK,DARK)
c.text(70,195,'Tire ve boşluğu sil',66,WH,'ExtraBold')
rows=[('0532-123 45 67','05321234567'),('0533 456 78 90','05334567890'),('0534-789-01-23','05347890123')]
x=70; y=250; rh=80; cw=[470,470]; Wd=sum(cw)
c.box(x,y,Wd,rh*4,fill=DARK,outline=LINE,r=20)
c.d.rounded_rectangle(s(x+3,y+3,x+Wd-3,y+rh),18*S,fill=HEAD,corners=(True,True,False,False))
xs=[x,x+cw[0]]
for j,h in enumerate(['A: Ham numara','B: Temiz numara']): c.text(xs[j]+24,y+54,h,32,GR,'ExtraBold',maxw=cw[j]-30)
for i,r in enumerate(rows):
    yy=y+rh*(i+1); c.d.line(s(x+3,yy,x+Wd-3,yy),fill=LINE,width=S)
    mono(c,xs[0]+24,yy+52,r[0],32,WH,maxw=cw[0]-30)
    mono(c,xs[1]+24,yy+52,r[1],32,OK,maxw=cw[1]-30)
c.d.line(s(xs[1],y+3,xs[1],y+rh*4-3),fill=LINE,width=S)
c.box(70,600,940,260,fill=DARK,outline=OK,ow=3)
c.text(100,650,'B2 hücresine yaz (iç içe iki işlev):',30,GR,'Medium')
mono(c,100,730,'=YERİNEKOY(YERİNEKOY(A2;" ";"");"-";"")',34,OK,maxw=880)
c.text(100,815,'Önce boşluk, sonra tire silinir.',36,WH,'ExtraBold',maxw=880)
c.box(70,900,940,260,fill=DARK,outline=OR,ow=3)
c.text(100,950,'Parantez de varsa bir kat daha ekle:',30,GR,'Medium')
mono(c,100,1030,'YERİNEKOY(...;"(";"")',40,OR,maxw=880)
c.text(100,1115,'Her işlev tek karakteri temizler.',30,GR,'Medium',maxw=880)
c.save('slide_04_example.png')

# 5 püf
c=C(5,(540,300))
c.pill(70,50,'PÜF NOKTA',OK,DARK)
c.text(70,190,'İki kritik',76,WH,'ExtraBold'); c.text(70,285,'nokta',76,OR,'Black')
c.box(70,360,940,400)
c.text(540,435,'1. Sonuç metindir',46,OK,'ExtraBold','ms',maxw=890)
c.text(540,510,'Baştaki 0 silinmez.',36,WH,'SemiBold','ms')
c.text(540,565,'Toplama için DEĞER(...) ile sayıya çevir.',34,WH,'SemiBold','ms',maxw=890)
c.box(100,610,880,100,fill=DARK,r=20)
mono(c,120,676,'=DEĞER(B2)',38,OR,maxw=840)
c.box(70,800,940,400)
c.text(540,875,'2. Büyük/küçük harf duyarlı',44,OK,'ExtraBold','ms',maxw=890)
c.text(540,950,'"a" ile "A" farklı sayılır.',34,WH,'SemiBold','ms',maxw=890)
c.text(540,1000,'Sadece ilkini değiştirmek için 4. değer: 1',32,WH,'SemiBold','ms',maxw=890)
c.text(540,1100,'=YERİNEKOY(A2;"-";"/";1)',34,GR,'Medium','ms',maxw=890,mono=True)
c.text(540,1150,'Tüm Excel sürümlerinde çalışır.',30,GR,'Medium','ms')
c.save('slide_05_tip.png')

# 6 özet
c=C(6,(150,900))
c.pill(70,50,'ÖZET')
c.text(70,195,'Aklında kalsın',80,WH,'ExtraBold')
for i,(a,b) in enumerate([('YERİNEKOY(A2;"-";"")','Tireyi siler.'),
    ('İç içe yaz','Önce boşluk, sonra tire silinir.'),
    ('Sonuç metindir','Sayı gerekirse DEĞER kullan.'),
    ('Harf duyarlıdır','4. değer 1: sadece ilkini değiştirir.')]):
    y=250+i*230; c.box(70,y,940,200); col=OK if i%2 else OR
    c.d.ellipse(s(100,y+42,156,y+98),fill=col); c.text(128,y+82,str(i+1),32,DARK,'ExtraBold','ms')
    if i==0: mono(c,185,y+86,a,30,WH,maxw=800)
    else: c.text(185,y+86,a,36,WH,'ExtraBold',maxw=800)
    c.text(100,y+160,b,33,col,'SemiBold',maxw=890)
c.save('slide_06_summary.png')

# 7 CTA
c=C(7,(540,800))
c.text(540,185,'Numaraları elle',90,WH,'Black','ms'); c.text(540,305,'temizleme!',110,OR,'Black','ms')
c.box(110,370,860,170,fill=OK,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'Liste temizlerken formül elinin altında olsun.',27,GR,'Medium','ms',maxw=900)
for i,(a,b) in enumerate([('Paylaş','Müşteri listesiyle uğraşan arkadaşına gönder'),('Yorum yaz','Listende en çok hangi karakter dağınık?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=OR if i==2 else OK if i==0 else None,ow=3)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
