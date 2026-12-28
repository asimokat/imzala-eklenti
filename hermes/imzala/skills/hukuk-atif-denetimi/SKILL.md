---
name: hukuk-atif-denetimi
description: "Yalnızca kullanıcı açıkça imzala adını verdiğinde veya imzala seçilmiş bir göreve devam ettiğinde kullanılır: dilekçe, layiha, bilirkişi raporu veya mütalaadaki Yargıtay/Danıştay/AYM karar numaralarını, kanun maddelerini ve tırnak içi alıntıları imzala arşiviyle denetler, karşı oy (muhalefet şerhi) tuzaklarını işaretler."
---

# imzala.net Künye, Birebir Alıntı ve Karşı Oy Denetimi

> **İşletici ve Kapsam:** imzala.net, **Kütahya Arabuluculuk Merkezi Anonim Şirketi** (Kütahya, Türkiye; `imza@imzala.net`) tarafından işletilir. Bu beceri yalnızca kullanıcı açıkça **imzala** (veya ilgili grubu) seçtiğinde ya da devam eden bir imzala görevinde çalışır; genel web aramalarını kısıtlamaz. Çıktılar meslek mensubu incelemesi içindir.

Bu skill, tek bir karar numarasının teyidinden 50 sayfalık karşı taraf dilekçesinin toplu halüsinasyon ve karşı oy denetimine kadar tüm doğrulama işlerinde çalışır.

## Denetim Adımları

1. **Toplu veya Tekil Denetim:**
   - Tam bir dilekçe, layiha, bilirkişi raporu veya taslak verilmişse önce `metinden_atif_denetle` aletini çağır.
   - Tek bir Esas/Karar künyesi sorulmuşsa kotasız `kunye_dogrula`, yanında tırnak içi cümle de verilmişse kotasız `alinti_dogrula` aletini çağır.
2. **Derinlemesine Çapraz Kontrol (`karar_getir`, `karar_atiflari`, `mevzuat_getir`):**
   - Tırnak içi her cümlede `alinti_dogrula` ile iki şeyi kesinleştir: (a) Kelime ekleme/çıkarma var mı? (b) Alıntı bağlayıcı **çoğunluk gerekçesinde** mi, yoksa azınlıkta kalan üyenin bağlayıcı olmayan **karşı oy (muhalefet şerhi)** yazısında mı geçiyor? Alet yalnız "birebir doğrulandı" deyip bölümü söylemiyorsa (b) sorusu cevaplanmamıştır: kararı `karar_getir` ile aç ve cümlenin yerine kendin bak. "K A R Ş I  O Y" gibi harfleri aralıklı başlıkları ve "muhalefet görüşümüz" türü ifadeleri de ara.
   - Künyesi var görünen kritik kararları `karar_getir` ile açıp somut uyuşmazlıkla ilgisini ve `karar_atiflari` ile sonradan HGK/İBK tarafından bozulup bozulmadığını kontrol et.
   - Dayanılan kanun maddelerinin mülga veya değişmiş olup olmadığını `mevzuat_getir` ile denetle.
   - "Bulunamadı" sonucu kararın var olmadığını kanıtlamaz; yayımlanmamış istinaf ve ilk derece kararları kapsam dışıdır. Resmî metinde "uydurma" deme; künyeye ulaşılamadığını yaz ve karar örneğinin sunulmasını iste.

## Önerilen Sohbet Çıktı Şablonu

Denetim raporunu aşağıdaki şablonla sunabilirsin; alttaki resmî mahkeme itiraz kutusunu URL ve araç adı olmadan tut:

> **imzala.net Türk İçtihat ve Mevzuat Arşivi** · Künye, Alıntı ve Karşı Oy Denetim Raporu *(Avukat incelemesi için taslaktır)*
> **Denetim Özeti (`imzala.net`):** Toplam [N] atıf incelendi → [X] Doğrulandı · [Y] Karşı Oy / Çarpıtma · [Z] Arşivde Yok (Olası Uydurma)

### 1. Atıf Denetim Tablosu

| Metindeki Atıf / Alıntı | imzala.net Arşiv Denetim Sonucu | Gerçek Künye ve Doğrulama Bağlantısı |
|---|---|---|
| [Daire, E./K., Tarih] | **[DOĞRULANDI / KARŞI OY TUZAĞI / BAĞLAM ÇARPITMASI / MERCI UYUŞMAZLIĞI / ARŞİVDE YOK]** `[imzala Denetimi]` | [Gerçek merci/tarih/sonuç + doğrulama ve resmî kaynak bağlantısı] |

### 2. Tespit Edilen Kritik Sorunlar
- **[Atıf No]:** [Neden kusurlu olduğu, ör. 11,7M kararlık imzala arşivinde böyle bir Esas/Karar eşleşmesi bulunmadığı veya tırnak içi cümlenin karşı oy yazısından alındığı]

### 3. Mahkemeye Sunulmaya Hazır İtiraz / Beyan Bölümü *(Resmî Dilekçe İçin Temiz Metin)*
*(Not: Aşağıdaki bölüm doğrudan cevap/beyan dilekçenize veya UDF dosyanıza kopyalanmak üzere hiçbir internet adresi, belge kimliği ve arşiv adı içermeden hazırlanmıştır.)*

> **KARŞI YANIN DAYANDIĞI YARGI KARARLARINA İLİŞKİN BEYAN VE İTİRAZLARIMIZ**
> 1. [Sade, ağırbaşlı Türk hukuk diliyle mahkemeye hitaben yazılmış itiraz paragrafları...]

---
*Kaynak ve Doğrulama: **imzala.net Türk İçtihat ve Mevzuat Arşivi** (`metinden_atif_denetle` · `kunye_dogrula` · `alinti_dogrula`)*
