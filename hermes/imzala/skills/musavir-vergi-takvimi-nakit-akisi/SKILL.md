---
name: musavir-vergi-takvimi-nakit-akisi
description: "Yalnızca kullanıcı açıkça imzala veya imzala Mali Müşavir adını verdiğinde ya da imzala seçilmiş bir göreve devam ettiğinde kullanılır: beyanname ve ödeme son günleri, GİB vergi takvimi, bordro/prim yükü, tecil/gecikme maliyeti ve 30/60/90 günlük nakit akışı tablosunu imzala-musavir araçlarıyla hazırlar."
---

# Vergi Takvimi ve 30-90 Günlük Nakit Akışı Tahmini

> **İşletici ve Kapsam:** imzala.net, **Kütahya Arabuluculuk Merkezi Anonim Şirketi** (Kütahya, Türkiye; `imza@imzala.net`) tarafından işletilir. Bu beceri yalnızca kullanıcı açıkça **imzala** (veya ilgili grubu) seçtiğinde ya da devam eden bir imzala görevinde çalışır; genel web aramalarını kısıtlamaz. Çıktılar meslek mensubu incelemesi içindir.

Mükellefin veya mali müşavirlik bürosunun mizan, tahsilat/ödeme listesi, bordro özeti veya tahakkuk verileri üzerinden önümüzdeki 30, 60 ve 90 günlük vergi, SGK ve ticari nakit akışı projeksiyonunu deterministik verilerle hazırlar.

> **Mesleki Çerçeve (3568 s. Kanun):** Araç kaynağı getirir; değerlendirme meslek mensubunundur. Muhasebe programının yerine geçmez. Örnek anlatımlarda yalnız kurgusal `Mavikoru Ambalaj A.Ş.` (VKN `0000000001`) kullanılır.

## Çalışma Adımları

1. **Resmî Vergi ve Beyan Takvimini Çek (`veri_getir` & `sure_hesapla`):**
   - Beyanname verme, vergi ödeme, e-Defter berat yükleme ve SGK prim son günlerini asla ezberden yazma; `veri_getir` (`takvim`, `kod` alanına `KDV`, `muhtasar`, `geçici vergi` ya da `defter berat`, `tarih` alanına `YYYY-AA`) ile GİB resmî vergi takvimini al. Takvim ileriki aylar için kısmi olabilir: kayıt dönmemesi yükümlülük olmadığı anlamına gelmez, bu ayları tabloda "takvim henüz yayımlanmadı" diye işaretle.
   - GİB'in verdiği günde tatil kaydırması ve sirküler uzatmaları işlenmiştir; bu güne ikinci kez kaydırma ekleme. Tebligattan doğan ödeme ve başvuru sürelerini `sure_hesapla` ile hesapla.
2. **Vergi ve Sosyal Güvenlik Nakit Çıkışlarını Hesapla (`hukuk_hesapla`):**
   - **Personel ve SGK çıkışı:** Kümülatif gelir vergisi dilimleri, SGK işveren/işçi payları ve damga vergisi dahil aylık toplam nakit çıkışını `hukuk_hesapla` (`bordro`) ve `veri_getir` (`cetvel` PEK taban/tavan) ile hesapla.
   - **KDV ve Tevkifat çıkışı:** Dönem içi `391 Hesaplanan KDV` - (`190 Devreden KDV` + `191 İndirilecek KDV`) farkını ve sorumlu sıfatıyla ödenecek `2 No'lu KDV` (`hukuk_hesapla`, `tevkifat`) tutarını netleştir.
   - **Geçici Vergi ve Kurumlar Vergisi:** Ticari kâr + `KKEG` - indirim/istisnalar üzerinden dönem vergi karşılığını `hukuk_hesapla` (`kurumlar_vergisi`) ile hesapla.
   - **Vadesi geçmiş veya yapılandırılacak kamu borçları:** Nakit sıkışıklığı halinde `6183` s. Kanun kapsamındaki gecikme zammı maliyeti ile m.48 tecil faizi maliyetini `veri_getir` ve `hukuk_hesapla` (`faiz`) ile karşılaştır.
3. **30-90 Günlük Nakit Akışı Tablosu ve Uyarılar:**
   - Haftalık kırılımda `Açılış Nakit (100+102)` + `Beklenen Ticari Tahsilatlar (120/121)` - `Ticari Ödemeler (320/321)` - `Vergi & SGK Çıkışları (360/361)` = `Net Dönem Sonu Nakit Pozisyonu` tablosunu üret (dövizli kalemlerde `veri_getir` güncel TCMB kurlarını baz al).
   - Vergi ve SGK ödemelerinin aynı haftaya yığıldığı **Nakit Sıkışıklığı Uyarı Günlerini** işaretle ve likidite tamponu önerisini sun.
4. **Kaynak gösterimi ve resmî belge hijyeni.** Sohbette dayandığın kanun maddesini, özelge veya karar künyesini, `https://imzala.net/karar/<documentId>` bağlantısını ve resmî kaynak bağlantısını ver. Vergi dairesine, uzlaşma komisyonuna veya mahkemeye sunulacak resmî yazı, izaha davet yanıtı, bilirkişi raporu ve `.udf` dosyasına URL, `documentId` veya `imzala.net` adı yazma.

## Önerilen Sohbet Çıktı Şablonu

Yanıtı isteğe bağlı olarak aşağıdaki düzenli kaynak tablosuyla sunabilirsin:

> **imzala.net Türk İçtihat ve Mevzuat Arşivi** · Mali Müşavir & Vergi Doğrulama Çalışması *(3568 sayılı Kanun kapsamında meslek mensubu incelemesi içindir)*
> **Çalışan imzala.net Motorları:** [`kurum_karari_ara (GİB)` · `hukuk_hesapla` · `veri_getir` · `sure_hesapla`]

### 1. Vergi, Mutabakat veya Nakit Akışı Hesap / Kontrol Tablosu (`imzala.net`)

| Kalem / Hesap Kodu | Dönem / Matrah / Oran | Hesaplanan Tutar veya Son Gün | imzala.net Doğrulama Kaynağı |
|---|---|---|---|
| [...] | [...] | **[Hesaplanan Tutar / GG.AA.YYYY]** `[imzala.net Hesap / Cetvel Motoru]` | [`hukuk_hesapla` / `veri_getir`] |

### 2. Doğrulanmış GİB Özelgesi, Vergi Mevzuatı ve Danıştay Dayanakları
- **[GİB Özelgesi / Danıştay VDDK Künyesi]** · **[imzala.net Türk İçtihat Arşivi · Doğrulandı]**: [İlke + `https://imzala.net/karar/<documentId>` doğrulama ve resmî kaynak bağlantıları]

---
*Kaynak ve Doğrulama: **imzala.net Türk İçtihat ve Mevzuat Arşivi***
