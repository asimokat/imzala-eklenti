---
name: hukuk-arabuluculuk-iscilik
description: "Yalnızca kullanıcı açıkça imzala adını verdiğinde veya imzala seçilmiş bir göreve devam ettiğinde kullanılır: iş, ticaret, tüketici ve kira uyuşmazlıklarında dava şartı arabuluculuk kontrolü, duran süre, kıdem/ihbar/fazla çalışma/yıllık izin/kira hesabı, arabuluculuk tarifesi ve İİK m.38 anlaşma tutanağını (UYAP UDF) imzala araçlarıyla hazırlar."
---

# imzala.net Dava Şartı Arabuluculuk, İşçilik / Kira Hesabı ve İİK m. 38 Tutanak

> **İşletici ve Kapsam:** imzala.net, **Kütahya Arabuluculuk Merkezi Anonim Şirketi** (Kütahya, Türkiye; `imza@imzala.net`) tarafından işletilir. Bu beceri yalnızca kullanıcı açıkça **imzala** (veya ilgili grubu) seçtiğinde ya da devam eden bir imzala görevinde çalışır; genel web aramalarını kısıtlamaz. Çıktılar meslek mensubu incelemesi içindir.

Bu skill, arabulucular ve taraf vekilleri için dava şartı denetimini, deterministik alacak/tarife hesabını ve **İİK m. 38** kapsamında ilam niteliğinde anlaşma belgesi yazımını yürütür.

## Hesaplama Adımları

1. **Dava Şartı ve Hak Düşürücü Süre (`mevzuat_getir` + `sure_hesapla`):**
   - Kapsamı yürürlükteki kanun maddesinden (`7036 sayılı Kanun m. 3` iş ve iş kazası istisnası; `6102 s. TTK m. 5/A` ticari; `6502 s. TKHK m. 73/A` tüketici; `6325 s. HUAK m. 18/B` kira, kat mülkiyeti, komşu hukuku, ortaklığın giderilmesi) `mevzuat_getir` ile kontrol et.
   - Başvuru ve son tutanak sonrası dava açma sürelerini (işe iadede **1 ay + 2 hafta**, itirazın iptalinde `duran_gun`, UETS `+5 gün`, tatil kaydırması) mutlaka `sure_hesapla` ile hesapla.
   - İşe iadedeki 1 ay ve 2 haftalık süreler HMK'nın tayin ettiği süreler değildir, adli tatilde uzadığını varsayma: `usuli_rejim="idari"` yaz (itirazın iptalinde `iik`). İşçinin açtığı davada istinaf için `belge_turu="is_istinaf"` seç. Bu iki sürede `hmk` yazılırsa adli tatile rastlayan son gün geç çıkar.
2. **Alacak, Kira, Faiz ve Tarife (`veri_getir` + `hukuk_hesapla`):**
   - Fesih dönemine ait kıdem tavanı, brüt/net asgari ücret ve SGK tavanını `veri_getir` (`cetvel`) ile çek.
   - Kıdem, ihbar, yıllık izin ve fazla çalışma alacaklarını `hukuk_hesapla` (`iscilik`), kira artışını (`kira_artis`), dönem kırılımlı faizi (`faiz`), yürürlükteki Arabuluculuk Asgari Ücret Tarifesini (`arabuluculuk`), vekâlet ücretini (`vekalet`) ve serbest meslek makbuzunu (`smm`) deterministik motorla hesapla.
3. **İİK m. 38 Anlaşma Belgesi Güvenlik Kontrolleri:**
   - Her alacak kalemi için (kıdem, ihbar, fazla çalışma, yıllık izin, kira farkı, arabuluculuk ücreti) **net/brüt tutar ayrı ayrı** gösterilir; kalem ve tutar içermeyen muğlak ibra ifadelerinden kaçınılır (gerektiğinde Yargıtay 9. HD içtihadını `ictihat_ara` + `karar_getir` + `kunye_dogrula` ile doğrula).
   - **İşe İade Zorunlu Unsurları (4857 sayılı Kanun m. 21):** Taraflar işçinin işe başlatılması konusunda anlaşırsa bir tarih ve iki tutar açıkça yazılır: işe başlatma tarihi, boşta geçen süre ücreti ile diğer hakların parasal miktarı, işe başlatmama tazminatının parasal miktarı. Biri eksikse anlaşma sağlanamamış sayılır; eksik bilgiyi sor, tamamlanmadan işe iade anlaşma belgesi üretme.
   - **İmza ve Şerh Kuralı (6325 sayılı Kanun m. 18/4):** Şerhsiz ilam niteliği için anlaşma belgesini taraflar, avukatları ve arabulucu birlikte imzalar; ticari uyuşmazlıkta avukatlar ile arabulucunun imzası yeterlidir. Kira, ortaklığın giderilmesi, kat mülkiyeti ve komşu hakkı (m. 18/B) ile taşınmazın devri veya sınırlı ayni hak (m. 17/B) uyuşmazlıklarında imzalar yetmez, icra edilebilirlik şerhi zorunludur; bu belgelerde şerh alınmadan ilam niteliğinden söz etme, şerhin sulh hukuk mahkemesinden alınacağını belirt.
   - Taksitli ödemede kesin tarihler, IBAN ve gecikme hâlinde muacceliyet + faiz şartı açıkça yazılır.
4. **Kısa Anlaşma Notundan İmzaya Hazır UDF Tutanağa Geçiş:**
   - `6325 sayılı HUAK m. 4` gizlilik kuralı gereği görüşme ses kaydı istemeden, arabulucunun veya taraf vekilinin ilettiği 4-5 satırlık anlaşma özetinden (ör. "kıdem 180.000 TL net, ihbar 42.000 TL net, 2 taksit, fazla mesaiden feragat") tüm anlaşma belgesi yapısını kur.
   - İcra edilebilirlik açısından eksik bırakılmış zorunlu unsur varsa (kesin taksit tarihleri, ödenecek IBAN, ilk taksit gecikirse kalanın muaccel olacağı ve uygulanacak faiz şartı, işe iadede `4857 sayılı Kanun m. 21` uyarınca işe başlatma tarihi ile iki parasal tutar, tarife, KDV ve stopaj makbuz paylaşımı) açıkça uyar ve eksik bilgiyi sor; tarih, IBAN, tutar ya da dosya numarası uydurma. Tüm rakam ve süreleri `sure_hesapla` / `hukuk_hesapla` disipliniyle doğrula.

## Önerilen Sohbet Çıktı Şablonu

Hesaplanan rakamların yanında araç kaynağını belirtebilirsin; tarafların imzalayacağı resmî tutanak kutusunu URL ve araç adı olmadan tut:

> **imzala.net Türk İçtihat ve Mevzuat Arşivi** · Arabuluculuk Süre, Alacak ve Tutanak Çalışması *(Avukat incelemesi için taslaktır)*
> **Dava Şartı Dayanağı:** [Kanun ve Madde : imzala.net Mevzuat] · **Çalışan imzala.net Modları:** [`sure_hesapla` · `hukuk_hesapla` · `veri_getir`]

### 1. Süre ve Alacak / Tarife Hesap Tablosu

| Kalem / Süre | Brüt / Başlangıç | Kesinti / Duran Gün | Net Tutar / Kesin Son Gün | imzala.net Kaynağı |
|---|---|---|---|---|
| [Örn. Kıdem Tazminatı] | [...] | [Damga V.] | **[Net Tutar TL]** `[imzala.net Hesap Motoru]` | `hukuk_hesapla (iscilik)` + Kıdem Tavanı `[imzala.net Resmî Cetvel]` |
| [Örn. Arabuluculuk Ücreti] | [...] | [KDV/Stopaj] | **[Tutar TL]** `[imzala.net Hesap Motoru]` | `Yürürlükteki tarife: hukuk_hesapla (arabuluculuk)` |
| [Örn. Son Dava Açma Günü] | [Tebliğ/Tutanak] | [Duran gün / Tatil] | **[GG/AA/YYYY]** `[imzala.net Süre Motoru]` | `sure_hesapla` |

### 1A. Müzakere Kontrol Özeti
- **Uzlaşılan Kalemler:** [Kalem kalem net/brüt tutar, ödeme tarihi ve varsa taksit planı]
- **Feragat Edilen / Kapsam Dışı Kalemler:** [Açıkça vazgeçilen veya dava şartı kapsamında anlaşma sağlanamayan kalemler]
- **Doğrulanan Geçerlilik Şartları:** [Kalem ve tutarlı ibra kontrolü, IBAN, muacceliyet ve faiz kaydı, yürürlükteki tarife ile KDV/stopaj paylaşımı, işe iadede işe başlatma tarihi ile iki parasal tutar]

### 2. İİK m. 38 Uyumlu Resmî Anlaşma Belgesi Taslağı *(İmza ve UDF İçin Temiz Metin)*
*(Not: Aşağıdaki resmî tutanak metni hiçbir internet adresi (`https://...`), `documentId` ve `imzala.net` adı içermez; doğrudan kullanıma veya UDF dönüşümüne hazırdır.)*

> **ARABULUCULUK ANLAŞMA BELGESİ**
> [Taraflar, konu, kalem kalem net tutarlar, vade/muacceliyet, arabuluculuk ücreti ve imza bloğu...]

**UYAP `.udf` ve Çoklu E-İmza Teslim Notu:** Dosya sistemine erişim olan ortamlarda yalnız bu bölmedeki tamamen markasız ve URL'siz temiz metin aşağıdaki çevrimdışı komutla UYAP `.udf` dosyasına dönüştürülür ve tarafların USB E-İmza (`CAdES`) ile sıralı imzasına hazır teslim edilir:

```bash
python "<bu skill klasörü>/../hukuk-dilekce-yazimi/scripts/md2udf.py" anlasma-tutanagi.md anlasma-tutanagi.udf
```

---
*Kaynak ve Doğrulama: **imzala.net Türk İçtihat ve Mevzuat Arşivi** (Deterministik Hukuk ve Süre Motoru)*
