# Paylaşım geçmişi

- 2026-11-27: ÇAPRAZARA (DÜŞEYARA alternatifi)
- 2026-11-27: BENZERSİZ + SIRALA (tekrarlı listeler)
- 2026-11-30: ÇOKETOPLA (çok şartlı toplama, ETOPLA farkı)
- 2026-12-01: VBA ile her sayfayı ayrı PDF kaydetme (ExportAsFixedFormat döngüsü)
- 2026-12-02: ETARİHLİ ile yaş/kıdem hesabı (yıl ve kalan ay)
- 2026-12-03: Koşullu biçimlendirmede formülle tüm satırı renklendirme (=$D2="Gecikti", VE+BUGÜN ile gecikme uyarısı)
- 2026-12-04: Bağımlı açılır liste (şehir→ilçe, DOLAYLI + Seçimden Oluştur, boşluk için YERİNEKOY)
- 2026-12-07: FİLTRE işlevi (tek formülle tüm eşleşmeler, çoklu şart * ve +, Excel 2021/365)
- 2026-12-08: Veri Doğrulama + EĞERSAY ile tekrarlı girişi engelleme (Özel formül, Hata Uyarısı, Geçersiz Veriyi Daire İçine Al)
- 2026-12-09: EĞERYOKSA vs EĞERHATA (DÜŞEYARA #YOK hatasını doğru gizleme, EĞERHATA her hatayı gizler)
- 2026-12-10: VBA ile tamamen boş satırları tek tıkla silme (UsedRange, CountA, Step -1; geri alınamaz, önce yedek)
- 2026-12-11: ALTTOPLAM ile filtrelenmiş listede doğru toplam (9 ve 109 farkı, Alt + =)
- 2026-12-14: TAMİŞGÜNÜ / İŞGÜNÜ ile iş günü ve teslim tarihi hesabı (TAMİŞGÜNÜ.ULUSL kod 11, Cumartesi çalışılan yerler)
- 2026-12-15: METİNBİRLEŞTİR (listeyi tek hücrede birleştirme, DOĞRU/YANLIŞ boşları atla, EĞER ile şartlı; Excel 2019+)

## Palet kuralı (kullanıcı talimatı, kalıcı)
Her yeni carousel önceki hiçbir paletle aynı veya benzer olmayacak. Sadece ton değiştirmek yetmez; ana renk ailesi ve vurgu renkleri farklı olmalı. Arka plan koyu kalır (kapak siyah). Üretimden önce aşağıdaki listeye bak, yeni paleti seçince buraya ekle.

Kullanılan paletler (arka plan / vurgu 1 / vurgu 2):
- 2026-11-27 ÇAPRAZARA: siyah-yeşil / zümrüt yeşili / altın sarısı
- 2026-11-27 BENZERSİZ: siyah-mor / turkuaz / lavanta
- 2026-11-30 ÇOKETOPLA: gece laciverti / turuncu / buz mavisi
- 2026-12-01 VBA PDF: koyu bordo / limon sarısı / pembe
- 2026-12-02 ETARİHLİ: kömür grisi / kırmızı / çelik gümüşü
- 2026-12-03 SATIR RENKLENDİRME: koyu kahve / bakır / nane yeşili (krem yazı)
- 2026-12-04 BAĞIMLI LİSTE: petrol mavisi / mercan / vanilya sarısı
- 2026-12-07 FİLTRE: derin mor / fuşya / limon yeşili
- 2026-12-08 TEKRARLI GİRİŞ: koyu zeytin / şeftali / peygamber çiçeği mavisi
- 2026-12-09 EĞERYOKSA/EĞERHATA: koyu orman yeşili / kiremit / krem
- 2026-12-10 VBA BOŞ SATIR: yanık pas kızılı / gök mavisi / açık leylak
- 2026-12-11 ALTTOPLAM: koyu hardal / gül pembesi / akuamarin
- 2026-12-14 TAMİŞGÜNÜ: koyu ahududu / buz camgöbeği / safran
- 2026-12-15 METİNBİRLEŞTİR: koyu çivit / elma yeşili / kum bej
- 2026-12-16 VBA SAYFA LİSTESİ: arduvaz grisi / neon turuncu / orkide
- 2026-12-17 İKİ LİSTE KARŞILAŞTIRMA: sıcak vizon / kobalt mavisi / fıstık yeşili
- 2026-12-18 ÇOKEĞER: koyu mürekkep yeşili / şeftali pembe / sarı
- 2026-12-21 METNEÇEVİR: koyu indigo gece / aqua-nane / kehribar
- 2026-12-22 HIZLI DOLDURMA: koyu deniz yeşili / limon-lime / eflatun
- 2026-12-23 TOPLA.ÇARPIM: koyu çelik mavisi / ayçiçeği sarısı / şeker pembesi
- 2026-12-24 İNDİS+KAÇINCI: koyu kakao / elektrik mavisi / lavanta
- 2026-12-25 EĞERSAY JOKER: koyu patlıcan-vişne / bal sarısı / buz turkuazı
- 2026-12-28 SOLDAN+BUL: koyu duman moru / kiremit / pudra mavisi
- 2026-12-29 KYUVARLA: koyu grafit-çam yeşili / menekşe / sıcak sarı
- 2026-12-30 3B TOPLAMA: koyu ultramarin / domates kırmızısı / nane
- 2026-12-31 YERİNEKOY: koyu kaktüs grisi-yeşil / karpuz kırmızısı / gök mavisi
Yakın zamanda denenmemiş yönler: kömür grisi + kırmızı; koyu orman yeşili + krem; petrol mavisi + mercan; koyu kahve + bakır/altın; derin mor + fuşya; çivit mavisi + kiremit/şeftali.
- 2026-12-16: VBA ile tıklanabilir sayfa listesi (SayfaListesi makrosu, Hyperlinks.Add; sayfa oklarına sağ tık, Ctrl + PageUp/PageDown)
- 2026-12-17: EĞERSAY ile iki listeyi karşılaştırıp eksikleri bulma (EĞER + EĞERSAY=0, FİLTRE ile eksik listesi 2021/365, KIRP ile boşluk temizliği)
- 2026-12-18: ÇOKEĞER ile iç içe EĞER yerine çok şartlı sonuç (prim grubu örneği, son çifte DOĞRU, #YOK; Excel 2019+/365)
- 2026-12-21: METNEÇEVİR ile tarihten gün/ay adı (gggg, aaaa, yyyy, gg; sonuç metindir; İngilizce Excel'de dddd/mmmm)
- 2026-12-22: Hızlı Doldurma Ctrl+E (örnekten desen öğrenir, Ad Soyad → A. Kaya; sonuç sabit değerdir, kaynak değişirse yenilenmez; Excel 2013+)
- 2026-12-23: TOPLA.ÇARPIM ile yardımcı sütunsuz Adet×Fiyat toplamı (şart için (A2:A5="Defter")*B2:B5*C2:C5, aralık boyutu eşit olmalı yoksa #DEĞER!; tüm sürümler)
- 2026-12-24: İNDİS + KAÇINCI ile sola doğru arama (DÜŞEYARA sola bakamaz; sona 0 tam eşleşme; #YOK için EĞERYOKSA Excel 2013+; tüm sürümler)
- 2026-12-25: EĞERSAY ile joker karakter (*, ?, ~; "*Kalem*" içeren, "*"&D1&"*" hücre bağlama, "*~?*" gerçek ? arama; ETOPLA/ÇOKETOPLA/DÜŞEYARA/KAÇINCI'da da çalışır; tüm sürümler)
- 2026-12-28: SOLDAN + BUL ile Ad Soyad'ı ayırma (SOLDAN(A2;BUL(" ";A2)-1), SAĞDAN(A2;UZUNLUK(A2)-BUL(" ";A2)); boşluk yoksa #DEĞER!, EĞERHATA ile sar; ilk boşluğa göre böler; tüm sürümler)
- 2026-12-29: KYUVARLA ile fiyatı 5'in katına yuvarlama (=KYUVARLA(A2;5), kuruş için 0,05, tam ortada sıfırdan uzağa yuvarlar 12,50→15, sayı ve kat işareti farklıysa #SAYI!; Excel 2007+)
- 2026-12-30: 3B başvuru ile birden çok sayfayı tek formülde toplama (=TOPLA(Ocak:Mart!B2), boşluklu adda 'Ocak 26:Mart 26'!B2 tırnak, aralık dışına özet sayfası yoksa döngüsel başvuru, ORTALAMA/MAK/MİN çalışır ETOPLA çalışmaz; tüm sürümler)
- 2026-12-31: YERİNEKOY ile telefon numarasından tire/boşluk temizleme (=YERİNEKOY(YERİNEKOY(A2;" ";"");"-";""), boş tırnak siler, sonuç metindir DEĞER ile sayıya, büyük/küçük harf duyarlı, 4. değer kaçıncı_metin; tüm sürümler)
- 2027-01-01: SERİAY ile ayın son günü / vade tarihi (=SERİAY(A2;0) aynı ay sonu, 1 gelecek ay, -1 önceki ay sonu; ayın ilk günü =SERİAY(A2;-1)+1; sonuç seri sayı, Tarih biçimi gerekir; tüm güncel sürümler)
- 2027-01-01 SERİAY: koyu mahun / yeşim yeşili / şampanya
