from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: koyu orman yeşili + kiremit + krem
BG=(0,0,0); WINE=(9,44,33); EM=(232,106,66); DE=(24,86,66); GO=(243,226,184); WH=(250,250,244); GR=(176,204,190); CARD=(16,66,50); LINE=(52,120,94); DARK=(5,26,19)
import os; os.makedirs('posts/2026-12-09-egeryoksa-egerhata',exist_ok=True)
LOGO=Image.open('assets/logo.png').convert('RGB')
def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(s_,n,glow=(900,150),bg=WINE):
        s_.n=n; s_.im=Image.new('RGB',(W*S,H*S),bg)
        s_.glow(glow[0],glow[1],430,EM,38); s_.glow(80,1250,360,GO,16)
        s_.d=ImageDraw.Draw(s_.im)
        for x in range(0,W,72): s_.d.line(s(x,0,x,H),fill=(14,56,42),width=S) if n!=1 else None
        for y in range(0,H,72): s_.d.line(s(0,y,W,y),fill=(14,56,42),width=S) if n!=1 else None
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
        s_.im.resize((W,H),Image.LANCZOS).save('posts/2026-12-09-egeryoksa-egerhata/'+name)





def dialog(c,x,y,w,h):
    c.box(x,y,w,h,fill=(244,244,240),r=20)
    c.d.rounded_rectangle(s(x,y,x+w,y+76),20*S,fill=(222,222,214)); c.d.rectangle(s(x,y+50,x+w,y+76),fill=(222,222,214))
    c.text(x+32,y+51,'Tekrarlı Giriş',34,DARK,'Bold'); c.text(x+w-32,y+51,'×',40,DARK,'Medium','rs')
    cx,cy=x+80,y+148
    c.d.ellipse(s(cx-42,cy-42,cx+42,cy+42),fill=(204,40,40))
    for p in [(-17,-17,17,17),(-17,17,17,-17)]: c.d.line(s(cx+p[0],cy+p[1],cx+p[2],cy+p[3]),fill=(255,255,255),width=9*S)
    c.text(x+150,y+162,'Bu kayıt zaten var!',46,DARK,'ExtraBold',maxw=w-180)
    for i,(t,f) in enumerate([('Yeniden Dene',GO),('İptal',(206,206,198))]):
        bx=x+w-520+i*260 
        c.d.rounded_rectangle(s(bx,y+h-90,bx+235,y+h-28),12*S,fill=f)
        c.text(bx+117,y+h-49,t,30,DARK,'Bold','ms')

def cells(c,x,y,w,rows,hl=(),rh=64,col=EM):
    c.box(x,y,w,rh*(len(rows)+1)+24,fill=DARK,r=22,outline=LINE)
    c.d.rounded_rectangle(s(x+12,y+12,x+w-12,y+12+rh),12*S,fill=DE)
    c.text(x+36,y+12+int(rh*.68),'A   Fatura No',30,GO,'ExtraBold')
    for i,v in enumerate(rows):
        yy=y+12+rh*(i+1)
        if i in hl: c.d.rounded_rectangle(s(x+12,yy+4,x+w-12,yy+rh-2),12*S,fill=col)
        c.text(x+36,yy+int(rh*.68),f'{i+2}',28,DARK if i in hl else GR,'SemiBold')
        c.text(x+100,yy+int(rh*.68),v,34,DARK if i in hl else WH,'ExtraBold' if i in hl else 'SemiBold')


def sheet(c,x,y,w,rows,hl=(),rh=66):
    c.box(x,y,w,rh*(len(rows)+1)+24,fill=DARK,r=22,outline=LINE)
    c.d.rounded_rectangle(s(x+12,y+12,x+w-12,y+12+rh),12*S,fill=DE)
    c.text(x+36,y+12+int(rh*.68),'E  Aranan',30,GO,'ExtraBold'); c.text(x+w//2+20,y+12+int(rh*.68),'F  Sonuç',30,GO,'ExtraBold')
    for i,(a,b) in enumerate(rows):
        yy=y+12+rh*(i+1)
        if i in hl: c.d.rounded_rectangle(s(x+12,yy+4,x+w-12,yy+rh-2),12*S,fill=EM)
        col=DARK if i in hl else WH; wt='ExtraBold' if i in hl else 'SemiBold'
        c.text(x+36,yy+int(rh*.68),a,34,col,wt); c.text(x+w//2+20,yy+int(rh*.68),b,34,col,wt,maxw=w//2-60)

def code(c,x,y,w,lines,sz=38,out=GO):
    h=len(lines)*58+44
    c.box(x,y,w,h,fill=DARK,outline=out,ow=3,r=22)
    for i,l in enumerate(lines): c.rich(x+34,y+62+i*58,l,sz)
    return h

FN=lambda t:(t,EM); PL=lambda t:(t,WH); AR=lambda t:(t,GO)
# 1 kapak
c=C(1,(900,300),bg=BG)
c.pill(60,56,'EXCEL • HATA YÖNETİMİ',GO,BG)
c.text(52,480,'#YOK',300,EM,'Black')
c.text(60,610,'hatasını doğru gizle',72,WH,'ExtraBold')
c.logo(60,720,300,382,(45,345,474,891),r=26)
c.text(420,800,'EĞERHATA mı,',58,GO,'ExtraBold')
c.text(420,880,'EĞERYOKSA mı?',58,GO,'ExtraBold')
c.text(420,980,'Biri gerçek hatayı',36,GR,'SemiBold'); c.text(420,1030,'de gizleyebilir.',36,GR,'SemiBold')
c.text(420,1130,'Kaydır  →',42,EM,'ExtraBold')
c.save('slide_01_cover.png')
# 2 sorun
c=C(2,(900,200))
c.pill(70,60,'SORUN NE?')
c.text(70,200,'EĞERHATA her',70,WH,'ExtraBold'); c.text(70,285,'hatayı gizler',70,EM,'ExtraBold')
for i,(a,b) in enumerate([('Bulunamadı  →  #YOK','Gizlemek istediğin hata budur.'),('Yazım hatası  →  #AD?','Bozuk formül de gizlenir.'),('Ekranda hep “Yok” yazar','Gerçek sorunu fark etmezsin.')]):
    y=345+i*160; c.box(70,y,940,138); c.check(130,y+69,EM,False)
    c.text(185,y+58,a,36,WH,'Bold',maxw=800); c.text(185,y+105,b,30,GR,'Medium',maxw=800)
c.logo(630,850,375,360,(0,105,1024,1088))
c.text(70,950,'Çözüm:',54,WH,'ExtraBold'); c.text(70,1022,'EĞERYOKSA',60,GO,'ExtraBold')
c.text(70,1105,'Formül sırada  →',32,GR,'Medium')
c.save('slide_02_problem.png')
# 3 formül
c=C(3,(150,200))
c.pill(70,60,'FORMÜL',GO,BG)
c.text(540,225,'“Sadece #YOK’u yakala”',62,WH,'ExtraBold','ms')
h=code(c,40,285,1000,[[FN('=EĞERYOKSA(')],[PL('  DÜŞEYARA(E2;'),AR('$A$2:$B$100'),PL(';2;0);')],[PL('  '),(chr(34)+'Bulunamadı'+chr(34),EM),PL(')')]],40,EM)
for i,(a,b) in enumerate([('Yalnızca #YOK yakalanır','Aranan değer listede yoksa.'),('Diğer hatalar görünür','#AD?, #DEĞER! seni uyarır.'),('Ayraç noktalı virgül','Türkçe Excel’de ; kullan.')]):
    y=285+h+40+i*150; c.box(70,y,940,128); c.check(130,y+64,GO,True)
    c.text(185,y+55,a,36,WH,'ExtraBold',maxw=800); c.text(185,y+101,b,30,GR,'Medium',maxw=800)
c.box(70,1020,940,190,fill=DE)
c.text(540,1100,'Boş görünsün istersen:',40,WH,'Bold','ms')
c.text(540,1165,'ikinci kısma çift tırnak yaz: \"\"',40,GO,'ExtraBold','ms')
c.save('slide_03_main_info.png')
# 4 örnek
c=C(4,(900,1100))
c.pill(70,60,'ÖRNEK',GO,BG)
c.text(70,205,'Fiyat listesi',74,WH,'ExtraBold')
c.text(70,262,'Liste A2:B100 aralığında: kod ve fiyat.',30,GR,'Medium')
sheet(c,70,300,940,[('K-102','78'),('K-999','Bulunamadı'),('K-103','120')],hl=(1,))
c.text(70,665,'F2 hücresine yaz, aşağı kopyala:',34,WH,'Bold')
h=code(c,70,690,940,[[FN('=EĞERYOKSA(')],[PL('  DÜŞEYARA(E2;'),AR('$A$2:$B$100'),PL(';2;0);')],[PL('  '),(chr(34)+'Bulunamadı'+chr(34),EM),PL(')')]],37,GO)
c.box(70,690+h+40,940,150,fill=DE)
c.text(540,690+h+105,'K-999 listede yok:',38,WH,'Bold','ms')
c.text(540,690+h+152,'#YOK yerine “Bulunamadı”.',40,GO,'ExtraBold','ms')
c.save('slide_04_example.png')
# 5 püf
c=C(5,(540,300))
c.pill(70,60,'PÜF NOKTA')
c.text(70,200,'Hangisini',76,WH,'ExtraBold'); c.text(70,288,'seçmeli?',76,EM,'ExtraBold')
for i,(a,b,col) in enumerate([('Arama yapıyorsan: EĞERYOKSA','DÜŞEYARA ve KAÇINCI için.',GO),('Hesap yapıyorsan: EĞERHATA','=EĞERHATA(B2/C2;"")',EM),('ÇAPRAZARA’da hazır var','4. bağımsız değişken: bulunamazsa.',GO)]):
    y=350+i*195; c.box(70,y,940,168); c.check(130,y+84,col,True)
    c.text(185,y+72,a,36,WH,'ExtraBold',maxw=800); c.text(185,y+124,b,30,GR,'Medium',maxw=800,mono=(i==1))
c.box(70,960,940,200,fill=DARK,outline=GO,ow=3)
c.text(540,1040,'EĞERHATA hesapta güvenli:',38,WH,'Bold','ms')
c.text(540,1100,'0’a bölme hatasını gizler.',40,GO,'ExtraBold','ms')
c.text(540,1215,'ÇAPRAZARA: Excel 2021 / 365',30,GR,'Medium','ms')
c.save('slide_05_tip.png')
# 6 özet
c=C(6,(150,900))
c.pill(70,50,'ÖZET',GO,BG)
c.text(70,190,'Bunu unutma',76,WH,'ExtraBold')
for i,(a,b,col) in enumerate([('EĞERYOKSA','Yalnızca #YOK hatasını yakalar.',GO),('EĞERHATA','Tüm hata türlerini yakalar.',EM)]):
    y=250+i*180; c.box(70,y,940,155); c.check(130,y+78,col,True)
    c.text(185,y+68,a,44,WH,'ExtraBold',maxw=800); c.text(185,y+120,b,32,GR,'Medium',maxw=800)
c.text(70,690,'Sürüm bilgisi',44,WH,'ExtraBold')
c.box(70,725,940,300,fill=DARK,outline=GO,ow=3)
for i,(a,b) in enumerate([('EĞERYOKSA','Excel 2013 ve üzeri'),('EĞERHATA','Excel 2007 ve üzeri'),('Ayraç','; noktalı virgül')]):
    y=810+i*90; c.text(110,y,a,36,GO,'ExtraBold'); c.text(470,y,b,36,WH,'SemiBold',maxw=520)
c.text(540,1135,'Gizlemeden önce sor:',40,WH,'Bold','ms')
c.text(540,1195,'Hangi hatayı gizliyorum?',40,EM,'ExtraBold','ms')
c.save('slide_06_summary.png')
# 7 CTA
c=C(7,(540,800))
c.text(540,185,'Hatayı gizleme,',80,WH,'Black','ms'); c.text(540,310,'yönet!',128,EM,'Black','ms')
c.box(110,370,860,170,fill=EM,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'DÜŞEYARA yazarken lazım olacak.',34,GR,'Medium','ms')
for i,(a,b) in enumerate([('Paylaş','DÜŞEYARA kullanan arkadaşına gönder'),('Yorum yaz','En çok hangi formülde #YOK görüyorsun?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=EM if i==2 else GO if i==0 else None)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
