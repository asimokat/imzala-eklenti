# imzala.net: Turkish Legal, Tax & Accounting Plugin for Hermes

**Operator:** **Kütahya Arabuluculuk Merkezi Anonim Şirketi** (K.Arabuluculuk Merkezi A.Ş., MERSİS `0607075366400001`, Kütahya Trade Registry `12492`, Alipaşa Mah. Camidibi Sk. Merkez Apartmanı No: 8/8 Merkez/Kütahya, Türkiye; `imza@imzala.net`).

This unified Agent Plugins v1 package combines the **imzala.net** Turkish legal research listing and the **imzala Mali Müşavir** Turkish tax & accounting listing into a single Hermes catalog entry with **two separate skill groups** and **two separate hosted MCP servers** (22 skills total):

1. **Legal group (`hukuk-*`, 15 skills):** connects to `https://mcp.imzala.net/mcp` (server name `imzala`) for Turkish case law (11.7M decisions), legislation, Official Gazette, regulatory boards, deadlines, legal calculations, contract triage, KVKK, corporate/M&A, and pleading/UDF workflows.
2. **Tax & accounting group (`musavir-*`, 6 skills):** connects to `https://mcp.imzala.net/musavir/mcp` (server name `imzala-musavir`) for SMMM/YMM/auditor workflows: GİB tax rulings (18,000+ özelge), Council of State tax case law, VAT withholding, 191-391 and 120-320 reconciliation, trial balance anomalies, GİB tax calendar, payroll/SSI incentives, and tax portal guides.
3. **Shared onboarding (`get-started`, 1 skill):** introduces both groups, Hermes sign-in, and disclosures.

Every skill is scoped to requests where the user **explicitly names `imzala` (or `imzala Mali Müşavir`) or continues a task where they already chose it**. There is no blanket Turkish-law routing rule, no web-search restriction, no mandatory branding/account-card call, and no prompt asking for API keys in chat.

## Install & Sign In (Hermes 1.0.0+)

Sign in to whichever line(s) you use with standard Hermes OAuth 2.1 + PKCE (`S256`, dynamic client registration):

```bash
hermes mcp login imzala
hermes mcp login imzala-musavir
```

You can enable or disable either group independently:

```bash
hermes mcp enable imzala
hermes mcp disable imzala-musavir
```

**Older Hermes (< 1.0.0):** Portable `mcp.json` servers are only merged into `hermes mcp login` starting in Hermes `1.0.0`. On earlier releases, add `mcp_servers.imzala` (`url: https://mcp.imzala.net/mcp`, `auth: oauth`, `trust: untrusted`) and/or `mcp_servers.imzala-musavir` (`url: https://mcp.imzala.net/musavir/mcp`, `auth: oauth`, `trust: untrusted`) to `config.yaml`, then run `hermes mcp login`.

**Paid service & trial:** New accounts start with a 14-day free trial (30 days on the CPA track). Verification tools (`kunye_dogrula`, `alinti_dogrula`, `metinden_atif_denetle`, `arastirma_sonuc`, `hukuk_rehberi`) do not consume monthly quota. Plans: [imzala.net/yapay-zeka](https://imzala.net/yapay-zeka) and [musavir.imzala.net/yapay-zeka](https://musavir.imzala.net/yapay-zeka).

## Disclosures (Data, Payroll, Quota, Gemini, Retention & Runtime Tools)

- **Hosted MCP, zero local server:** Both servers are remote Streamable HTTP endpoints over TLS (`mcp.imzala.net`). `mcp.json` contains only `type` and `url` per server (no `extensions` block). Both servers are marked `trust: "untrusted"` in `plugin.json` (`extensions.com.nousresearch.hermes.servers`), so Hermes prompts for approval before non-read-only calls (`arastirma_baslat`).
- **Client & payroll data sent to imzala.net:** Every tool call transmits its arguments to `mcp.imzala.net`. Legal/CPA workflows may send excerpts of contracts, petitions, invoices, trial balances, tax notices, or payroll figures (gross wage, SSI inputs). Skills instruct the model to omit real names, TCKN, VKN, IBAN, and employee identifiers, but instructions are not a technical filter; text entered in Hermes also goes to your chosen model provider.
- **Offline local scripts (stdlib only):** `skills/hukuk-dilekce-yazimi/scripts/md2udf.py`, `skills/hukuk-sozlesme-inceleme/scripts/docx_redline.py`, and `skills/musavir-ozelge-denetim-izaha-davet/scripts/md2udf.py` use Python's standard library only and make no network calls.
- **Deep research (`arastirma_baslat`) quota, Gemini & 300-character record:**
  - Not read-only (`readOnlyHint: false`): starts an asynchronous research job and deducts **10 units** of monthly quota per call (even if the job does not complete). Daily plan caps apply (trial/starter: 3/day, lawyer: 5/day, pro: 10/day, office: 20/day, free/showcase: 0/day).
  - Sends the research question and retrieved archive decisions to **Google Gemini** (`generativelanguage.googleapis.com`, operated by US-based Google LLC) as sub-processor.
  - Records the **first 300 characters** of the question and returned citations in the job record. **No automatic deletion schedule** is currently defined for the deep-research job record or service logs; you may request deletion at `imza@imzala.net` (KVKK Art. 11).
  - In-memory buffers (report 30 min, question 2 hr) are not written to disk.
- **Usage log & billing retention:** Search query text is not recorded in usage logs. Usage logs (account hash, tool name, duration, response size, short error/limit snippet) are purged after **90 days**. Paid-period daily quota counters and billing/cancellation/refund records are kept for **3 years** (Distance Contracts Regulation Art. 20). See [SECURITY.md](SECURITY.md) for full retention periods.
- **Runtime tool set:** Both servers expose 28 tools (27 read-only, plus `arastirma_baslat`) at runtime; the tool schemas and server behavior are served remotely and are not covered by the pinned Git commit SHA.
- **Professional notice:** Outputs are sourced reference material for review by a licensed lawyer or CPA (Law No. 3568). Not legal advice, not tax advice, and not a substitute for accounting software.

## Skill Groups (22 Skills)

- **Shared (1):** `get-started`
- **Legal (`hukuk-*`, 15 skills, `imzala` server):** `hukuk-aile-ve-miras`, `hukuk-arabuluculuk-iscilik`, `hukuk-atif-denetimi`, `hukuk-buro-profili`, `hukuk-ceza-ve-infaz`, `hukuk-dilekce-yazimi`, `hukuk-icra-ve-iflas`, `hukuk-ictihat-arastirma`, `hukuk-idare-ve-vergi-davasi`, `hukuk-kvkk-uyum`, `hukuk-marka-patent-fshhm`, `hukuk-sirketler-ve-birlesme`, `hukuk-sozlesme-inceleme`, `hukuk-sure-ve-hesaplama`, `hukuk-tuketici-ve-sigorta`
- **Tax & Accounting (`musavir-*`, 6 skills, `imzala-musavir` server):** `musavir-bordro-sgk-tesvik`, `musavir-fis-fatura-mutabakat-anomali`, `musavir-ozelge-denetim-izaha-davet`, `musavir-portal-ve-e-donusum-akislari`, `musavir-vergi-mevzuati-ve-resmi-gazete-takibi`, `musavir-vergi-takvimi-nakit-akisi`

## Remote Tools (28 Tools per Endpoint, Served at Runtime)

Tool descriptions and parameters are in Turkish. Twenty-seven are read-only; `arastirma_baslat` starts a job and uses 10 monthly quota units.

`ictihat_ara`, `ictihat_semantik`, `karar_getir`, `kunye_dogrula`, `alinti_dogrula`, `metinden_atif_denetle`, `karar_atiflari`, `benzer_kararlar`, `mevzuat_ara`, `mevzuat_icinde_ara`, `mevzuat_getir`, `madde_haritasi`, `sure_hesapla`, `hukuk_hesapla`, `kurum_karari_ara`, `aym_ara`, `aihm_ara`, `doktrin_ara`, `resmi_gazete_ara`, `turkpatent_bulten_ara`, `turkpatent_bulten_tarama`, `mal_hizmet_turkcesi`, `hukuk_gundemi`, `veri_getir`, `hukuk_rehberi`, `abonelik_karti`, `arastirma_baslat`, `arastirma_sonuc`.

## Türkçe Özet

Bu birleşik Hermes eklentisi, **Kütahya Arabuluculuk Merkezi Anonim Şirketi** (Kütahya, Türkiye; MERSİS `0607075366400001`; `imza@imzala.net`) tarafından işletilen **imzala.net** hukuk (`imzala`, `https://mcp.imzala.net/mcp`, 15 `hukuk-*` becerisi) ve mali müşavir/vergi (`imzala-musavir`, `https://mcp.imzala.net/musavir/mcp`, 6 `musavir-*` becerisi) hatlarını tek katalog kaydında iki ayrı grup olarak sunar. Beceriler yalnızca kullanıcı açıkça **imzala** veya **imzala Mali Müşavir** adını belirttiğinde ya da seçilmiş bir imzala görevine devam ederken devreye girer; genel web araması yasağı, zorunlu rozet/kart çağrısı veya sohbette API anahtarı isteme adımı içermez. Giriş: `hermes mcp login imzala` ve `hermes mcp login imzala-musavir`. Araçlara gönderilen belge ve bordro verileri `mcp.imzala.net` sunucusuna iletilir; `arastirma_baslat` aylık kotadan 10 birim düşer (günlük plan sınırı uygulanır), soruyu ABD'deki Google Gemini hizmetine iletir ve ilk 300 karakteri otomatik silme süresi tanımlı olmayan iş kaydında saklar (silme talebi: `imza@imzala.net`). Kullanım günlüğü 90 gün, ücretli dönem sayaçları ve fatura/iade kayıtları 3 yıl saklanır.

## Policies & License

- [API Privacy Notice](https://imzala.net/api-gizlilik) · [API Terms](https://imzala.net/api-kosullar) · [Support](https://imzala.net/yardim)
- MIT License, see [LICENSE](LICENSE). The license covers this package's files only; imzala.net services and archive data remain governed by the API Terms.
