from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
OUT='posts/2026-12-22-hizli-doldurma-ctrl-e/'; os.makedirs(OUT,exist_ok=True)
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: koyu deniz yeşili / limon-lime / eflatun
BGC=(8,50,48); BK=(0,0,0); OR=(212,240,92); OK=(180,144,255); WH=(248,250,246); GR=(150,205,196)
CARD=(14,78,74); LINE=(40,124,116); DARK=(4,28,28); HEAD=(20,100,94); RED=(255,112,112)
LOGO=Image.open('assets/logo.png').convert('RGB'); CROP=(40,105,870,1000)
def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(c,n,glow=(900,150),bg=BGC):
        c.n=n; c.im=Image.new('RGB',(W*S,H*S),bg)
        c.glow(glow[0],glow[1],430,OR,18); c.glow(80,1250,360,OK,16)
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
    def key(c,x,y,w,h,t,sz,col=OR):
        c.box(x,y+14,w,h,fill=DARK,r=34)
        c.box(x,y,w,h,fill=CARD,r=34,outline=col,ow=5)
        c.text(x+w/2,y+h/2+sz*.36,t,sz,col,'Black','ms',maxw=w-30)
    def save(c,name):
        d=c.d
        d.line(s(70,1252,1010,1252),fill=LINE,width=S)
        d.rounded_rectangle(s(70,1272,134,1318),12*S,fill=OR); d.text(s(102,1295),'MD',font=font(25,'ExtraBold'),fill=DARK,anchor='mm')
        d.text(s(150,1295),'@mdegitim',font=font(27,'SemiBold'),fill=WH,anchor='lm')
        d.text(s(1010,1295),f'{c.n} / 7',font=font(26,'SemiBold'),fill=GR,anchor='rm')
        c.im.resize((W,H),Image.LANCZOS).save(OUT+name)
def mono(c,x,y,t,sz,col): c.d.text(s(x,y),t,font=font(sz,'Bold',True),fill=col,anchor='ls')

# 1 kapak: siyah, dev tuş kapakları
c=C(1,(540,900),bg=BK)
c.pill(70,70,'EXCEL • HIZLI DOLDURMA',OK,DARK)
c.logo(815,50,190,22)
c.key(110,300,430,270,'Ctrl',110); c.text(595,470,'+',90,GR,'Black','ms'); c.key(660,300,310,270,'E',170,OK)
c.text(540,780,'Formülsüz,',104,WH,'Black','ms')
c.text(540,895,'tek tuşla doldur.',80,OR,'Black','ms')
c.box(110,990,860,150,fill=DARK,outline=LINE,ow=3)
c.text(300,1085,'Ahmet Kaya',40,GR,'Bold','ms',mono=True)
c.text(540,1085,'→',50,OK,'Black','ms')
c.text(770,1085,'A. Kaya',46,OR,'Bold','ms',mono=True)
c.save('slide_01_cover.png')

# 2 sorun
c=C(2)
c.pill(70,60,'SORUN NE?',OK,DARK)
c.text(70,215,'Yüzlerce satırı',80,WH,'ExtraBold'); c.text(70,315,'elle düzeltme.',84,OR,'Black')
for i,t in enumerate(['Ad ve soyadı\ntek tek ayırmak.','Kısaltmaları\nel ile yazmak.','Sürekli kopyala\nyapıştır yapmak.']):
    y=500+i*200; c.d.ellipse(s(75,y-30,105,y),fill=RED)
    for j,l in enumerate(t.split('\n')): c.text(130,y+j*52,l,42,WH,'Bold',maxw=470)
c.logo(640,500,370)
c.text(540,1200,'Örneği göster, gerisini Excel yapsın.',40,OR,'ExtraBold','ms')
c.save('slide_02_problem.png')

# 3 ana bilgi
c=C(3,(950,100))
c.pill(70,50,'NASIL ÇALIŞIR?')
c.text(70,200,'Bir örnek yaz,',74,WH,'ExtraBold'); c.text(70,292,'Ctrl+E bas.',74,OR,'Black')
steps=[('1','Yanındaki sütuna ilk sonucu yaz.'),('2','Altındaki boş hücreye geç.'),('3','Ctrl+E tuşlarına bas.'),('4','Excel deseni bulur, listeyi doldurur.')]
for i,(n,t) in enumerate(steps):
    y=370+i*190; c.box(70,y,940,160); col=OK if i%2 else OR
    c.d.ellipse(s(105,y+40,185,y+120),fill=col); c.text(145,y+97,n,48,DARK,'Black','ms')
    if len(t)<34: c.text(225,y+92,t,36,WH,'ExtraBold',maxw=760)
    else:
        c.text(225,y+70,'Excel deseni bulur,',36,WH,'ExtraBold',maxw=760); c.text(225,y+118,'listeyi doldurur.',36,WH,'ExtraBold',maxw=760)
c.text(540,1200,'Veri, yanındaki sütunda olmalı.',32,GR,'Medium','ms')
c.save('slide_03_main_info.png')

# 4 örnek
c=C(4,(150,1100))
c.pill(70,50,'ÖRNEK',OK,DARK)
c.text(70,195,'Ad Soyad → kısa ad',68,WH,'ExtraBold')
rows=[('Ahmet Kaya','A. Kaya',0),('Elif Demir','E. Demir',1),('Şule Yıldız','Ş. Yıldız',1),('Ömer Çelik','Ö. Çelik',1)]
widths=[470,440]; x=60; y=250; rh=100; W_=sum(widths)+40
c.box(x,y,W_,rh*(len(rows)+1),fill=DARK,outline=LINE,r=20)
c.d.rounded_rectangle(s(x+3,y+3,x+W_-3,y+rh),18*S,fill=HEAD,corners=(True,True,False,False))
xx=x+20
for h_,wd in zip(['Ad Soyad (A)','Kısa ad (B)'],widths):
    c.text(xx+wd/2,y+64,h_,32,GR,'ExtraBold','ms'); xx+=wd
for i,(a,b,auto) in enumerate(rows):
    yy=y+rh*(i+1); c.d.line(s(x+3,yy,x+W_-3,yy),fill=LINE,width=S)
    c.text(x+20+widths[0]/2,yy+66,a,40,WH,'ExtraBold','ms')
    c.text(x+20+widths[0]+widths[1]/2,yy+66,b,40,OK if auto else OR,'ExtraBold','ms')
c.box(60,820,960,250,fill=DARK,outline=OR,ow=3)
c.text(90,885,'Yapılacaklar:',30,GR,'Medium')
c.text(90,950,'B2 hücresine A. Kaya yaz,',38,OR,'ExtraBold')
c.text(90,1010,'B3 hücresine geç, Ctrl+E bas.',38,WH,'ExtraBold')
c.box(70,1100,940,110,fill=CARD)
c.text(540,1170,'Mor satırları Excel doldurdu.',42,OK,'Black','ms',maxw=900)
c.save('slide_04_example.png')

# 5 püf
c=C(5,(540,300))
c.pill(70,50,'PÜF NOKTA',OK,DARK)
c.text(70,190,'İki kritik',76,WH,'ExtraBold'); c.text(70,285,'nokta',76,OR,'Black')
c.box(70,360,940,380)
c.text(540,435,'1. Sonuç sabittir',48,OK,'ExtraBold','ms',maxw=890)
c.text(540,510,'Formül değil, düz değer gelir.',38,WH,'SemiBold','ms',maxw=890); c.text(540,565,'Kaynak değişirse yenilenmez.',38,WH,'SemiBold','ms',maxw=890)
c.text(540,650,'Değişirse Ctrl+E',40,OR,'ExtraBold','ms'); c.text(540,705,'tekrar çalıştır.',40,OR,'ExtraBold','ms')
c.box(70,780,940,420)
c.text(540,855,'2. Sonucu kontrol et',46,OK,'ExtraBold','ms',maxw=890)
c.text(540,940,'Desen net değilse yanlış',38,WH,'SemiBold','ms'); c.text(540,995,'doldurabilir.',38,WH,'SemiBold','ms')
c.text(540,1110,'Tutmazsa ikinci örneği de yaz.',38,OR,'ExtraBold','ms',maxw=890)
c.save('slide_05_tip.png')

# 6 özet
c=C(6,(150,900))
c.pill(70,50,'ÖZET')
c.text(70,195,'Aklında kalsın',80,WH,'ExtraBold')
for i,(a,b) in enumerate([('Hızlı Doldurma = Ctrl+E','Örnekten deseni öğrenir.'),
    ('İlk sonucu elle yaz','Sonra alt hücrede Ctrl+E bas.'),
    ('Sonuç sabit değerdir','Kaynak değişirse yenilenmez.'),
    ('Excel 2013 ve üzeri','Sonucu mutlaka kontrol et.')]):
    y=250+i*230; c.box(70,y,940,200); col=OK if i%2 else OR
    c.d.ellipse(s(100,y+42,156,y+98),fill=col); c.text(128,y+82,str(i+1),32,DARK,'ExtraBold','ms')
    c.text(185,y+86,a,38,WH,'ExtraBold',maxw=800); c.text(100,y+160,b,35,col,'SemiBold',maxw=890)
c.save('slide_06_summary.png')

# 7 CTA
c=C(7,(540,800))
c.text(540,185,'Elle düzeltmeyi',84,WH,'Black','ms'); c.text(540,305,'bırak!',110,OR,'Black','ms')
c.box(110,370,860,170,fill=OK,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'Ctrl+E lazım olduğunda elinin altında olsun.',32,GR,'Medium','ms',maxw=900)
for i,(a,b) in enumerate([('Paylaş','Listeleri elle düzelten arkadaşına gönder'),('Yorum yaz','Hangi listeyi Ctrl+E ile düzeltirdin?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=OR if i==2 else OK if i==0 else None,ow=3)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
