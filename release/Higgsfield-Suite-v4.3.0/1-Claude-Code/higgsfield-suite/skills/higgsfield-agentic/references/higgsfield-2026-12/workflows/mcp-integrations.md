# MCP integrations (desktop app bridges) — digest

**What it is.** Setup commands that make a LOCAL coding client (Codex, Claude Code incl. Claude Desktop **Code → Local**) install and register a local stdio MCP server which drives a desktop creative app. They are setup commands, not media presets: loading them installs nothing by itself, opens no gallery and generates nothing. Typing the command (e.g. `higgsfield mcp, /use-after-effects`) authorizes install + register + verify (latest published package, user scope), but NOT editing the user's projects.

**Hard limits (all bridges).** Claude Desktop Chat and Cowork are NOT supported; Code Cloud and Higgsfield `sandbox_exec` are NOT host shells. If no shell on the same computer as the app → ask the user to switch to **Code → Local** (or a local Codex task) and repeat the command. Never present manual setup as completed. First discover existing tools in the conversation and verify before reinstalling; a registered server ≠ tools available here. Only report control after a successful live call.

## Commands found
| Menu item | Command | Server id / display name | Package & chain | Tool prefix | References |
|---|---|---|---|---|---|
| After Effects | `/use-after-effects` | `higgsfield-use-after-effects` / "Higgsfield use After Effects" | npm `fnf-after-effects-mcp@latest` (CLI `fnf-after-effects`: `doctor`, `config`, `install-codex`); client → local Node MCP → OS scripting / ExtendScript → AE. Source repo github.com/higgsfield-ai/fnf-local-pluging-bridge-mcp | `ae_*` (entry skill `ae_get_skill` → `ae-clean-rig`) | `/use-after-effects/references/installation`, `.../verification` |
| Blender | `/use-blender` | `higgsfield-use-blender` / "Higgsfield use Blender" | npm `fnf-blender-mcp@latest` (v0.1.0 needs an add-on — unsupported); client → stdio → background Blender Python/bpy; no add-on/HTTP/cloud account; each MCP session owns its own scene; save with `bl_save_project`, open with `bl_open_project`; cannot read unsaved work in an open Blender window | `bl_*` (skills via `bl_get_skill`, start with `blender-scene`) | `/use-blender/references/installation`, `.../verification` |
| Premiere Pro | `/use-premiere` | `higgsfield-use-premiere` / "Higgsfield use Premiere" | npm `@higgsfield_org/premiere-mcp`; signed CEP file bridge bundled and installed by its CLI (no certificate, dev mode, panel or pairing); **Premiere must restart** after bridge install/update | `pr_*` (`pr_get_skill`, `pr_guide`, `pr_catalog`) | `/use-premiere/references/installation`, `.../verification` |
| DaVinci Resolve | `/use-davinci` | `higgsfield-use-davinci` / "Higgsfield use DaVinci Resolve" | npm `@higgsfield_org/davinci-resolve-mcp`; official ResolvePython Scripting API; **requires licensed Resolve Studio** (Free edition can't connect); bundles `davinci-film-colorist` skill; limited Color-page tools: status, inspection, local versions, CDL, LUT assignment, project save — not a full grade via MCP alone | `dr_*` (`dr_get_skill` → `{"document":"SKILL.md"}`, `dr_status`, `dr_inspect_color`) | `/use-davinci/references/installation`, `.../verification` |
| Photoshop | `/use-photoshop` | `higgsfield-use-photoshop` / "Higgsfield use Photoshop" | npm `@higgsfield_org/photoshop-mcp`; OS scripting; no Adobe panel/pairing/Git/npm login | `ps_*` (`ps_get_skill`, `ps_guide`, `ps_catalog`) | `/use-photoshop/references/installation`, `.../verification` |

### After Effects install specifics (from installation reference)
- Requirements: Node.js 24+, npm, After Effects on macOS or Windows. Install: `npm install --global --ignore-scripts fnf-after-effects-mcp@latest` then `fnf-after-effects doctor`. EACCES on macOS → `--prefix "$HOME/.local"` (no sudo). Windows: use `npm.cmd`, launchers in the global prefix (not `/bin`).
- Built-in AE discovery probes only AE 2026/2025/2024 default paths plus `AE_MCP_EXE` (legacy `AE_EXE`); persist `AE_MCP_EXE` in the client's server env.
- Register: Codex `fnf-after-effects install-codex`; Claude Code `claude mcp add --scope user higgsfield-use-after-effects -- <node> <server>` using paths from `fnf-after-effects config`.
- No local AE / no local shell + GPU tools available → offer an **Artcraft box** (EffectCraft on a rented GPU box, bills credits): `get_preset_instructions {"preset":"/gpu/references/artcraft-presets"}`; rent only after price approval.

### Also exposed by the connected Higgsfield plugin server (`higgsfield-blender` MCP instructions)
Hosts: `ae_*` After Effects, `pr_*` Premiere Pro, `bl_*` Blender, `bs_*` browser-based **3D Blocking Studio** (dynamic catalog), `c4d_*` **Cinema 4D** (needs the Higgsfield Cinema 4D package with bundled Kumo plugin; start with `c4d_ping`, `c4d_get_document_state`, `c4d_list_entities`; HPB rotations in radians). `get_host_status` shows which hosts are connected; if not connected, tell the user to open the Higgsfield panel in that app and press Connect. Blender conventions: Z-up, metres, radians; mandatory `bl_get_skill` modules. AE: colours RGB 0–1, positions px Y-down, mandatory `ae-clean-rig` skill + `ae_measure_reference` before builds.

## NOT FOUND (tokens returned the generic "ordinary generation" fallback)
- `/use-figma` — NOT FOUND
- `/use-minecraft` — NOT FOUND
- `/use-telegram` — NOT FOUND
- `/use-cinema-4d` — NOT FOUND as a setup command (C4D is reachable via the plugin's `c4d_*` tools above)
- `/use-cli` — NOT FOUND (no CLI setup command served)

Source: Higgsfield MCP `get_preset_instructions` for `/use-after-effects` (+ `/references/installation`), `/use-blender`, `/use-premiere`, `/use-davinci`, `/use-photoshop`; server instructions of `higgsfield-blender` MCP. Read 2026-12-13.
