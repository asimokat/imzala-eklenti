# imzala.net MCP server & 17 Turkish Legal Skills: installation guide for AI agents

`imzala.net` (`imzala: Hukuk, Karar & Kanun`) is a hosted remote MCP server and 17-skill practice-area suite for Turkish law (11.7M court & regulatory board decisions, statutes, contract triage, KVKK, mediation, 19-mode deterministic calculators, and UYAP `.udf` drafting). Nothing needs to be built or started locally.

- **Endpoint:** `https://mcp.imzala.net/mcp` (27 tools; plus zero-auth calculator endpoint `https://mcp.imzala.net/hesaplama`)
- **Transport:** Streamable HTTP
- **Authorization:** OAuth 2.1 + PKCE (`S256`, Dynamic Client Registration & CIMD — browser sign-in by 6-digit e-mail code with automatic 14-day trial), or personal API key (`Authorization: Bearer imz_...` from `https://mcp.imzala.net/anahtar`).

## Cursor (Native Plugin or Global MCP + Rules)

- **Native Cursor Plugin:** This repository contains `.cursor-plugin/plugin.json`, `.mcp.json`, `rules/imzala.mdc` (`alwaysApply: true`), 17 `skills/`, and 8 `agents/`. Install via Cursor Marketplace or clone into `~/.cursor/plugins/local/imzala`.
- **Manual Cursor Setup (`~/.cursor/mcp.json` or `.cursor/mcp.json`):**
  ```json
  {
    "mcpServers": {
      "imzala": {
        "url": "https://mcp.imzala.net/mcp"
      }
    }
  }
  ```
  Copy `rules/imzala.mdc` into `.cursor/rules/imzala.mdc` and `skills/*` into `.cursor/skills/` (or `~/.cursor/skills/`).

## VS Code / GitHub Copilot (`.vscode/mcp.json`)

Add to `.vscode/mcp.json` (or user MCP configuration):

```json
{
  "servers": {
    "imzala": {
      "type": "http",
      "url": "https://mcp.imzala.net/mcp"
    }
  }
}
```
Optionally copy `rules/AGENTS.md` to `.github/copilot-instructions.md` and `skills/*` to `.github/skills/`.

## Windsurf (`~/.codeium/windsurf/mcp_config.json`)

Add under `mcpServers`:

```json
"imzala": {
  "serverUrl": "https://mcp.imzala.net/mcp"
}
```
Optionally copy `rules/AGENTS.md` into `.windsurfrules`.

## Cline / Roo Code

1. Open Cline's own MCP settings file (do not create a new `cline_mcp_settings.json` in the project folder):
   - Cline 4.x (VS Code, Cursor, JetBrains, CLI): `~/.cline/data/settings/cline_mcp_settings.json` (Windows: `%USERPROFILE%\.cline\data\settings\cline_mcp_settings.json`).
   - Older Cline 3.x VS Code extension: `<editor user folder>/globalStorage/saoudrizwan.claude-dev/settings/cline_mcp_settings.json`.
   - If neither exists, ask the user to open it via **MCP Servers → Configure → Configure MCP Servers**.
2. Add this entry under `mcpServers` while preserving existing entries:
   ```json
   "imzala": {
     "type": "streamableHttp",
     "url": "https://mcp.imzala.net/mcp",
     "disabled": false,
     "autoApprove": []
   }
   ```
3. Authenticate via browser e-mail code (**Authenticate** button) or, if OAuth is unavailable, ask the user for a personal API key from `https://mcp.imzala.net/anahtar` (`"headers": { "Authorization": "Bearer <key>" }`). Never invent a key.

## Verify the Connection

Call `kunye_dogrula` with `esas: "2023/1532"` and `karar: "2024/250"`. The server should confirm **Yargıtay 3. Hukuk Dairesi, 18.01.2024, ONAMA**.

## 17 Bundled Skills (`skills/`)

`get-started`, `turk-hukuku-once-imzala`, `buro-profili`, `ictihat-arastirma`, `atif-denetimi`, `sozlesme-inceleme`, `sirketler-ve-birlesme`, `kvkk-uyum`, `arabuluculuk-iscilik`, `icra-ve-iflas`, `ceza-ve-infaz`, `aile-ve-miras`, `idare-ve-vergi-davasi`, `tuketici-ve-sigorta`, `marka-patent-fshhm`, `sure-ve-hesaplama`, and `dilekce-yazimi` (includes offline stdlib Python `scripts/md2udf.py` UYAP `.udf` converter).
