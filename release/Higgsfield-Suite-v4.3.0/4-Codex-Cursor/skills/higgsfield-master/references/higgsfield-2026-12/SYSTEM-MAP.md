# Higgsfield System Map (2026-12)

This table maps each web menu item to its MCP entry point and digest file. Digest paths are relative to `workflows/`.
Model catalog: `models.md`, `MODEL-GUIDE.md`, `workflows/models-detail.md`.
Rules: browse and quote with free tools (get_presets, models_explore, estimate_*_cost, editing_room_get_prices, canvas_run confirm=false). Never run a paid tool without the user's yes.

| Menu | Item | MCP entry point | Digest |
|---|---|---|---|
| Image | Create image | `generate_image` (model `auto` or from `models_explore`) | ../models.md, ../MODEL-GUIDE.md |
| Image | Inpaint / Edit | `generate_image` with a mask model: flux_3_1_image, nano_banana_3 (white = edit), ideogram_4_6_precise_edit (black = edit); prompt-only edit (no mask): gpt_image_2_6 (`/inpaint` NOT FOUND) | image-tools.md |
| Image | Relight | Marketing Studio preset "Relight" via `get_presets source:'marketing_studio'` | image-tools.md |
| Image | Upscale / Outpaint / Reframe / Remove BG | `upscale_image`, `outpaint_image`, `reframe`, `remove_background` | image-tools.md |
| Image | Soul ID | `soul_train_wizard`, `show_characters` | image-tools.md |
| Image | AI Influencer | `ai_influencer_get_options` / `_list_presets` -> `ai_influencer_prepare` -> `ai_influencer_generate` | image-tools.md |
| Image | Soul Moodboard, Mangaka | NOT FOUND | image-tools.md |
| Image | Character sheet | `get_preset_instructions /character-sheet` | character-sheet.md |
| Image | Monsters | `get_preset_instructions /monsters` | monsters.md |
| Image | Product photoshoot, Brand assets, Thumbnails | `get_preset_instructions` (respective workflow) | product-photoshoot.md, brand-asset-creation.md, thumbnail-generation.md |
| Image | Photo to 3D | `get_preset_instructions /photo-to-3d-model` -> `generate_3d` | photo-to-3d-model.md |
| Video | Create video | `generate_video` | ../models.md |
| Video | Edit Video / Extend | `generate_video` (seedance_2_5 video_edit/video_extension, kling_video_edit …) | video-tools.md, video-editing.md |
| Video | Upscale video | `upscale_video` | video-tools.md |
| Video | Seedance 2.5 Draft | `estimate_video_cost` -> `generate_video` (480p draft) | video-tools.md |
| Video | Genjutsu / Genjutsu Styles | `get_presets source:'genjutsu'` -> `generate_video` (hf_mult_*) | genjutsu.md, video-tools.md |
| Video | Anime Studio (`/anime-studio`, MCP `/anime`) | `get_preset_instructions /anime-studio` (+ references), models `animation_studio_*` | workflows/anime-studio.md |
| Video | Genkai (`/genkai`, video → anime) | `get_preset_instructions /genkai`, model `genkai_video`, `get_presets source:genkai` | workflows/genkai.md |
| Video | Isekai | `get_presets` isekai, model `cameo` | isekai.md |
| Video | Katana | Katana workflow, `show_result action:'katana'` | katana.md |
| Video | Enhance video | `get_preset_instructions` enhance | enhance-video.md, enhance-video-brief.md |
| Video | Montage, UGC video | workflow presets | video-montage.md, ugc-video.md |
| Video | Motion control | `motion_control` / `generate_video` | genjutsu.md |
| Audio | TTS / Music / SFX | `generate_audio` (elevenlabs_v4, seed_audio_1_5, elevenlabs_music_v2_5 …), `search_sound_effects` | audio-studio.md, sfx.md |
| Audio | Voice change / Clone / Stems | `voice_change`, `create_voice`, `separate_stems` | audio-studio.md |
| Audio | Translate / Dubbing | seed_audio_1_5 video_translation, audio_dubbing (`/translate` NOT FOUND) | dubbing.md, audio-studio.md |
| Audio | Musical cards | `open_musical_greeting_cards` | musical-cards.md |
| MCP | After Effects, Blender, Premiere, DaVinci, Photoshop | `get_preset_instructions /use-after-effects`, `/use-blender`, `/use-premiere`, `/use-davinci`, `/use-photoshop`; plugin tools ae_/bl_/pr_/bs_/c4d_ | mcp-integrations.md |
| MCP | Figma, Minecraft, Telegram, Cinema 4D setup, CLI | NOT FOUND (c4d_* tools exist via plugin) | mcp-integrations.md |
| Agentic | GPU | `get_preset_instructions /gpu`, `gpu_explore`, `gpu_list_gpus` | agentic-gpu-apps.md |
| Agentic | Agentic Apps | `apps_search` -> `apps_describe` -> `apps_invoke` | agentic-gpu-apps.md |
| Agentic | Websites / Apps / Games / Playables | `get_preset_instructions /website-builder-flow`, `publish_playable_game` | agentic-gpu-apps.md |
| Studios | Higgsfield Canvas (`/canvas-intro`; no product is named "Agentic Canvas") | `canvas_create` / `open_canvas`, `canvas_add`, `canvas_run` (price with `confirm=false`) | agentic-gpu-apps.md |
| Agentic | 3D scenes | `get_preset_instructions /3d-jutsu` (free hosted) | 3d-jutsu.md |
| Agentic | Supercomputer (menu label "Agentic"), Skills | NOT FOUND as preset or tool (website only) | agentic-gpu-apps.md |
| Studios | Cinema Studio 4.0 / 3.5 | `generate_video` model `cinematic_studio_video_4_0` / `cinematic_studio_video_3_5` (4.0 control ids NOT FOUND — never invent) | models-detail.md (film skill: modules/15-cinema-studio.md) |
| Studios | Ad Multiplier | `get_preset_instructions /ad-multiplier` | ad-multiplier.md |
| Studios | Shorts Studio | `/shorts`; `get_presets source:'shorts_studio'` | shorts-studio.md |
| Studios | Content Factory / What If | workflow preset | content-factory.md |
| Studios | Property Studio | workflow preset (realtor_studio_* models) | property-studio.md |
| Studios | Editing Room | `open_editing_room`, `editing_room_*`, `editing_room_get_prices` | editing-room.md |
| Studios | Faceless Studio | workflow preset | faceless-video.md |
| Studios | Short Drama / Drama Ads | `get_drama_ads_config`, workflow preset | short-drama.md |
| Studios | Ads Studio (story presets) | `ads_studio_story_presets`, `ads_studio_quote`, `ads_studio_generate` | ads-studio.md, ad-multiplier.md |
| Studios | Marketing Studio V2 | `show_marketing_studio_v2`; `get_presets source:'marketing_studio'` | galleries.md |
| Studios | Click to Ad (website) | No MCP tool of that name (NOT FOUND). From a product URL: Ads Studio (`/ads-studio`) or `/ugc-video` template `website`. CLI only (official playbook): `marketing_studio_video` with `feature: "click_to_ad"` | ads-studio.md, ugc-video.md |
| Studios | Musical Cards | `open_musical_greeting_cards` | musical-cards.md |
| Community | Galleries / publish | `get_presets source:'viral'`, `publish_project`, `publish_website` | galleries.md |
| Contests | Hustle contests | `show_hustle_contest`, `join_hustle_contest`, `participate_in_contest`, `get_hustle_submissions` | NOT DIGESTED (descriptions only) |
| Arena | Arena submissions | `show_arena_submissions` | NOT DIGESTED (descriptions only) |
| Learn | Tutorials | NOT FOUND (no MCP tool) | none |

Source: Higgsfield MCP, free read-only calls, 2026-12-13.
