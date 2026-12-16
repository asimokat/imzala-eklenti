---
name: buro-profili
description: "Hukuk bürosunun veya şirket hukuk müşavirliğinin çalışma tarafını, sözleşme kırmızı çizgilerini (playbook), risk eşiğini ve dilekçe/UDF teslim tercihlerini öğrenip imzala büro profili olarak kaydeder. İlk kurulumda, bağlantı testinde veya 'büro profilini ayarla', 'kırmızı çizgilerimizi kaydet', 'eklentiyi yapılandır' dendiğinde çalıştırılır."
---

# imzala Büro ve Şirket Hukuk Profili (`/imzala:buro-profili`)

Bu skill, eklentideki diğer 7 uzmanlık becerisinin avukatın temsil tarafına ve sözleşme kırmızı çizgilerine göre çalışmasını sağlar.

## Zorunlu İlk Adım: Bağlayıcı ve Görsel Hesap Kartı Kontrolü

Mülakata başlarken (veya `--baglanti-kontrol` çağrıldığında) **ilk iş olarak** kotasız `abonelik_karti` aletini çağır:
- Bu çağrı hem `imzala` bağlayıcısının gerçekten aktif olduğunu doğrular hem de sohbette görsel **imzala hesap kartını** açar.
- Gerçek bir alet çağrısı başarılı dönmeden yalnızca yapılandırma dosyasına bakarak `✓ Bağlı` yazma. Bağlı değilse kullanıcıya eklentinin **Connectors** sekmesinden e-posta ve 6 haneli doğrulama koduyla bağlanma adımını göster.

## Mülakat Adımları

1. **Mevcut Profili Kontrol Et:** Dosya sistemi varsa `~/.claude/plugins/config/imzala/buro-profili.md` dosyasını oku. Doluysa ve `--yenile` verilmemişse mevcut ayarları özetleyip hangi kısmı değiştirmek istediğini sor.
2. **Odaklı 5 Soruyla Büro Tarzını Öğren:**
   - **Çalışma yapısı:** Serbest avukat / hukuk bürosu mu, şirket içi hukuk müşavirliği mi?
   - **Ağırlıklı temsil tarafı:** İş hukukunda (`işçi / işveren`), kirada (`kiraya veren / kiracı`), ticari sözleşmelerde (`alıcı-hizmet alan / satıcı-hizmet veren`), KVKK'da (`veri sorumlusu / veri işleyen`).
   - **Sözleşme kırmızı çizgileri (Playbook):** Sorumluluk tavanı, dolaylı zarar istisnası, cezai şartta karşılıklılık ve üst sınır, otomatik yenileme/fesih ihbar süresi, yetkili mahkeme veya tahkim tercihi, yurt dışı veri aktarımı kuralı.
   - **Örnek metin analizi (isteğe bağlı):** Varsa imzalanmış 2-5 sözleşme veya örnek dilekçe isteyip büronun gerçek madde dilini çıkar.
   - **Varsayılan teslim biçimi:** Dilekçe ve tutanaklarda `Markdown + UYAP .udf` mi, sözleşmelerde `Yeşil/Sarı/Kırmızı tablo + Word değişiklik takibi uyumlu revize madde` mi?
3. **Profili Kaydet:** Dosya sistemi varsa `~/.claude/plugins/config/imzala/buro-profili.md` yoluna yaz; web sohbetindeyse kopyalanabilir blok olarak sun ve oturum boyunca uygula.

## Zorunlu Sohbet Çıktı Şablonu

Her yanıtı eksiksiz olarak aşağıdaki şablonla sun (üst başlık ve alt mühür atlanamaz):

```markdown
> **imzala Türk İçtihat ve Mevzuat Arşivi** · Büro Hukuk Profili ve Bağlantı Durumu
> **imzala Bağlayıcı Durumu:** [✓ Aktif — abonelik_karti ile doğrulandı | ⚪ Bağlantı bekleniyor]

### Kaydedilen Büro Profili Özeti

| Ayar Başlığı | Kaydedilen Tercih | Uygulandığı imzala Becerileri |
|---|---|---|
| Çalışma Yapısı & Taraf | [...] | Tüm beceriler |
| Sözleşme Kırmızı Çizgileri | [...] | `/imzala:sozlesme-inceleme`, `/imzala:kvkk-uyum` |
| Dilekçe & UDF Biçimi | [...] | `/imzala:dilekce-yazimi`, `/imzala:arabuluculuk-iscilik` |

**Sonraki Adım:** Yanlış veya eksik bir kırmızı çizgi varsa söyleyin; hazırsanız örnek bir sözleşme, dilekçe veya hukuki soru gönderebilirsiniz.

---
*Kaynak ve Altyapı: **imzala Türk İçtihat ve Mevzuat Arşivi***
```
