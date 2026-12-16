from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S=2; W,H=1080,1350
F='/usr/share/fonts/opentype/inter/'
OUT='posts/2026-12-16-vba-sayfa-listesi/'; os.makedirs(OUT,exist_ok=True)
def font(sz,w='Bold',mono=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf' if mono else F+(f'InterDisplay-{w}.otf' if sz>=50 else f'Inter-{w}.otf')
    return ImageFont.truetype(p,sz*S)
# Palet: arduvaz grisi + neon turuncu + orkide
BGC=(36,48,62); BK=(0,0,0); OR=(255,146,43); OK=(216,146,255); WH=(248,249,251); GR=(178,192,208)
CARD=(50,65,83); LINE=(92,112,136); DARK=(19,26,36); HEAD=(70,89,112); EMP=(28,37,49)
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


CODE="""Sub SayfaListesi()
  Dim ws As Worksheet, h As Worksheet
  Dim i As Long
  Set h = Worksheets.Add( _
      Before:=Sheets(1))
  h.Range("A1").Value = "Sayfalar"
  i = 2
  For Each ws In Worksheets
    If ws.Name <> h.Name And _
       ws.Visible = xlSheetVisible Then
      h.Hyperlinks.Add _
        Anchor:=h.Cells(i, 1), _
        Address:="", _
        SubAddress:="'" & _
          Replace(ws.Name, "'", "''") & "'!A1", _
        TextToDisplay:=ws.Name
      i = i + 1
    End If
  Next ws
  h.Columns(1).AutoFit
End Sub"""
SHEETS=['Ocak','Şubat','Mart','Satışlar','Stok','Özet']

def listbox(c,x,y,w,rh,fs):
    c.box(x,y,w,rh*(len(SHEETS)+1)+16,fill=DARK,outline=LINE)
    c.d.rounded_rectangle(s(x+10,y+8,x+w-10,y+8+rh),14*S,fill=HEAD)
    c.text(x+36,y+8+rh*.68,'Sayfalar',fs,WH,'ExtraBold')
    for i,n in enumerate(SHEETS):
        yy=y+8+rh*(i+1); c.d.line(s(x+10,yy,x+w-10,yy),fill=LINE,width=S)
        wd=c.text(x+36,yy+rh*.68,n,fs,OR,'Bold')
        c.d.line(s(x+36,yy+rh*.8,x+36+wd,yy+rh*.8),fill=OR,width=2*S)

def tabs(c,y,names,active=None,x=70):
    for n in names:
        f=font(28,'Bold'); wd=c.tw(n,f)+40
        c.box(x,y,wd,58,fill=OK if n==active else CARD,r=12,outline=LINE)
        c.text(x+wd/2,y+39,n,28,DARK if n==active else GR,'Bold','ms'); x+=wd+10
    return x

# 1 kapak: ortada dev liste, altta kanca
c=C(1,(900,300),bg=BK)
c.logo(70,60,300)
c.pill(440,70,'EXCEL VBA',OK,DARK)
listbox(c,440,150,570,76,40)
x=tabs(c,785,['Ocak','Şubat','Mart','Satışlar','Stok'])
c.text(x+8,826,'…',40,GR,'Bold')
c.text(540,960,'30 sayfa arasında',76,WH,'ExtraBold','ms')
c.text(540,1070,'KAYBOLDUN MU?',108,OR,'Black','ms')
c.text(540,1150,'Tıklanabilir sayfa listesi, tek makro.',36,OK,'Bold','ms')
c.text(540,1218,'Kaydır  →',34,WH,'ExtraBold','ms')
c.save('slide_01_cover.png')

# 2 sorun
c=C(2)
c.pill(70,60,'SORUN NE?',OK,DARK)
c.text(70,210,'Aradığın sayfa',84,WH,'ExtraBold'); c.text(70,310,'hangi köşede?',84,OR,'Black')
c.box(60,360,960,100,fill=DARK,outline=LINE)
x=tabs(c,381,['◄','►','Nisan','Mayıs','Haziran','Temmuz','…'],x=85)
for i,t in enumerate(['Sekmeler ekrana\nsığmaz.','Oklarla tek tek\nkaydırırsın.','Yanlış sayfayı\naçar, dönersin.']):
    y=570+i*180; c.d.ellipse(s(75,y-30,105,y),fill=OK)
    for j,l in enumerate(t.split('\n')): c.text(130,y+j*52,l,42,WH,'Bold',maxw=470)
c.logo(640,560,370)
c.text(70,1185,'Çözüm: ilk sayfaya tıklanabilir bir liste.',38,OR,'ExtraBold')
c.save('slide_02_problem.png')

# 3 kod
c=C(3,(950,100))
c.pill(70,45,'KODU KOPYALA')
c.text(70,170,'SayfaListesi makrosu',62,WH,'ExtraBold')
c.box(50,210,980,975,fill=DARK,outline=OR,ow=3)
f=font(28,mono=True)
for i,l in enumerate(CODE.split('\n')):
    assert c.tw(l,f)<=920,l
    col=OK if l.startswith(('Sub','End Sub')) else OR if 'Hyperlinks' in l else WH
    c.d.text(s(85,262+i*44),l,font=f,fill=col,anchor='ls')
c.text(540,1228,'Satır sonundaki  _  : komut alt satırda sürüyor.',30,GR,'Medium','ms')
c.save('slide_03_main_info.png')

# 4 ornek: calistirma ve sonuc
c=C(4,(150,1100))
c.pill(70,50,'ÖRNEK',OK,DARK)
c.text(70,190,'4 adımda çalıştır',72,WH,'ExtraBold')
for i,(a,b) in enumerate([('Alt + F11','VBA düzenleyicisi açılır'),('Insert > Module','Kodu yapıştır'),('Alt + F8','SayfaListesi → Çalıştır'),('.xlsm','olarak kaydet, makro kalsın')]):
    y=235+i*100; c.box(70,y,940,86,r=20)
    c.text(100,y+56,str(i+1),34,OK,'Black'); c.text(150,y+56,a,36,OR,'ExtraBold'); c.text(480,y+55,b,30,WH,'SemiBold',maxw=510)
c.text(70,690,'Sonuç: en başa yeni sayfa',38,WH,'ExtraBold')
listbox(c,70,720,520,62,32)
c.text(640,880,'İsme tıkla,',48,WH,'ExtraBold'); c.text(640,945,'o sayfanın',48,OR,'ExtraBold'); c.text(640,1010,'A1 hücresine git.',42,OR,'ExtraBold',maxw=390)
c.save('slide_04_example.png')

# 5 puf nokta
c=C(5,(540,300))
c.pill(70,60,'PÜF NOKTA',OK,DARK)
c.text(70,210,'Makrosuz da',84,WH,'ExtraBold'); c.text(70,310,'hızlı geçiş var',84,OR,'Black')
c.box(70,370,940,330)
c.text(540,455,'Sol alttaki sayfa oklarına',44,WH,'Bold','ms')
c.text(540,550,'SAĞ TIKLA',80,OK,'Black','ms')
c.text(540,645,'Sayfaların listesi açılır, birini seç.',36,GR,'SemiBold','ms')
for i,(k,v) in enumerate([('Ctrl + PageDown','Sonraki sayfa'),('Ctrl + PageUp','Önceki sayfa')]):
    y=740+i*150; c.box(70,y,940,125,fill=DARK,outline=LINE)
    c.text(110,y+79,k,46,OR,'Black'); c.text(970,y+77,v,36,WH,'Bold','rs')
c.text(540,1110,'Windows kısayolları.',32,GR,'Medium','ms')
c.text(540,1185,'Listeyle birlikte kullanırsan daha hızlı.',36,OK,'ExtraBold','ms')
c.save('slide_05_tip.png')

# 6 ozet
c=C(6,(150,900))
c.pill(70,50,'ÖZET')
c.text(70,195,'Bilmen gerekenler',80,WH,'ExtraBold')
for i,(a,b) in enumerate([('Gizli sayfalar listeye girmez','Yalnızca görünen çalışma sayfaları yazılır.'),
    ('Liste kendiliğinden güncellenmez','Sayfa eklersen eskisini sil, yeniden çalıştır.'),
    ('Yapı koruması kapalı olmalı','Çalışma kitabı korumalıysa sayfa eklenemez.'),
    ('Makro dosyası: .xlsm','.xlsx olarak kaydedersen kod silinir.')]):
    y=250+i*230; c.box(70,y,940,200); col=OK if i%2 else OR
    c.d.ellipse(s(100,y+42,156,y+98),fill=col); c.text(128,y+82,str(i+1),32,DARK,'ExtraBold','ms')
    c.text(185,y+86,a,42,WH,'ExtraBold',maxw=800); c.text(100,y+160,b,35,col,'SemiBold',maxw=890)
c.save('slide_06_summary.png')

# 7 CTA
c=C(7,(540,800))
c.text(540,185,'Sayfa aramayı',84,WH,'Black','ms'); c.text(540,305,'bırak!',110,OR,'Black','ms')
c.box(110,370,860,170,fill=OK,r=40); c.text(540,487,'KAYDET',90,DARK,'Black','ms')
c.text(540,615,'Kod lazım olduğunda elinin altında olsun.',34,GR,'Medium','ms')
for i,(a,b) in enumerate([('Paylaş','Çok sayfalı dosyayla boğuşan arkadaşına gönder'),('Yorum yaz','Senin dosyanda kaç sayfa var?'),('Takip et','@mdegitim ile yeni Excel ve VBA ipuçları')]):
    y=680+i*175; c.box(70,y,940,145,outline=OR if i==2 else OK if i==0 else None,ow=3)
    c.text(540,y+63,a,42,WH,'ExtraBold','ms'); c.text(540,y+112,b,31,GR,'Medium','ms',maxw=880)
c.save('slide_07_cta.png')
