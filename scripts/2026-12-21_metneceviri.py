from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
OUT='posts/2026-12-21-metneceviri-gun-ay-adi/'; os.makedirs(OUT,exist_ok=True)
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: koyu indigo gece + aqua-nane + kehribar
BGC=(22,18,70); BK=(0,0,0); OR=(80,235,200); OK=(255,190,90); WH=(250,248,245); GR=(176,172,220)
CARD=(38,32,108); LINE=(84,76,166); DARK=(12,10,40); HEAD=(58,50,140); RED=(255,112,112)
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



def mono(c,x,y,t,sz,col): c.d.text(s(x,y),t,font=font(sz,'Bold',True),fill=col,anchor='ls')
def chip(c,x,y,w,h,t,fill=CARD,col=WH,outline=LINE,sz=36):
    c.box(x,y,w,h,fill=fill,r=18,outline=outline,ow=3)
    c.text(x+w/2,y+h/2+sz*.36,t,sz,col,'ExtraBold','ms',maxw=w-20)

# 1 kapak
c=C(1,(540,1000),bg=BK)
c.pill(70,70,'EXCEL • METNEÇEVİR',OK,DARK)
c.logo(815,50,190,22)
c.text(540,470,'Tarihin gün adını',76,WH,'ExtraBold','ms'); c.text(540,580,'elle yazma!',110,OR,'Black','ms')
c.box(270,650,540,110,fill=DARK,outline=LINE,ow=3)
c.text(540,725,'21.12.2026',56,GR,'Bold','ms',mono=True)
c.d.polygon(s(500,800,580,800,540,850),fill=OK)
c.text(540,1040,'Pazartesi',150,OK,'Black','ms',maxw=940)
c.text(540,1160,'=METNEÇEVİR(A2;"gggg")',44,OR,'Bold','ms',mono=True)
c.save('slide_01_cover.png')

# 2 sorun
c=C(2)
c.pill(70,60,'SORUN NE?',OK,DARK)
c.text(70,215,'Tarih var,',84,WH,'ExtraBold'); c.text(70,315,'gün adı yok.',84,OR,'Black')
for i,t in enumerate(['Takvime bakıp\ntek tek yazmak.','Yanlış gün\nyazma riski.','Tarih değişince\nliste eskir.']):
    y=500+i*200; c.d.ellipse(s(75,y-30,105,y),fill=RED)
    for j,l in enumerate(t.split('\n')): c.text(130,y+j*52,l,42,WH,'Bold',maxw=470)
c.logo(640,500,370)
c.text(540,1200,'Formül yazsın, sen bakma.',44,OR,'ExtraBold','ms')
c.save('slide_02_problem.png')

# 3 ana bilgi
c=C(3,(950,100))
c.pill(70,50,'YAPI')
c.text(70,200,'Tarihi ver,',74,WH,'ExtraBold'); c.text(70,292,'kodu yaz.',74,OR,'Black')
c.box(60,350,960,170,fill=DARK,outline=OR,ow=3)
c.rich(455,[('=METNEÇEVİR(',WH),('A2',OK),(';',WH),('"gggg"',OR),(')',WH)],44)
for i,(a,b,col) in enumerate([('gggg','Gün adı: Pazartesi',OR),('aaaa','Ay adı: Aralık',OK),('yyyy','Yıl: 2026',OR),('gg','Gün sayısı: 21',OK)]):
    y=560+i*152; c.box(70,y,940,128)
    c.text(105,y+82,a,54,col,'Black',mono=True); c.text(400,y+78,b,38,WH,'SemiBold',maxw=580)
c.text(540,1200,'Kod tırnak içinde yazılır. Tüm sürümlerde çalışır.',30,GR,'Medium','ms')
c.save('slide_03_main_info.png')

# 4 ornek
c=C(4,(150,1100))
c.pill(70,50,'ÖRNEK',OK,DARK)
c.text(70,195,'Tarihten gün ve ay',68,WH,'ExtraBold')
rows=[('21.12.2026','Pazartesi','Aralık'),('25.12.2026','Cuma','Aralık'),('01.01.2027','Cuma','Ocak'),('14.02.2027','Pazar','Şubat')]
widths=[300,330,270]; x=60; y=250; rh=90; W_=sum(widths)+60
c.box(x,y,W_,rh*(len(rows)+1),fill=DARK,outline=LINE,r=20)
c.d.rounded_rectangle(s(x+3,y+3,x+W_-3,y+rh),18*S,fill=HEAD,corners=(True,True,False,False))
xx=x+30
for h_,wd in zip(['Tarih (A)','Gün (B)','Ay (C)'],widths):
    c.text(xx+wd/2,y+58,h_,30,GR,'ExtraBold','ms'); xx+=wd
for i,r in enumerate(rows):
    yy=y+rh*(i+1); c.d.line(s(x+3,yy,x+W_-3,yy),fill=LINE,width=S); xx=x+30
    for k,(t,wd) in enumerate(zip(r,widths)):
        c.text(xx+wd/2,yy+58,t,36,[WH,OR,OK][k],'ExtraBold','ms'); xx+=wd
c.box(60,730,960,330,fill=DARK,outline=OR,ow=3)
c.text(90,790,'B2 ve C2 hücrelerine:',30,GR,'Medium')
mono(c,90,860,'B2: =METNEÇEVİR(A2;"gggg")',37,OR)
mono(c,90,940,'C2: =METNEÇEVİR(A2;"aaaa")',37,OK)
c.text(90,1015,'Sonra aşağı doğru çek.',32,WH,'SemiBold')
c.box(70,1090,940,120,fill=CARD)
c.text(540,1165,'Tarih değişince gün de değişir.',42,OK,'Black','ms',maxw=900)
c.save('slide_04_example.png')

# 5 puf
c=C(5,(540,300))
c.pill(70,50,'PÜF NOKTA',OK,DARK)
c.text(70,190,'İki kritik',76,WH,'ExtraBold'); c.text(70,285,'nokta',76,OR,'Black')
c.box(70,360,940,380)
c.text(540,435,'1. Sonuç metindir',48,OK,'ExtraBold','ms',maxw=890)
c.text(540,510,'Sayı gibi toplanmaz,',38,WH,'SemiBold','ms'); c.text(540,565,'tarih gibi sıralanmaz.',38,WH,'SemiBold','ms')
c.text(540,650,'Asıl tarihi silme.',40,OR,'ExtraBold','ms'); c.text(540,705,'Yanına ekle.',40,OR,'ExtraBold','ms')
c.box(70,780,940,420)
c.text(540,855,'2. Kod dile göre değişir',46,OK,'ExtraBold','ms',maxw=890)
chip(c,110,900,380,110,'"gggg"',DARK,OR,OR,50)
chip(c,590,900,380,110,'"dddd"',DARK,GR,LINE,50)
c.text(300,1055,'Türkçe Excel',34,OR,'Bold','ms'); c.text(780,1055,'İngilizce Excel',34,GR,'Bold','ms')
c.text(540,1140,'Ay için de aynı: aaaa / mmmm',34,WH,'SemiBold','ms',maxw=880)
c.save('slide_05_tip.png')

# 6 ozet
c=C(6,(150,900))
c.pill(70,50,'ÖZET')
c.text(70,195,'Aklında kalsın',80,WH,'ExtraBold')
for i,(a,b) in enumerate([('METNEÇEVİR(tarih;kod)','Tarihi istediğin yazıya çevirir.'),
    ('gggg gün adı','aaaa ay adı, yyyy yıl.'),
    ('Sonuç metin olur','Asıl tarih sütununu koru.'),
    ('Kodlar Excel diline bağlı','İngilizcede dddd ve mmmm.')]):
    y=250+i*230; c.box(70,y,940,200); col=OK if i%2 else OR
    c.d.ellipse(s(100,y+42,156,y+98),fill=col); c.text(128,y+82,str(i+1),32,DARK,'ExtraBold','ms')
    c.text(185,y+86,a,38,WH,'ExtraBold',maxw=800); c.text(100,y+160,b,35,col,'SemiBold',maxw=890)
c.save('slide_06_summary.png')

# 7 CTA
c=C(7,(540,800))
c.text(540,185,'Gün adını elle',84,WH,'Black','ms'); c.text(540,305,'yazma!',110,OR,'Black','ms')
c.box(110,370,860,170,fill=OK,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'Lazım olduğunda formül elinin altında olsun.',32,GR,'Medium','ms')
for i,(a,b) in enumerate([('Paylaş','Tarihleri elle yazan iş arkadaşına gönder'),('Yorum yaz','Hangi tarih işini formüle bağlamak istersin?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=OR if i==2 else OK if i==0 else None,ow=3)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
