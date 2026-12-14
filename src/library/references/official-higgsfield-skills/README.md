# Official Higgsfield skills (vendored)

Source: https://github.com/higgsfield-ai/skills — commit 27000402070db19d958789d05b3b52b6f4718d7c (2026-11-05), version in `VERSION`.
License: MIT, Copyright (c) 2026 Higgsfield AI — full text in `LICENSE`. Copied unchanged except: each `SKILL.md` was renamed `PLAYBOOK.md` so it is read as reference material inside higgsfield-master instead of being loaded as a separate skill. `higgsfield-websites` (web/app/game builder) was left out on purpose.

## How to use them inside higgsfield-master
These playbooks drive Higgsfield through its **CLI** (`higgsfield generate …`, `higgsfield product-photoshoot create …`). Use their *decision logic, modes, interview questions and prompt rules* everywhere. For execution:
- **Higgsfield MCP connected (Claude):** use the matching MCP tool / official workflow instead of the CLI command — product photos → `get_preset_instructions {preset:"/product-photoshoot"}`; brand assets → `/brand-asset-creation`; thumbnails → `/thumbnail-generation`; faceless video → `/faceless-video`; generic generation → `generate_image` / `generate_video`; Soul Character → `soul_train_wizard`; marketing → `show_marketing_studio_v2`.
- **Coding agent with a shell (Claude Code, Codex, Cursor):** the CLI commands in the playbooks can be run as written once the user has installed and logged in to the Higgsfield CLI.
- **No tools (ChatGPT, Gemini…):** use the playbooks to choose mode, ask the interview questions and write the prompt; the user runs it on higgsfield.ai.
- When an official playbook says "never write the prompt yourself — the backend assembles it" (product-photoshoot), keep that rule wherever the backend is available.

| Playbook | Use for |
|---|---|
| `higgsfield-generate/` | Any single image/video/audio/3D generation; model catalog, media inputs, prompt engineering, Marketing Studio (DTC ads, avatars, brand kits, ad references) |
| `higgsfield-product-photoshoot/` | Product photography: studio, lifestyle, hands/close-up, Pinterest, hero banner, carousel, ad pack, virtual try-on, conceptual/CGI, restyle |
| `higgsfield-marketplace-cards/` | Amazon-style listing images, secondary images, A+ modules |
| `higgsfield-brandkit/` | Full visual brand systems: palette, logo, typography, mockups, social templates, posters/banners, packaging, signage, merch, decks, brandbook |
| `higgsfield-youtube-thumbnail/` | High-CTR thumbnails and vertical covers |
| `higgsfield-faceless-video/` | Narrated explainers, documentaries, illustrated stories, children's music videos |
| `higgsfield-soul-id/` | Training a Soul Character (face identity) |
| `COOKBOOK.md` | Official end-to-end recipes |
