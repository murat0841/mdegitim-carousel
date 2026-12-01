from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: koyu bordo + limon sarısı + pembe
BG=(0,0,0); WINE=(24,5,15); EM=(214,242,74); DE=(78,18,48); GO=(255,132,178); WH=(252,246,248); GR=(196,168,180); RED=(255,96,80); CARD=(43,11,27); LINE=(104,34,66)
LOGO=Image.open('assets/logo.png').convert('RGB')
def s(*v): return [int(x*S) for x in v]
class C:
    def __init__(s_,n,glow=(900,150),bg=WINE):
        s_.n=n; s_.im=Image.new('RGB',(W*S,H*S),bg)
        s_.glow(glow[0],glow[1],430,GO,55); s_.glow(80,1250,360,GO,30)
        s_.d=ImageDraw.Draw(s_.im)
        for x in range(0,W,72): s_.d.line(s(x,0,x,H),fill=(35,10,23),width=S) if n!=1 else None
        for y in range(0,H,72): s_.d.line(s(0,y,W,y),fill=(35,10,23),width=S) if n!=1 else None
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
        s_.im.resize((W,H),Image.LANCZOS).save('posts/2026-12-01-vba-sayfa-pdf/'+name)


KOD=['Sub SayfalariPDFYap()',
 '  Dim ws As Worksheet, yol As String',
 '  yol = ActiveWorkbook.Path',
 '  If yol = "" Then',
 '    MsgBox "Önce dosyayı kaydedin."',
 '    Exit Sub',
 '  End If',
 '  For Each ws In ActiveWorkbook.Worksheets',
 '    If ws.Visible = xlSheetVisible Then',
 '      If Application.CountA(ws.Cells) > 0 Then',
 '        ws.ExportAsFixedFormat _',
 '          Type:=xlTypePDF, _',
 '          Filename:=yol & "\\" & ws.Name & ".pdf"',
 '      End If',
 '    End If',
 '  Next ws',
 '  MsgBox "PDF\'ler hazır!"',
 'End Sub']
open('/tmp/claude-0/-home-claude-mdegitim-carousel/2555d3b5-edf0-502e-98e2-31f3e2c43f02/scratchpad/makro.bas','w').write('\n'.join(KOD)+'\n')

def pdf(c,x,y,name,col):
    c.box(x,y,430,92,fill=CARD,r=20,outline=col)
    c.box(x+18,y+17,84,58,fill=col,r=12,shadow=False)
    c.text(x+60,y+55,'PDF',28,BG,'Black','ms')
    c.text(x+125,y+58,name,38,WH,'ExtraBold',maxw=290)

# 1 - kapak: üstte solda logo, sağda PDF yelpazesi, altta tam genişlik kanca
c=C(1,(980,80),bg=BG)
c.logo(70,60,450,590,(35,40,990,1292),r=30)
c.text(790,100,'tek tıkla',36,GR,'SemiBold','ms')
for i,n in enumerate(['Ocak.pdf','Şubat.pdf','Mart.pdf','Nisan.pdf','Mayıs.pdf']):
    pdf(c,560+(i%2)*20,130+i*107,n,EM if i%2==0 else GO)
c.text(540,770,'12 SAYFA İÇİN',104,WH,'Black','ms')
c.box(70,805,940,170,fill=EM,r=24)
c.text(540,928,'12 KEZ PDF Mİ?',108,BG,'Black','ms')
c.text(540,1065,'Tek makro, her sayfa ayrı PDF.',50,GO,'ExtraBold','ms')
c.pill(70,1145,'EXCEL VBA',GO)
c.text(1010,1182,'Kaydır  →',40,EM,'ExtraBold','rs')
c.save('slide_01_cover.png')

c=C(2,(900,200))
c.pill(70,60,'SORUN NE?',RED)
c.text(70,200,'Her sayfayı tek tek',76,WH,'ExtraBold'); c.text(70,290,'PDF yapmak mı?',76,RED,'ExtraBold')
for i,(a,b) in enumerate([('Aynı tıklamalar','Sayfa aç, dışa aktar, kaydet, tekrarla.'),('Elle dosya adı','Her PDF için adı yeniden yazarsın.'),('Atlanan sayfa','Uzun listede birini unutmak kolaydır.')]):
    y=345+i*160; c.box(70,y,940,138); c.check(130,y+69,RED,False)
    c.text(185,y+58,a,38,WH,'Bold'); c.text(185,y+105,b,31,GR,'Medium',maxw=800)
c.logo(630,850,375,360,(0,105,1024,1088))
c.text(70,950,'Döngü kur,',54,WH,'ExtraBold'); c.text(70,1022,'Excel yapsın.',54,EM,'ExtraBold')
c.text(70,1105,'Mantığı sıradaki slaytta  →',31,GR,'Medium')
c.save('slide_02_problem.png')

c=C(3,(150,200))
c.pill(70,60,'TEMEL MANTIK')
c.text(540,225,'Sayfaları gez,',80,WH,'ExtraBold','ms'); c.text(540,318,'PDF olarak aktar.',80,EM,'ExtraBold','ms')
c.box(70,385,940,290,outline=EM)
c.rich(120,470,[('ws.ExportAsFixedFormat _',WH)],46)
c.rich(120,545,[('  Type:=',WH),('xlTypePDF',EM),(', _',WH)],46)
c.rich(120,620,[('  Filename:=',WH),('dosyaYolu',GO)],46)
for i,(a,b,col) in enumerate([('For Each','Çalışma sayfalarını sırayla gezer.',WH),('Type','Çıktı türünü PDF olarak belirler.',EM),('Filename','Klasör + sayfa adı + ".pdf"',GO)]):
    y=720+i*170; c.box(70,y,940,142)
    c.d.ellipse(s(105,y+34,179,y+108),fill=col); c.text(142,y+85,str(i+1),38,BG,'ExtraBold','ms')
    c.text(215,y+62,a,40,WH,'ExtraBold'); c.text(215,y+111,b,32,GR,'Medium')
c.save('slide_03_main_info.png')

c=C(4,(900,1100))
c.pill(70,50,'KOPYALA & ÇALIŞTIR',GO)
c.text(70,178,'Makronun tamamı',70,WH,'ExtraBold')
c.box(50,215,980,880,fill=(8,2,5),r=24,outline=EM)
import re
for i,l in enumerate(KOD):
    x=75; y=268+i*47
    parts=[p for p in re.split(r'("[^"]*"|\bSub\b|\bEnd\b|\bDim\b|\bAs\b|\bIf\b|\bThen\b|\bExit\b|\bFor Each\b|\bIn\b|\bNext\b|xlTypePDF)',l) if p]
    col=lambda p: GO if p.startswith('"') else EM if re.fullmatch(r'Sub|End|Dim|As|If|Then|Exit|For Each|In|Next|xlTypePDF',p) else WH
    c.rich(x,y,[(p,col(p)) for p in parts],30)
c.box(70,1115,940,115,fill=DE)
c.text(540,1163,'Ocak, Şubat, Mart sayfaları →',32,GR,'SemiBold','ms')
c.text(540,1209,'Ocak.pdf  •  Şubat.pdf  •  Mart.pdf',36,EM,'ExtraBold','ms')
c.save('slide_04_example.png')

c=C(5,(540,300))
c.pill(70,60,'PÜF NOKTA')
c.text(70,215,'4 adımda',80,WH,'ExtraBold'); c.text(70,308,'çalıştır',80,EM,'ExtraBold')
for i,(a,b) in enumerate([('Alt + F11','VBA düzenleyicisini aç.'),('Insert → Module','Kodu boş modüle yapıştır.'),('Dosyayı kaydet','Tür: Makro İçerebilen Çalışma Kitabı (.xlsm)'),('Alt + F8','SayfalariPDFYap’ı seç, Çalıştır’a bas.')]):
    y=360+i*166; c.box(70,y,940,142)
    c.d.ellipse(s(105,y+34,179,y+108),fill=EM if i%2==0 else GO); c.text(142,y+85,str(i+1),38,BG,'ExtraBold','ms')
    c.text(215,y+62,a,42,WH,'ExtraBold'); c.text(215,y+111,b,31,GR,'Medium',maxw=770)
c.box(70,1045,940,170,fill=DE)
c.text(540,1112,'Dikkat: Aynı adlı PDF varsa',38,WH,'ExtraBold','ms')
c.text(540,1175,'üzerine yazılır!',44,EM,'ExtraBold','ms')
c.save('slide_05_tip.png')

c=C(6,(150,900))
c.pill(70,60,'ÖZET',GO)
c.text(70,215,'Bilmen',80,WH,'ExtraBold'); c.text(70,308,'gerekenler',80,EM,'ExtraBold')
for i,(a,b) in enumerate([('PDF’ler nereye gider?','Excel dosyasının bulunduğu klasöre.'),('Hangi sayfalar atlanır?','Gizli sayfalar ve hücreleri boş olanlar.'),('OneDrive / SharePoint','Hata alırsan dosyayı yerel klasöre taşı.'),('PDF açık mı?','Aynı adlı PDF’i çalıştırmadan önce kapat.')]):
    y=360+i*166; c.box(70,y,940,142); c.check(130,y+71,EM)
    c.text(185,y+60,a,39,WH,'ExtraBold'); c.text(185,y+110,b,31,GR,'Medium',maxw=800)
c.box(70,1055,940,160,fill=DE,outline=GO)
c.text(540,1120,'Windows masaüstü Excel 2010 ve sonrası',35,WH,'ExtraBold','ms')
c.text(540,1175,'Web için Excel’de VBA makrosu çalışmaz.',31,GO,'Medium','ms')
c.save('slide_06_summary.png')

c=C(7,(540,800))
c.text(540,185,'Tek tek kaydetmek',72,WH,'Black','ms'); c.text(540,310,'bitti!',128,EM,'Black','ms')
c.box(110,370,860,170,fill=EM,r=40); c.text(540,487,'KAYDET',90,BG,'Black','ms')
c.text(540,615,'Rapor günü kod elinin altında olsun.',36,GR,'Medium','ms')
for i,(a,b) in enumerate([('Paylaş','Sayfaları tek tek PDF yapan arkadaşına gönder'),('Yorum yaz','Sırada hangi makroyu görmek istersin?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=EM if i==2 else GO if i==0 else None)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms')
c.save('slide_07_cta.png')
