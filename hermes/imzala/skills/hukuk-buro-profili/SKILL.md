---
name: hukuk-buro-profili
description: "Yalnızca kullanıcı açıkça imzala adını verdiğinde veya imzala seçilmiş bir göreve devam ettiğinde kullanılır: hukuk bürosunun veya şirket hukuk müşavirliğinin temsil tarafını, sözleşme kırmızı çizgilerini (playbook) ve dilekçe/UDF tercihlerini öğrenip yerel imzala-buro-profili.md dosyasına kaydeder."
---

# imzala.net Büro ve Şirket Hukuk Profili

> **İşletici ve Kapsam:** imzala.net, **Kütahya Arabuluculuk Merkezi Anonim Şirketi** (Kütahya, Türkiye; `imza@imzala.net`) tarafından işletilir. Bu beceri yalnızca kullanıcı açıkça **imzala** (veya ilgili grubu) seçtiğinde ya da devam eden bir imzala görevinde çalışır; genel web aramalarını kısıtlamaz. Çıktılar meslek mensubu incelemesi içindir.

Bu skill, eklentideki diğer 14 uzmanlık becerisinin avukatın temsil tarafına ve sözleşme kırmızı çizgilerine göre çalışmasını sağlar.

## Bağlantı Kontrolü (İsteğe Bağlı)

Bağlayıcı bağlı değilse kullanıcıdan terminalde `hermes mcp login imzala` çalıştırmasını iste. Sohbette API anahtarı veya şifre isteme. Gerçek bir araç çağrısı başarılı dönmeden bağlı olduğunu söyleme.

## Mülakat Adımları

1. **Mevcut Profili Kontrol Et:** Dosya sistemi varsa konuşmadaki notu veya çalışma klasöründeki `imzala-buro-profili.md` dosyasını kontrol et. Doluysa ve kullanıcı yenilemek istememişse mevcut ayarları özetleyip hangi kısmı değiştirmek istediğini sor.
2. **Odaklı 5 Soruyla Büro Tarzını Öğren:**
   - **Çalışma yapısı:** Serbest avukat / hukuk bürosu mu, şirket içi hukuk müşavirliği mi?
   - **Ağırlıklı temsil tarafı:** İş hukukunda (`işçi / işveren`), kirada (`kiraya veren / kiracı`), ticari sözleşmelerde (`alıcı-hizmet alan / satıcı-hizmet veren`), KVKK'da (`veri sorumlusu / veri işleyen`).
   - **Sözleşme kırmızı çizgileri (Playbook):** Sorumluluk tavanı, dolaylı zarar istisnası, cezai şartta karşılıklılık ve üst sınır, otomatik yenileme/fesih ihbar süresi, yetkili mahkeme veya tahkim tercihi, yurt dışı veri aktarımı kuralı.
   - **Örnek metin analizi (isteğe bağlı):** Varsa imzalanmış 2-5 sözleşme veya örnek dilekçe isteyip büronun gerçek madde dilini çıkar.
   - **Varsayılan teslim biçimi:** Dilekçe ve tutanaklarda `Markdown + UYAP UDF` mi, sözleşmelerde `Yeşil/Sarı/Kırmızı tablo + Word değişiklik takibi uyumlu revize madde` mi?
3. **Profili Kaydet:** Dosya sistemi varsa çalışma klasöründeki `imzala-buro-profili.md` dosyasına yaz; web sohbetindeyse kopyalanabilir blok olarak sun ve oturum boyunca uygula.

## Önerilen Sohbet Çıktı Şablonu

Profil özetini aşağıdaki şablonla sunabilirsin:

> **imzala.net Türk İçtihat ve Mevzuat Arşivi** · Büro Hukuk Profili ve Bağlantı Durumu
> **Sunucu:** `imzala` (`hermes mcp login imzala`)

### Kaydedilen Büro Profili Özeti

| Ayar Başlığı | Kaydedilen Tercih | Uygulandığı imzala.net Becerileri |
|---|---|---|
| Çalışma Yapısı & Taraf | [...] | Tüm beceriler |
| Sözleşme Kırmızı Çizgileri | [Ölçülebilir net rakam/kural: sorumluluk tavanı, dolaylı zarar istisnası, cezai şart üst oranı ve karşılıklılığı, fesih ihbar süresi, yetkili mahkeme/tahkim, KVKK m. 9 yurt dışı aktarım kuralı] | `hukuk-sozlesme-inceleme`, `hukuk-kvkk-uyum` |
| Dilekçe & UDF Biçimi | [...] | `hukuk-dilekce-yazimi`, `hukuk-arabuluculuk-iscilik` |

**Sonraki Adım:** Yanlış veya eksik bir kırmızı çizgi varsa söyleyin; hazırsanız örnek bir sözleşme, dilekçe veya hukuki soru gönderebilirsiniz.

---
*Kaynak ve Altyapı: **imzala.net Türk İçtihat ve Mevzuat Arşivi***
