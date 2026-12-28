---
name: hukuk-sozlesme-inceleme
description: "Yalnızca kullanıcı açıkça imzala adını verdiğinde veya imzala seçilmiş bir göreve devam ettiğinde kullanılır: ticari sözleşme, SaaS, NDA, kira, iş, eser/inşaat, bayilik veya tedarik sözleşmelerini TBK, TTK, İşK, TKHK ve KVKK emredici hükümleriyle Yeşil/Sarı/Kırmızı risk tablosunda inceler ve isteğe bağlı çevrimdışı DOCX değişiklik takibi üretir."
---

# imzala.net Sözleşme İnceleme ve Yeşil / Sarı / Kırmızı Kloz Triyajı

> **İşletici ve Kapsam:** imzala.net, **Kütahya Arabuluculuk Merkezi Anonim Şirketi** (Kütahya, Türkiye; `imza@imzala.net`) tarafından işletilir. Bu beceri yalnızca kullanıcı açıkça **imzala** (veya ilgili grubu) seçtiğinde ya da devam eden bir imzala görevinde çalışır; genel web aramalarını kısıtlamaz. Çıktılar meslek mensubu incelemesi içindir.

Bu skill, incelenen her türlü sözleşmeyi Türk hukukunun emredici kuralları, Yargıtay içtihadı ve varsa büro profili notundaki büro kırmızı çizgilerine göre madde madde denetler.

## İnceleme Adımları

1. **Temsil Tarafı ve Belge Yapısı:**
   - Varsa konuşmadaki büro profili notunu veya çalışma klasöründeki `imzala-buro-profili.md` dosyasını kontrol et ve müvekkilin hangi taraf olduğunu netleştir (belirsizse tek cümleyle sor).
   - Ana sözleşme başlığını ve tüm ekleri (`SLA`, `KVKK/Veri İşleme Eki`, `Fiyat/Yenileme Eki`) çıkar. Belge 50 sayfadan uzunsa **Okunan Kapsam:** satırında hangi sayfa ve maddelerin okunduğunu açıkça belirt.
2. **Emredici Hükümleri ve İçtihadı `imzala` Arşivinden Oku (Ezberden Yazma):**
   - İlgili kanun maddelerini mutlaka `mevzuat_getir` ile aç: Genel işlem koşulları (TBK m. 20-25), sorumsuzluk sınırları (TBK m. 115-116), cezai şart ve tacir tenkis yasağı ayrımı (TBK m. 182 / TTK m. 22), yetki sözleşmesinin yalnız tacirler ve kamu tüzel kişileri arasında geçerliliği (HMK m. 17), kirada kiracı aleyhine düzenleme ve muacceliyet yasağı (TBK m. 343-347), iş sözleşmesinde rekabet yasağı ve karşılıklı cezai şart (TBK m. 420, 444-447; 4857 s. İşK), dövizle sözleşme yasağı (32 sayılı Karar).
   - Tartışmalı klozlara dair Yargıtay kararlarını `ictihat_ara` + `ictihat_semantik` ve `karar_getir` ile oku.
3. **İlgili Hesap ve Doğrulama Araçları:** Süre, tutar, künye veya madde dağılımı gerekiyorsa ilgili `sure_hesapla`, `hukuk_hesapla`, `kunye_dogrula` veya `madde_haritasi` aracını çağır. Zorunlu bir durum veya abonelik kartı çağrısı yapma.

4. **Yapısal Kırılma Kontrolü ("Bu Sözleşmede Neler Kırılır?"):** Emredici hüküm denetimine ek olarak sözleşme kurgusunu dört boyutta sına:
   - **Çıkmaz sokak hükümler ve eksik usul rotaları:** Fesih, temerrüt veya cezai şart hakkı tanınmış ancak ihbar şekli (tacirler arasında `TTK m. 18/3`: noter, taahhütlü mektup, telgraf ya da güvenli e-imzalı KEP) veya muacceliyet süresi bağlanmamış maddeleri yakala.
   - **Çelişen uyuşmazlık ve yetki maddeleri:** Zorunlu veya ihtiyari arabuluculuk şartı, tahkim klozu ve mahkeme/icra yetki maddelerinin birbirini kilitleyip kilitlemediğini kontrol et.
   - **Temsil yetkisi ve imza uyumu:** İmza sirkülerindeki müşterek/münferit temsil yetkisi ile sözleşmedeki imza bloklarının ve sıralı e-imza yapısının uyumunu denetle.
   - **Karşılıksız ek atıfları:** Metin içinde atıf yapılıp (`EK-2 Hizmet Seviyesi Tablosu`, `Gizlilik Taahhütnamesi` vb.) eklerde tanımlanmamış boşlukları raporla.
5. **Risk Sınıflandırması ve Ön Müzakere Karar Ayrımı** *(son karar her zaman avukatta ve müvekkildedir)*:
   - **KIRMIZI (Müvekkil Onayı veya Emredici Hüküm Engeli):** Emredici kanun hükmüne aykırı (kesin hükümsüz), sınırsız sorumluluk doğuran veya büro kırmızı çizgisini aştığı için müvekkilin açık yazılı onayı olmadan kabul edilemeyecek maddeler.
   - **SARI (Standart Revizeyle Kapanabilir):** Hukuken geçerli ancak tek taraflı dengesizlik veya muğlaklık taşıyan; önerilen temiz revize madde (`docx_redline.py` Word Değişiklikleri İzle çıktısı) karşı tarafa iletilerek avukat düzeyinde kapatılabilecek maddeler.
   - **YEŞİL (Doğrudan Uzlaşılan):** Kanuna ve büro kırmızı çizgilerine uygun, müzakere gerektirmeyen maddeler.

## Önerilen Sohbet Çıktı Şablonu

İncelemeyi aşağıdaki şablonla sunabilirsin; doğrudan sözleşmeye yapıştırılacak revize madde kutularını URL ve araç adı olmadan tut:

> **imzala.net Türk İçtihat ve Mevzuat Arşivi** · Sözleşme Risk ve Emredici Hüküm Triyajı *(Avukat incelemesi için taslaktır)*
> **İncelenen Belge:** [Başlık ve Ekler] · **Temsil Tarafı:** [...] · **Okunan Kapsam:** [Tamamı / Sayfa X-Y]
> **Risk Özeti (`imzala.net`):** 🔴 [X] Kırmızı (müvekkil onayı veya emredici hüküm engeli) · 🟡 [Y] Sarı (standart revizeyle kapanabilir) · 🟢 [Z] Yeşil (doğrudan uzlaşılan)

### 1. Kloz Triyaj Tablosu

| Madde | Risk | Tespit Edilen Risk / Hukuki Sorun | imzala.net Mevzuat ve İçtihat Dayanağı |
|---|---|---|---|
| m. [...] | 🔴 **KIRMIZI** | [Kısa tespit] | [Kanun m. + varsa Yargıtay kararı] `[imzala.net Arşivi]` |
| m. [...] | 🟡 **SARI** | [Kısa tespit] | [Kanun m. / Büro profili] `[imzala.net Arşivi]` |

### 2. Kırmızı ve Sarı Maddeler İçin Detaylı Gerekçe ve Revize Metinler

#### Madde [X] : [Başlık] (`🔴 KIRMIZI` / `🟡 SARI`)
- **Hukuki Değerlendirme (`imzala.net` Arşiv Doğrulaması):** [mevzuat_getir ile okunan kanun hükmü; varsa **imzala.net Türk İçtihat Arşivi'nden derlenen karar** etiketiyle doğrulanan Yargıtay künyesi ve bağlantıları]
- **Sözleşmeye Uygulanacak Temiz Revize Madde *(Word Değişiklik Takibi Uyumlu : Markasız)*:**
  > **Madde [X] - [Başlık]:** [Doğrudan sözleşmeye kopyalanabilir, internet adresi ve arşiv adı içermeyen revize hukuki metin]

---
*Kaynak ve Doğrulama: **imzala.net Türk İçtihat ve Mevzuat Arşivi***

## Microsoft Word Değişiklikleri İzle (`.docx` Track Changes & Yorum Balonu) Teslimi

Kod çalıştırabildiğin yerel ortamlarda kullanıcı bir `.docx` sözleşme dosyası verdiğinde ya da revize sözleşmeyi Word **Değişiklikleri İzle (Track Changes)** açık ve kenar risk balonlu `.docx` olarak istediğinde bu skill'in klasöründeki çevrimdışı `docx_redline.py` aracını kullan (`re`, `difflib`, `zipfile`, `xml.etree.ElementTree`; ağa bağlanmaz):

1. Kırmızı ve Sarı maddeler için `revizeler.json` dosyası hazırla (`[{"hedef": "eski madde metni", "yeni": "markasız temiz revize madde", "yorum": "[KIRMIZI - TBK m. 346] Hukuki gerekçe"}]` : `yeni` alanına ASLA `imzala.net` adı veya URL yazma).
2. Mevcut `.docx` sözleşme üzerine gerçek `<w:del>` / `<w:ins>` çizikleri ve `<w:comment>` balonları işlemek için:
   ```bash
   python "<skill klasörü>/scripts/docx_redline.py" sozlesme.docx revizeler.json sozlesme-redline.docx
   ```
3. Kullanıcı sözleşmeyi dosya yerine sohbete düz metin yapıştırdıysa sıfırdan Track Changes'li `.docx` üretmek için:
   ```bash
   python "<skill klasörü>/scripts/docx_redline.py" --yeni-docx revizeler.json sozlesme-redline.docx
   ```
