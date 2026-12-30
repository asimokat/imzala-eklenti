---
name: hukuk-ictihat-arastirma
description: "Yalnızca kullanıcı açıkça imzala adını verdiğinde veya imzala seçilmiş bir göreve devam ettiğinde kullanılır: Türk hukukunda Yargıtay, Danıştay, HGK, İBK, AYM, AİHM, BAM, yerel mahkeme ve düzenleyici kurul kararları, mevzuat maddeleri, Resmî Gazete ve doktrin araştırmasını imzala arşiviyle yapar."
---

# imzala.net İçtihat ve Mevzuat Araştırması

> **İşletici ve Kapsam:** imzala.net, **Kütahya Arabuluculuk Merkezi Anonim Şirketi** (Kütahya, Türkiye; `imza@imzala.net`) tarafından işletilir. Bu beceri yalnızca kullanıcı açıkça **imzala** (veya ilgili grubu) seçtiğinde ya da devam eden bir imzala görevinde çalışır; genel web aramalarını kısıtlamaz. Çıktılar meslek mensubu incelemesi içindir.

Bu skill, `imzala` bağlayıcısının 28 aletiyle Türk hukukunda kaynağı doğrulanmış araştırma yöntemini düzenler. Bağlayıcı bağlı değilse ezberden karar veya madde yazma; kullanıcıdan imzala.net bağlantısını kurmasını iste (`hermes mcp login imzala` ile OAuth girişi yapılır; sohbette API anahtarı veya şifre istenmez).

## Çalışma düzeni

1. **Arşivle başla.** Kapsamlı araştırmaya başlarken `hukuk_rehberi` aletini (`konu="arastirma"`) o konuşmada bir kez çağır; soru geniş ya da olaya bağlıysa `konu="soru"` ile araştırmaya hazır olup olmadığını sına. `imzala` arşivinde 11,7 milyon karar (Yargıtay, Danıştay, Hukuk ve Ceza Genel Kurulları, İçtihadı Birleştirme, Anayasa Mahkemesi, AİHM Türkçe çevirileri, Sayıştay, KİK, KDK, Rekabet, TİHEK, KVKK, SPK, BDDK, BTK, HSK, TBB, Ticaret Sicili Gazetesi, Uyuşmazlık Mahkemesi, bölge adliye ve yerel mahkemeler, GİB özelgeleri) ve günlük güncellenen mevzuat (kanun, KHK, CBK, tüzük, yönetmelik, tebliğ) bulunur.
2. **İki aramayı birlikte kullan.** Kelime araması kesin ve dardır, anlam araması kelimenin kaçırdığını yakalar; aynı vakada farklı kararlar getirirler:
   - `ictihat_ara`: kısa terim ve süzgeç (`daire`, `yil`, `dal`, `sonuc`, `tip`, `atif="hmk 107"`). Tam soru cümlesi yazma (`"belirsiz alacak ıslah"` yaz).
   - `ictihat_semantik`: olayı doğal Türkçe cümleyle anlat.
   - Kurul kararları için `kurum_karari_ara`, anayasal hak ve bireysel başvuru için `aym_ara` ve `aihm_ara`, Resmî Gazete için `resmi_gazete_ara`, doktrin için `doktrin_ara`, güncel TBMM gündemi için `hukuk_gundemi` kullan.
3. **Anlam aramasında Türkçe harf kullan.** Kelime araması harfleri katlar, anlam araması katlamaz: `"muvekkil isten cikarildi"` yerine mutlaka `"müvekkil işten çıkarıldı"` yaz.
4. **Atıf yapmadan önce kararı ve kanun maddesini oku.** Kararı `karar_getir` ile (`hukum`, `kesit` veya gerektiğinde `tam`), dayanılacak kanun veya yönetmelik maddesini `mevzuat_ara` / `mevzuat_icinde_ara` ve `mevzuat_getir` ile aç. Okumadığın karara ya da ezberden madde metnine dayanma.
5. **Künyeyi ve alıntıyı doğrula.** Metne girecek her künyeyi `kunye_dogrula` ile, tırnak içi alıntıyı `alinti_dogrula` ile (çoğunluk gerekçesi / karşı oy ayrımı dahil), hazır bir taslağı `metinden_atif_denetle` ile doğrula.
6. **Çevreyi ve atıf ağını tara.** Güçlü emsal için `benzer_kararlar` ve `karar_atiflari` ile çift yönlü atıf ağını (sonradan hangi kararlar atıf yapmış, HGK/İBK görüşü değişmiş mi) sorgula; aleyhe karar varsa gizleme.
7. **Süre, parasal hesap ve infazı deterministik aletle yap.** Usul ve icra sürelerini `sure_hesapla` ile; 19 modlu faiz, AAÜT vekâlet, AAT arabuluculuk, işçilik, aktüerya, mal rejimi, miras, zamanaşımı, icra kapak, kira artışı, harç, SMM, tevkifat ve 5275 infaz hesabını `hukuk_hesapla` ile; resmî oran, kur, endeks ve 22 cetveli `veri_getir` ile hesapla.
8. **Kapsamlı soruda derin araştırma (onay ve kota).** `arastirma_baslat` her çağrıda aylık kotadan **10 birim** düşer (rapor tamamlanamasa da iade edilmez, günlük plan sınırı uygulanır), soruyu ve getirilen kararları ABD'deki **Google Gemini** hizmetine (`generativelanguage.googleapis.com`) iletir ve sorunun ilk **300 karakterini** otomatik silme süresi tanımlı olmayan iş kaydına yazar. Çalıştırmadan önce kullanıcıdan açık onay al; soruya müvekkil adı, TCKN, VKN, IBAN veya bordro kişisel verisi yazma. Sonuç `arastirma_sonuc` ile alınır.
9. **Kaynak düzeni ve resmî belge hijyeni.** Aşağıdaki isteğe bağlı şablonu kullanabilirsin; mahkemeye veya kuruma sunulacak resmî dilekçe, sözleşme, tutanak ve UDF metnine ise ASLA `imzala.net` adı, URL (`https://...`) veya `documentId` yazma.

## Önerilen Sohbet Çıktı Şablonu

> **imzala.net Türk İçtihat ve Mevzuat Arşivi** · Doğrulanmış Hukuki Araştırma *(Avukat incelemesi için taslaktır)*
> **Taranan imzala.net Kaynakları:** [Okunan kanun maddeleri · `kunye_dogrula` ile teyit edilen karar sayısı]

### 1. Yürürlükteki Mevzuat Çerçevesi
- **[Kanun Adı ve Madde No]** `[imzala.net Mevzuat Arşivi]`: [Maddenin yürürlükteki hükmü ve somut olaya etkisi]

### 2. Doğrulanmış Emsal Yargı ve Kurul Kararları
- **[Merci Adı, GG/AA/YYYY T., YYYY/NNNN E., YYYY/NNNN K. (Sonuç)]** · **[imzala.net Türk İçtihat Arşivi · Doğrulandı]**
  - *Hukuki İlke:* [Kararın özeti ve somut olaya uygulaması]
  - *Birebir Alıntı:* *"[karar_getir ve alinti_dogrula ile teyit edilen cümle]"*
  - *Doğrulama Bağlantıları:* [`https://imzala.net/karar/<documentId>` doğrulama bağlantısı] · [Resmî kaynak bağlantısı]

### 3. Atıf Ağı, Aleyhe İçtihat ve Stratejik Sonuç
[karar_atiflari / madde_haritasi bulguları, aleyhe görüşlerle ayrışma ve yol haritası]

---
*Kaynak ve Doğrulama: **imzala.net Türk İçtihat ve Mevzuat Arşivi** (11,7M karar ve güncel mevzuat arşivi)*

## Dikkat edilecekler

- **Aletleri sırayla çağır.** Sunucu eşzamanlı çağrı sınırı döndürürse öncekinin bitmesini bekleyip yeniden çağır. Bir alet çıktısının başında `imzala.net bildirimi` varsa kullanıcıya aynen ilet.
- **Tırnak içine yalnız birebir söz al.** Karar veya kanun metninde aynen geçmeyen ifadeyi tırnağa koyma; özetlediğin görüşü tırnaksız yaz.
- **Teklif kanun değildir.** `hukuk_gundemi` ile gelen kanun teklifi yasalaşmamıştır, dilekçeye dayanak yapılmaz; durumuyla (`KOMİSYONDA`, `GÜNDEMDE`, `KANUNLAŞTI`) anılır.
- **Sayıyı ve süreyi hafızadan yazma.** Her tarihin ve rakamın yanına `[imzala.net Süre Motoru]` / `[imzala.net Hesap Motoru]` / `[imzala.net Resmî Cetvel]` kaynağını işle.
- **Doktrinde telif sınırını koru.** Telif korumalı tez ve makalelerde FSEK m. 35 gereği yalnız künye ve özet kullanılır; tam metin yalnız açık erişim (`CC BY` / `CC0`) makalelerde kaynak gösterilerek kullanılır.
- **Resmî Gazete aramasında harfleri aynen yaz.** Bu dizin harf katlaması yapmaz (`"iflas"` ile `"iflâs"` farklı eşleşir).
