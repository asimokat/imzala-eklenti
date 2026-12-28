# Security & Privacy Policy (Hermes Unified Package)

## Operator & Contact

- **Operator:** Kütahya Arabuluculuk Merkezi Anonim Şirketi (K.Arabuluculuk Merkezi A.Ş.)
- **Registry:** MERSİS `0607075366400001`, Kütahya Trade Registry `12492`
- **Address:** Alipaşa Mah. Camidibi Sk. Merkez Apartmanı No: 8/8 Merkez/Kütahya, Türkiye
- **Security / KVKK / Deletion requests:** `imza@imzala.net` · [imzala.net/yardim](https://imzala.net/yardim)

Do not open public GitHub issues for security or privacy reports; email `imza@imzala.net`.

## Scope & Architecture

- **Two hosted MCP servers (Streamable HTTP over TLS):**
  - `imzala`: `https://mcp.imzala.net/mcp` (legal research line)
  - `imzala-musavir`: `https://mcp.imzala.net/musavir/mcp` (tax & accounting line)
- **Strict Agent Plugins v1 `mcp.json`:** Contains only `type` and `url` per server, with no `extensions` object inside `mcpServers`.
- **Approval gating:** `plugin.json` marks both servers `trust: "untrusted"` under `extensions.com.nousresearch.hermes.servers`, so Hermes asks before running non-read-only tools (`arastirma_baslat`).
- **Offline stdlib-only scripts:**
  - `skills/hukuk-dilekce-yazimi/scripts/md2udf.py`
  - `skills/hukuk-sozlesme-inceleme/scripts/docx_redline.py`
  - `skills/musavir-ozelge-denetim-izaha-davet/scripts/md2udf.py`
  All three use Python's standard library only and make no network requests.
- **Authentication:** OAuth 2.1 Authorization Code + PKCE (`S256`) with dynamic client registration (RFC 7591) via `hermes mcp login imzala` and `hermes mcp login imzala-musavir`. This package does not ask users to paste API keys into chat.
- **Remote tool changes:** Both servers advertise their tool lists at runtime; the pinned commit SHA covers only this package's files, not remote server code or future tool changes.

## Data Sent, Sub-Processing & Retention

- **Client & payroll data:** Arguments passed to tools (including excerpts of petitions, contracts, invoices, trial balances, tax notices, and payroll figures such as gross salary or SSI inputs) are sent over HTTPS to `mcp.imzala.net`. Skills instruct the model to omit unnecessary names, TCKN, VKN, IBAN, and employee identifiers, though instructions are not a technical filter. Text typed or uploaded into your AI client also reaches that client's model provider.
- **Usage logs (90 days):** Search tool query text is not stored in usage logs. Logs store account hash (up to 40 chars), tool name, duration, response size, and short error/limit messages (up to 80/60 chars); pruned every 6 hours after **90 days**.
- **Deep research (`arastirma_baslat`) quota, Gemini & 300-char record:**
  - Each call consumes **10 monthly quota units** (not refunded if a run fails to finish) and is subject to daily per-plan limits (trial/starter: 3/day, lawyer: 5/day, pro: 10/day, office: 20/day, free/showcase: 0/day).
  - The research question and retrieved archive decisions are sent to **Google LLC (Gemini, `generativelanguage.googleapis.com`, United States)** as sub-processor.
  - The job record saves the **first 300 characters** of the question and returned citations. **No automatic deletion schedule** is currently defined for the deep-research job record or MCP/research service logs; email `imza@imzala.net` for deletion under KVKK Art. 11.
  - In-memory deep-research buffers (report 30 min, question 2 hr) are not written to disk.
- **OAuth & verification codes:** Auth codes 5 min, access tokens 1 hr, refresh tokens 30 days (rotated per use), email login codes 10 min (hash kept 24 hr for rate limits), pending OAuth login record deleted on allow/deny (max 15 min), browser cookie 30 days.
- **Account & billing records:** Account, plan, key hashes, and free-plan counters are kept while the account is open and deleted within 30 days of a closure request. Paid-period daily quota counters, invoices, withdrawal, cancellation, and refund records are kept for **3 years** (Distance Contracts Regulation Art. 20).

## Policies

- [API Privacy Notice (Türkçe)](https://imzala.net/api-gizlilik)
- [API Terms of Use (Türkçe)](https://imzala.net/api-kosullar)
