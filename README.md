# ScoreLook US — Real Leather & Makeup MCP Server

[![MCP Remote](https://img.shields.io/badge/MCP-Streamable%20HTTP-6d1b2b)](https://scorelook.style/mcp-server)
[![Auth](https://img.shields.io/badge/Auth-None%20%28Free%20%26%20Public%29-2a5851)](https://scorelook.style/mcp)
[![Read Only](https://img.shields.io/badge/Mode-Read--Only-223a54)](https://scorelook.style/.well-known/mcp/server-card.json)

Free, stateless, read-only **Model Context Protocol (MCP)** server operated by **[ScoreLook US (`scorelook.style`)](https://scorelook.style/)**.

It gives AI assistants (Claude, Cursor, Windsurf, VS Code, ChatGPT connectors, and custom agents) deterministic access to **15 tools** and **7 open datasets/resources** covering **4-jurisdiction real-leather label decoding** (US FTC 16 CFR Part 24, EU France Decree 2010-29 & Italy D.Lgs. 68/2020, UK Footwear 1995 & DMCC Act 2024, and Japan CAA `天然皮革` / `合成皮革`), 226 verified US real-leather apparel & footwear pieces across 44 brands, NOAA 1991–2020 50-state leather climate & clothing sales-tax calendars, 5-year cost-per-wear price-watch math, and an outfit-matched makeup engine.

- **Remote Streamable HTTP endpoint:** `https://scorelook.style/mcp`
- **Documentation:** `https://scorelook.style/mcp-server`
- **SEP-1649 Server Card:** `https://scorelook.style/.well-known/mcp/server-card.json`
- **Registry Manifest:** `https://scorelook.style/server.json`
- **A2A Agent Card:** `https://scorelook.style/.well-known/agent-card.json`
- **AI Discovery Catalog:** `https://scorelook.style/.well-known/ai-catalog.json`
- **Glama Ownership Manifest:** `https://scorelook.style/.well-known/glama.json`
- **Authentication:** None required (no API key, no cookies, no user tracking, zero image uploads)

---

## Quick Connect

### Claude Desktop / Cursor / Windsurf / VS Code (Streamable HTTP)

```json
{
  "mcpServers": {
    "scorelook-style": {
      "type": "streamable-http",
      "url": "https://scorelook.style/mcp"
    }
  }
}
```

### Optional zero-dependency stdio bridge (for stdio-only MCP clients)

```json
{
  "mcpServers": {
    "scorelook-style": {
      "command": "python3",
      "args": ["scorelook_style_mcp_bridge.py"]
    }
  }
}
```

### Quick `curl` smoke test

```bash
curl -sS https://scorelook.style/mcp \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'
```

---

## Available Tools (15, Read-Only)

| Tool | What it does |
|---|---|
| `decode_leather_label` | Decode English, French, Italian or Japanese garment/footwear composition tags under 4 legal frameworks: US FTC 16 CFR Part 24, EU (France Decree 2010-29 & Italy D.Lgs. 68/2020), UK Footwear 1995 / DMCC Act 2024 & Japan CAA (`天然皮革` vs. `合成皮革` / `人工皮革` / `床革`) |
| `match_makeup_to_outfit` | Compute deterministic lip, eyelid & cheek shades, hex swatches, finishes and steps for 13 statement fabrics + hair/skin |
| `search_us_real_leather` | Filter 152 verified in-stock US real-leather skirts, pants, dresses & jackets by USD budget, hide, lining and origin |
| `search_us_leather_footwear` | Filter 74 verified in-stock US real-leather pumps, slingbacks, ankle boots & knee-high boots |
| `compare_us_leather_brands` | Compare 44 US real-leather brands on Label detail score (0–5), hides, origin, USD prices & 5-year cost per wear |
| `get_us_leather_price_drops` | Retrieve observed US real-leather markdowns (FTC 16 CFR Part 233) & lowest 5-year cost-per-wear rankings |
| `get_us_state_leather_climate` | Query NOAA 1991–2020 12-month leather & suede wearing calendars and official clothing sales tax rules for all 50 US states |
| `get_state_leather_looks` | Retrieve sourced US state dress codes, December NOAA weather, tax-included leather pieces & live anonymous vote tally |
| `build_leather_outfit` | Build a complete 4-role real-leather silhouette + matched makeup + climate care + verified US retail pieces |
| `get_leather_styling_formulas` | Return 3 US outfit formulas (Work, Weekend, Evening) and matched makeup across 24 signature pieces |
| `get_leather_care_protocol` | Step-by-step real-leather care & stain rescue across 4 hides (lambskin, calfskin, suede, patent) and 7 situations |
| `diagnose_leather_skirt_fit` | 5-question diagnostic for riding-up, twisting or pulling real-leather midi skirts |
| `get_us_leather_study_stats` | Dated statistics from ScoreLook's 398-page US leather label transparency study |
| `get_weekly_style_challenge` | Current weekly US real-leather budget challenge and deterministic `/100` outfit scoring |
| `list_capucine_videos` | Filterable index of Capucine's 37 AI-generated 10-second styling videos and matched makeup |

---

## Privacy & Editorial Disclosure

- Stateless, read-only JSON-RPC 2.0 endpoint — inputs are processed in memory and discarded immediately.
- Zero affiliate tracking and zero sponsored placements; every product link points directly to the brand's US product page.
- Editorial visuals on `scorelook.style` feature Capucine, ScoreLook's AI-generated virtual stylist.
- Open datasets (50-State Climate & Tax Atlas and 44-Brand Transparency Index) are licensed under **CC BY 4.0**.

## License

MIT (repository documentation and manifests). Open datasets on `scorelook.style` are CC BY 4.0.
