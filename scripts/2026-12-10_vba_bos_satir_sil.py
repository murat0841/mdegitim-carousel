from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: yanik pas kizili + gok mavisi + acik leylak
BG=(0,0,0); WINE=(80,31,9); EM=(82,196,250); DE=(124,54,22); GO=(220,204,255); WH=(255,250,246); GR=(236,202,184); CARD=(108,45,17); LINE=(166,88,48); DARK=(40,15,4)
import os; os.makedirs('posts/2026-12-10-vba-bos-satir-sil',exist_ok=True)
LOGO=Image.open('assets/logo.png').convert('RGB')
def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(s_,n,glow=(900,150),bg=WINE):
        s_.n=n; s_.im=Image.new('RGB',(W*S,H*S),bg)
        s_.glow(glow[0],glow[1],430,EM,38); s_.glow(80,1250,360,GO,16)
        s_.d=ImageDraw.Draw(s_.im)
        for x in range(0,W,72): s_.d.line(s(x,0,x,H),fill=(98,42,16),width=S) if n!=1 else None
        for y in range(0,H,72): s_.d.line(s(0,y,W,y),fill=(98,42,16),width=S) if n!=1 else None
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
        s_.im.resize((W,H),Image.LANCZOS).save('posts/2026-12-10-vba-bos-satir-sil/'+name)






def code(c,x,y,w,lines,sz=32,lh=48,out=EM):
    h=len(lines)*lh+44
    c.box(x,y,w,h,fill=DARK,outline=out,ow=3,r=22)
    for i,l in enumerate(lines): c.rich(x+34,y+54+i*lh,l,sz)
    return h
def table(c,x,y,w,rows,rh=60,mark=True):
    c.box(x,y,w,rh*(len(rows)+1)+24,fill=DARK,r=22,outline=LINE)
    c.d.rounded_rectangle(s(x+12,y+12,x+w-12,y+12+rh),12*S,fill=DE)
    c.text(x+34,y+12+int(rh*.68),'#',28,GO,'ExtraBold'); c.text(x+100,y+12+int(rh*.68),'Ürün',28,GO,'ExtraBold'); c.text(x+w-34,y+12+int(rh*.68),'Adet',28,GO,'ExtraBold','rs')
    for i,r in enumerate(rows):
        yy=y+12+rh*(i+1); base=yy+int(rh*.68)
        c.text(x+34,base,str(i+2),26,GR,'SemiBold')
        if r is None:
            if mark:
                c.d.rounded_rectangle(s(x+84,yy+6,x+w-12,yy+rh-4),10*S,outline=EM,width=2*S)
                c.text(x+100,base,'boş satır',26,EM,'SemiBold')
        else:
            c.text(x+100,base,r[0],30,WH,'SemiBold'); c.text(x+w-34,base,r[1],30,WH,'SemiBold','rs')

# 1 kapak: solda kanca, sagda tam boy satir seridi
c=C(1,(950,500),bg=BG)
X0=700
c.d.rectangle(s(X0,0,W,1225),fill=DARK)
c.d.line(s(X0,0,X0,1225),fill=EM,width=4*S)
empty={2,4,5,8,10,11,14}
for i in range(1,17):
    y=(i-1)*76
    c.d.line(s(X0,y+76,W,y+76),fill=LINE,width=S)
    c.text(X0+46,y+50,str(i),28,GR,'SemiBold','ms')
    if i in empty:
        c.d.rounded_rectangle(s(X0+92,y+10,W-20,y+66),12*S,fill=EM)
        c.text(X0+226,y+50,'BOŞ  ×',32,BG,'ExtraBold','ms')
    else:
        c.d.rounded_rectangle(s(X0+105,y+30,X0+105+(150,210,120,180)[i%4],y+48),9*S,fill=LINE)
c.pill(60,60,'EXCEL VBA',GO,BG)
c.text(60,265,'Boş satırları',68,WH,'ExtraBold',maxw=610)
c.text(60,345,'hâlâ tek tek mi',64,WH,'ExtraBold',maxw=610)
c.text(60,425,'siliyorsun?',68,WH,'ExtraBold',maxw=610)
c.text(52,600,'TEK',170,EM,'Black',maxw=610)
c.text(52,760,'TIKLA',170,EM,'Black',maxw=610)
c.text(60,840,'Kısa bir makro yeter.',38,GO,'Bold',maxw=610)
c.logo(65,900,240,305,(45,345,474,891),r=24)
c.text(350,1175,'Kaydır  →',42,EM,'ExtraBold')
c.save('slide_01_cover.png')
# 2 sorun
c=C(2,(900,200))
c.pill(70,60,'SORUN NE?')
c.text(70,200,'Boş satır listeyi',70,WH,'ExtraBold'); c.text(70,285,'parçalara böler',70,EM,'ExtraBold')
for i,(a,b) in enumerate([('Seçim yarıda kalır','Ctrl+Shift+↓ boşlukta durur.'),('Filtre alanı eksik kalır','Otomatik aralık boşlukta biter.'),('Elle silmek yorar','Uzun listede satır kaçırırsın.')]):
    y=345+i*160; c.box(70,y,940,138); c.check(130,y+69,EM,False)
    c.text(185,y+58,a,36,WH,'Bold',maxw=800); c.text(185,y+105,b,30,GR,'Medium',maxw=800)
c.logo(630,850,375,360,(0,105,1024,1088))
c.text(70,950,'Çözüm:',54,WH,'ExtraBold'); c.text(70,1022,'VBA makrosu',60,GO,'ExtraBold')
c.text(70,1105,'Kod sırada  →',32,GR,'Medium')
c.save('slide_02_problem.png')
# 3 kod
c=C(3,(150,200))
c.pill(70,60,'KOD',GO,BG)
c.text(70,200,'Kopyala, yapıştır',68,WH,'ExtraBold')
K=lambda t:(t,EM); P=lambda t:(t,WH); N=lambda t:(t,GO)
h=code(c,40,250,1000,[
 [K('Sub '),P('BosSatirlariSil()')],
 [K('    Dim '),P('i '),K('As Long'),P(', son '),K('As Long')],
 [K('    With '),P('ActiveSheet.UsedRange')],
 [P('        son = .Row + .Rows.Count - 1')],
 [K('    End With')],
 [P('    Application.ScreenUpdating = '),K('False')],
 [K('    For '),P('i = son '),K('To '),P('1 '),N('Step -1')],
 [K('        If '),P('Application.CountA(Rows(i)) = 0 '),K('Then')],
 [P('            Rows(i).Delete')],
 [K('        End If')],
 [K('    Next '),P('i')],
 [P('    Application.ScreenUpdating = '),K('True')],
 [K('End Sub')],
],32,56)
c.box(70,250+h+35,940,130,fill=DE)
c.text(540,250+h+90,'Etkin sayfada, tamamen boş',36,WH,'Bold','ms')
c.text(540,250+h+140,'satırları siler.',36,GO,'ExtraBold','ms')
c.save('slide_03_main_info.png')
# 4 ornek
c=C(4,(900,1100))
c.pill(70,60,'ÖRNEK',GO,BG)
c.text(70,200,'Önce / Sonra',74,WH,'ExtraBold')
c.text(70,265,'Önce: arada 3 boş satır var',34,EM,'Bold')
table(c,70,290,940,[('Kalem','12'),None,('Defter','30'),None,None,('Silgi','8')],rh=62)
c.text(70,800,'Sonra: liste tek parça',34,GO,'Bold')
table(c,70,825,940,[('Kalem','12'),('Defter','30'),('Silgi','8')],rh=62)
c.text(540,1180,'Satırlar yukarı kayar, sıra bozulmaz.',34,WH,'Bold','ms')
c.save('slide_04_example.png')
# 5 puf
c=C(5,(540,300))
c.pill(70,60,'PÜF NOKTA')
c.text(70,200,'Çalıştırmadan',76,WH,'ExtraBold'); c.text(70,288,'önce yedek al!',76,EM,'ExtraBold')
for i,(a,b,col) in enumerate([('Ctrl+Z geri getirmez','Makronun yaptığı silme geri alınamaz.',EM),('Neden Step -1?','Alttan silince satır atlanmaz.',GO),('Formül varsa satır dolu sayılır','Sonucu "" olsa bile silinmez.',GO),('Biçimli ama boş satır','Yalnızca renk, kenarlık varsa silinir.',GO)]):
    y=350+i*200; c.box(70,y,940,172); c.check(130,y+86,col,i!=0)
    c.text(185,y+74,a,38,WH,'ExtraBold',maxw=800); c.text(185,y+128,b,31,GR,'Medium',maxw=800)
c.save('slide_05_tip.png')
# 6 ozet
c=C(6,(150,900))
c.pill(70,50,'ÖZET',GO,BG)
c.text(70,190,'4 adımda çalıştır',72,WH,'ExtraBold')
for i,(a,b) in enumerate([('Alt + F11','VBA düzenleyicisini aç.'),('Insert > Module','Kodu yapıştır.'),('Alt + F8','BosSatirlariSil’i seç, çalıştır.'),('.xlsm olarak kaydet','Makro dosyada kalsın.')]):
    y=250+i*195; c.box(70,y,940,168)
    c.d.ellipse(s(100,y+52,164,y+116),fill=EM); c.text(132,y+97,str(i+1),36,BG,'ExtraBold','ms')
    c.text(195,y+72,a,44,WH,'ExtraBold',maxw=790); c.text(195,y+125,b,32,GR,'Medium',maxw=790)
c.text(540,1105,'Windows kısayolları.',32,GR,'Medium','ms')
c.text(540,1180,'Önce kopya dosyada dene.',42,EM,'ExtraBold','ms')
c.save('slide_06_summary.png')
# 7 CTA
c=C(7,(540,800))
c.text(540,185,'Boş satırlara',80,WH,'Black','ms'); c.text(540,310,'veda et!',128,EM,'Black','ms')
c.box(110,370,860,170,fill=EM,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'Kod lazım olduğunda elinin altında olsun.',34,GR,'Medium','ms')
for i,(a,b) in enumerate([('Paylaş','Uzun listelerle uğraşan arkadaşına gönder'),('Yorum yaz','Hangi işi makroyla yapmak istersin?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=EM if i==2 else GO if i==0 else None)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
