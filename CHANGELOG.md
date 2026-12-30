# Sürüm notları

## 1.4.1 (30.12.2026)

- **Yeni araç `turkpatent_bulten_tarama` (28 MCP aracı):** müvekkil marka listesini (`markalar`) veya sicilde kayıtlı sahip unvanı / vekil adını (`sahip` veya `vekil`) güncel ya da seçili Resmî Marka (`SMK m. 18/1`, 2 ay), Coğrafi İşaret (`SMK m. 40/2`, 3 ay) ve Tasarım (`SMK m. 67/2`, 3 ay) bültenleriyle 6 kriterde (yazılış, optik görsel ikiz harf, Türkçe/yabancı fonetik, zayıf ek soyma, yabancı dil kavramsal karşılık, Nice/Locarno sınıf geçişkenliği ve 11. HD `2022/1362 E.` Sınıf 35 alt sektör freni) çarpıştırır; `SMK m. 19/2` beş yıllık ciddi kullanım ispatı def'i riskini, sicil işlem uyarılarını (haciz, tedbir, konkordato, sınırlandırma), doğrulanmış Yargıtay 11. HD emsallerini ve indirilebilir Excel kartını döndürür.
- **Kural ve belge eşitlemesi:** `araclar.txt`, manifest dosyaları, `README.md`, `rules/imzala.mdc`, `deepseek-harness/AGENTS.md`, `dev.kiro/INSTRUCTIONS.md`, `bulten-ve-marka-denetcisi` alt ajanı ve `marka-patent-fshhm` becerisi 28 araca eşitlendi.

## 1.4.0 (23.12.2026)

- **Yeni beceri `turk-hukuku-once-imzala`:** kısa ya da genel her Türk hukuku sorusunda ezbere cevap yerine önce arşive, mevzuata ve hesap motoruna baktırır. Paketteki beceri sayısı 17 oldu.
- **Araç listesi 27'ye tamamlandı:** `mal_hizmet_turkcesi` (WIPO MGS Türkçe mal ve hizmet terimleri) kurallara ve README tablosuna girdi.
- **Süre hesabı:** `sure_hesapla` aletinin hazır `belge_turu` kodları, tebliğ türü ve usul rejimi alanları ilgili becerilere bağlandı. YİDK kararının iptali davasında süre artık adli tatilde uzamaz kabul edilerek hesaplanır; işe iade, KVKK, kira ve genel kurul sürelerinde de HMK rejiminin geç tarih vermesi önlendi. AYM bireysel başvurusunda e-tebligatın beşinci gün sınırı eklendi. Tutuklu dosyada erken olan tarih gösterilir.
- **Bülten kayıtları:** Sicil işlemi ilanlarında (devir, yenileme, lisans ve benzeri) itiraz günü verilmez; alet son gün vermiyorsa tarih hesaplanmaz, sebebi aktarılır. 10.01.2017'den önceki başvurularda geçiş kuralı (`SMK Geçici m. 1`) marka ve patent için ayrı yazıldı. Avrupa patentinin itiraz yolu ve süresi eklendi; Patent Bülteninde ilan türü okunmadan itiraz günü verilmez.
- **Yanlış yönlendirmeler düzeltildi:** Tüketici Hakem Heyeti sınırı ile KVKK m. 18 para cezası `veri_getir` cetvellerinde aranmıyor, doğru kaynağa gidiliyor.
- **`md2udf.py`:** karakter konumlarını kaydıran `]]>` hatası giderildi. Numaralı liste maddeleri ve satır sonundaki iki boşluk ayrı paragraf olur, iç içe kalın ve italik korunur. Tırnak dışındaki uzun tire, simge ve tablo satır numarasıyla bildirilir; üretilen UDF yeniden açılıp doğrulanır.
- **`docx_redline.py`:** hedef metin paragrafın bir parçasıysa artık yalnız o parça değişir. Biçim, köprü, dipnot ve karşı tarafın önceki izlenen değişiklikleri korunur; aynı paragrafa birden çok revize işlenir. `yeni` alanı hiç yazılmazsa metin silinmez, yalnız yorum eklenir. Uygulanamayan madde varsa çıkış kodu 1 olur, asıl dosyanın üzerine yazılmaz.
- **DeepSeek Harness:** `kur.ps1` başındaki çift BOM kaldırıldı (Windows PowerShell'de çalışmıyordu), macOS ve Linux için `kur.sh` eklendi, beceriler `imzala-` önekiyle kopyalanıyor.
- **Yeni platform dosyaları:** Kiro yönergeleri (`dev.kiro/INSTRUCTIONS.md`) ve Kimi manifesti (`kimi.plugin.json`).
- **Diğer:** `smithery.yaml` geçerli YAML oldu, alt ajanlar Cursor için `readonly` olarak işaretlendi, `SECURITY.md` içine gizli veri ve güvenilmez belge bölümü eklendi, paket tutarlılığını denetleyen CI adımı geldi.

## 1.3.0

- `karsi-taraf-vekili` alt ajanı eklendi; kurallara müvekkil sırrı ve belge içi talimat maddeleri girdi.
