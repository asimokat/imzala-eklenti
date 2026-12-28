---
name: get-started
description: "Use only when the user names imzala or imzala Mali Müşavir, has just connected this plugin, or asks which imzala skill group (legal or tax/accounting) fits a task. Explains the two MCP servers, Hermes OAuth sign-in, data disclosures, and skill groups."
---

# Getting Started with imzala.net (Legal + Tax & Accounting)

**Operator:** Kütahya Arabuluculuk Merkezi Anonim Şirketi (Alipaşa Mah. Camidibi Sk. Merkez Apartmanı No: 8/8 Merkez/Kütahya, Türkiye; MERSİS `0607075366400001`; `imza@imzala.net`).

This unified Hermes plugin provides **two separate skill groups** backed by **two separate hosted MCP servers** so you can sign in to, enable, or disable either line independently:

- **Legal group (`imzala` server · `https://mcp.imzala.net/mcp` · 15 `hukuk-*` skills)**
- **Tax & accounting group (`imzala-musavir` server · `https://mcp.imzala.net/musavir/mcp` · 6 `musavir-*` skills)**

Skills in this package activate only when the user explicitly names **imzala** (or **imzala Mali Müşavir**) or continues a task where they already chose it. They do not impose blanket routing rules on general questions and do not restrict web searches.

## Sign-in (Hermes OAuth 2.1 + PKCE)

Run the command for whichever group(s) you use (Hermes 1.0.0+):

- Legal: `hermes mcp login imzala`
- Tax & accounting: `hermes mcp login imzala-musavir`

Enable or disable either server individually with `hermes mcp enable <name>` / `hermes mcp disable <name>`. Do not ask the user to paste API keys or passwords into chat.

On Hermes versions older than 1.0.0, portable `mcp.json` servers are not merged into `hermes mcp login`; add the server URL (`https://mcp.imzala.net/mcp` and/or `https://mcp.imzala.net/musavir/mcp`) under `mcp_servers` in `config.yaml` with `auth: oauth` and `trust: untrusted`, then run `hermes mcp login`.

## Skill Groups

### Legal (`hukuk-*`, `imzala` server)

| Skill | Focus |
|---|---|
| `hukuk-buro-profili` | Optional office profile and contract playbook preferences (`imzala-buro-profili.md`) |
| `hukuk-ictihat-arastirma` | Case law, legislation, Official Gazette, and regulatory board research |
| `hukuk-atif-denetimi` | Case citation, verbatim quote, and dissenting-opinion audit |
| `hukuk-sozlesme-inceleme` | Contract review (Red/Yellow/Green) + optional offline `scripts/docx_redline.py` |
| `hukuk-sirketler-ve-birlesme` | Corporate governance (TTK), board/GA resolutions, M&A due diligence |
| `hukuk-kvkk-uyum` | KVKK privacy law, DPA, breach timelines, regulatory board compliance |
| `hukuk-arabuluculuk-iscilik` | Mandatory mediation, labor receivables, Law No. 6325/7036 workflows |
| `hukuk-icra-ve-iflas` | Enforcement deadlines, cover sheets, objections, bankruptcy/concordat |
| `hukuk-ceza-ve-infaz` | Criminal law, limitation periods, Law No. 5275 sentence execution |
| `hukuk-aile-ve-miras` | Family law, matrimonial property, inheritance/reserved share fractions |
| `hukuk-idare-ve-vergi-davasi` | Administrative and tax litigation under İYUK and VUK |
| `hukuk-tuketici-ve-sigorta` | Consumer law, insurance arbitration, TRH-2010 actuarial math |
| `hukuk-marka-patent-fshhm` | TÜRKPATENT bulletins, SMK deadlines, WIPO MGS Turkish wording |
| `hukuk-sure-ve-hesaplama` | Deterministic procedural deadlines and 19-mode legal/tax calculations |
| `hukuk-dilekce-yazimi` | Two-layer Turkish pleading format + optional offline `scripts/md2udf.py` |

### Tax & Accounting (`musavir-*`, `imzala-musavir` server)

| Skill | Focus |
|---|---|
| `musavir-fis-fatura-mutabakat-anomali` | Receipts, invoices, VAT withholding, 191-391 / 120-320 reconciliation, trial balance anomalies |
| `musavir-vergi-takvimi-nakit-akisi` | Official GİB tax calendar, payroll/SSI load, 30/60/90-day cash flow table |
| `musavir-ozelge-denetim-izaha-davet` | GİB tax rulings, Council of State decisions, VUK 370 deadlines + offline `scripts/md2udf.py` |
| `musavir-portal-ve-e-donusum-akislari` | Step-by-step GİB, SGK, e-Defter, e-Belge, MERSİS, KEP portal guides |
| `musavir-vergi-mevzuati-ve-resmi-gazete-takibi` | Tax/SSI/commercial amendments, communiqués, Official Gazette tracking |
| `musavir-bordro-sgk-tesvik` | Payroll and employer cost, SSI rates, incentives, SGK notice deadlines |

## Key Disclosures

- **Data sent:** Any arguments passed to a tool (including text from petitions, contracts, invoices, trial balances, or payroll figures) are transmitted over HTTPS to `mcp.imzala.net`. Omit unnecessary client names, TCKN, VKN, IBAN, and employee identifiers.
- **Deep research (`arastirma_baslat`):** Marked non-read-only; Hermes asks for approval first (`trust: untrusted`). Consumes **10 monthly quota units** per call (not refunded if a run fails to complete; daily caps apply by plan), sends the question and retrieved decisions to **Google Gemini** (`generativelanguage.googleapis.com`, US), and stores the **first 300 characters** of the question in a job record with no automatic deletion schedule (request deletion via `imza@imzala.net`).
- **Retention:** Search query text is not stored in usage logs. Usage logs (account hash, tool name, duration, response size, short error/limit message) are purged after **90 days**. Paid-period daily quota counters and billing/cancellation/refund records are kept for **3 years** under Distance Contracts Regulation Art. 20.
- **Runtime tools:** Both MCP servers serve their tool sets at runtime; the pinned Git SHA covers these manifest/skill/script files, not remote server changes.
- **Policies:** [API Privacy Notice](https://imzala.net/api-gizlilik) · [API Terms](https://imzala.net/api-kosullar) · [Support](https://imzala.net/yardim)

Outputs are sourced reference material for review by a licensed lawyer or CPA (Law No. 3568); final responsibility stays with the professional.
