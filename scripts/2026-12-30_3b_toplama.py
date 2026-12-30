from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
OUT='posts/2026-12-30-3b-toplama-sayfalar/'; os.makedirs(OUT,exist_ok=True)
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: koyu ultramarin / domates kırmızısı / nane
BGC=(9,20,66); BK=(0,0,0); OR=(255,96,78); OK=(140,255,208); WH=(240,244,255); GR=(170,184,224)
CARD=(18,34,100); LINE=(56,80,160); DARK=(5,11,40); HEAD=(32,54,130); RED=OR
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



# 1 kapak: sayfa sekmeleri + dev 12
c=C(1,(540,700),bg=BK)
c.logo(455,50,170,20)
c.text(540,520,'12 SAYFA',176,OR,'Black','ms')
c.text(540,650,'tek formülle topla',76,WH,'ExtraBold','ms')
tabs=['Ocak','Şubat','Mart','...','Aralık']; f=font(30,'ExtraBold'); x=70
wds=[c.tw(t,f)+44 for t in tabs]; gap=(940-sum(wds))/(len(tabs)-1)
for t,wd in zip(tabs,wds):
    c.d.rounded_rectangle(s(x,740,x+wd,800),18*S,outline=OK,width=3*S,fill=DARK)
    c.d.text(s(x+wd/2,770),t,font=f,fill=OK,anchor='mm'); x+=wd+gap
c.d.polygon(s(500,850,580,850,540,920),fill=OR)
c.box(70,960,940,130,fill=CARD,outline=OK,ow=3)
mono(c,110,1040,'=TOPLA(Ocak:Aralık!B2)',52,WH,maxw=860)
c.text(540,1180,'Tek tek + yazma, 3B başvuru kullan',38,GR,'ExtraBold','ms')
c.save('slide_01_cover.png')

# 2 sorun
c=C(2)
c.pill(70,60,'SORUN NE?',OK,DARK)
c.text(70,215,'Her ay ayrı sayfa,',76,WH,'ExtraBold'); c.text(70,315,'toplamı zor',82,OR,'Black')
for i,t in enumerate(['Her sayfayı tek tek\n+ ile bağlamak uzun.','Yeni sayfa eklenince\nformülü elle düzeltirsin.','Bir sayfayı atlamak\nçok kolay, toplam yanlış.']):
    y=500+i*200; c.d.ellipse(s(75,y-30,105,y),fill=OR)
    for j,l in enumerate(t.split('\n')): c.text(130,y+j*52,l,38,WH,'Bold',maxw=540)
c.logo(700,500,310)
c.text(540,1200,'Çözüm: 3B başvuru',54,OK,'ExtraBold','ms')
c.save('slide_02_problem.png')

# 3 ana bilgi
c=C(3,(950,100))
c.pill(70,50,'NASIL ÇALIŞIR?')
c.text(70,205,'Sayfa aralığını yaz',72,WH,'ExtraBold')
c.box(70,260,940,150,fill=DARK,outline=OR,ow=4)
mono(c,100,355,'=TOPLA(Ocak:Mart!B2)',48,OR,maxw=880)
for i,(k,t,r,col) in enumerate([('1','Ocak:Mart','ilk ve son sayfa adı',OR),('2','!','sayfa adı ile hücreyi ayırır',OK),('3','B2','her sayfada aynı hücre',OR)]):
    y=460+i*190; c.box(70,y,940,160,outline=col,ow=3)
    c.d.ellipse(s(100,y+40,180,y+120),fill=col); c.text(140,y+98,k,52,DARK,'Black','ms')
    mono(c,215,y+75,t,40,col,maxw=760)
    c.text(215,y+125,r,34,WH,'ExtraBold',maxw=760)
c.text(540,1100,'Aradaki tüm sayfalar toplanır',38,GR,'SemiBold','ms',maxw=900)
c.text(540,1160,'Ocak, Şubat ve Mart: üç sayfa',34,GR,'SemiBold','ms',maxw=900)
c.save('slide_03_main_info.png')

# 4 örnek
c=C(4,(150,1100))
c.pill(70,50,'ÖRNEK',OK,DARK)
c.text(70,195,'Üç ayın cirosu',66,WH,'ExtraBold')
rows=[('Ocak','1.200'),('Şubat','1.450'),('Mart','980')]
x=70; y=250; rh=80; cw=[470,470]; Wd=sum(cw)
c.box(x,y,Wd,rh*4,fill=DARK,outline=LINE,r=20)
c.d.rounded_rectangle(s(x+3,y+3,x+Wd-3,y+rh),18*S,fill=HEAD,corners=(True,True,False,False))
xs=[x,x+cw[0]]
for j,h in enumerate(['Sayfa adı','B2 hücresi']): c.text(xs[j]+24,y+54,h,32,GR,'ExtraBold',maxw=cw[j]-30)
for i,r in enumerate(rows):
    yy=y+rh*(i+1); c.d.line(s(x+3,yy,x+Wd-3,yy),fill=LINE,width=S)
    c.text(xs[0]+24,yy+54,r[0],34,WH,'Bold',maxw=cw[0]-30)
    c.text(xs[1]+24,yy+54,r[1]+' ₺',34,OK,'ExtraBold',maxw=cw[1]-30)
c.d.line(s(xs[1],y+3,xs[1],y+rh*4-3),fill=LINE,width=S)
c.box(70,600,940,260,fill=DARK,outline=OK,ow=3)
c.text(100,650,'Özet sayfasına yaz:',30,GR,'Medium')
mono(c,100,730,'=TOPLA(Ocak:Mart!B2)',46,OK,maxw=880)
c.text(100,815,'Sonuç: 3.630 ₺',44,WH,'ExtraBold',maxw=880)
c.box(70,900,940,260,fill=DARK,outline=OR,ow=3)
c.text(100,950,'Adda boşluk varsa tırnak şart:',30,GR,'Medium')
mono(c,100,1030,"=TOPLA('Ocak 26:Mart 26'!B2)",40,OR,maxw=880)
c.text(100,1115,'Tırnak, ilk ve son adı birlikte sarar.',30,GR,'Medium',maxw=880)
c.save('slide_04_example.png')

# 5 püf
c=C(5,(540,300))
c.pill(70,50,'PÜF NOKTA',OK,DARK)
c.text(70,190,'İki kritik',76,WH,'ExtraBold'); c.text(70,285,'nokta',76,OR,'Black')
c.box(70,360,940,400)
c.text(540,435,'1. Her sayfada aynı hücre',46,OK,'ExtraBold','ms',maxw=890)
c.text(540,510,'Ciro hepsinde B2 olmalı.',36,WH,'SemiBold','ms')
c.text(540,565,'Düzen farklıysa sonuç yanlış olur.',36,WH,'SemiBold','ms',maxw=890)
c.box(100,610,880,100,fill=DARK,r=20)
mono(c,120,676,'Ocak!B2  Şubat!B2  Mart!B2',38,OR,maxw=840)
c.box(70,800,940,400)
c.text(540,875,'2. Özet sayfası aralık dışında',44,OK,'ExtraBold','ms',maxw=890)
c.text(540,950,'Özeti aralığın içine koyarsan',34,WH,'SemiBold','ms',maxw=890)
c.text(540,1000,'döngüsel başvuru hatası olur.',34,WH,'SemiBold','ms',maxw=890)
c.text(540,1100,'ORTALAMA, MAK, MİN de çalışır; ETOPLA çalışmaz',29,GR,'Medium','ms',maxw=890)
c.text(540,1150,'Tüm Excel sürümlerinde çalışır.',30,GR,'Medium','ms')
c.save('slide_05_tip.png')

# 6 özet
c=C(6,(150,900))
c.pill(70,50,'ÖZET')
c.text(70,195,'Aklında kalsın',80,WH,'ExtraBold')
for i,(a,b) in enumerate([('Ocak:Mart!B2','İlk ve son sayfa arası, aynı hücre.'),
    ('=TOPLA(Ocak:Mart!B2)','Üç sayfayı tek formülde toplar.'),
    ('Boşluklu ad: tırnak','\'Ocak 26:Mart 26\'!B2'),
    ('Özet sayfası dışarıda','Yoksa döngüsel başvuru olur.')]):
    y=250+i*230; c.box(70,y,940,200); col=OK if i%2 else OR
    c.d.ellipse(s(100,y+42,156,y+98),fill=col); c.text(128,y+82,str(i+1),32,DARK,'ExtraBold','ms')
    c.text(185,y+86,a,36,WH,'ExtraBold',maxw=800)
    c.text(100,y+160,b,33,col,'SemiBold',maxw=890)
c.save('slide_06_summary.png')

# 7 CTA
c=C(7,(540,800))
c.text(540,185,'Sayfaları tek tek',90,WH,'Black','ms'); c.text(540,305,'toplama!',110,OR,'Black','ms')
c.box(110,370,860,170,fill=OK,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'Aylık rapor hazırlarken formül elinin altında olsun.',27,GR,'Medium','ms',maxw=900)
for i,(a,b) in enumerate([('Paylaş','Aylık rapor hazırlayan arkadaşına gönder'),('Yorum yaz','Kaç sayfayı tek formülle topluyorsun?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=OR if i==2 else OK if i==0 else None,ow=3)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
