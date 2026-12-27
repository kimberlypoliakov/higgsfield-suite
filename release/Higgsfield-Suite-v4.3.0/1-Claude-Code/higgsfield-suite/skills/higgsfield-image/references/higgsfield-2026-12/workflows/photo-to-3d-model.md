# Photo to 3D model (`/photo-to-3d-model`) — digest (short summary)

Source: /photo-to-3d-model (read 2026-12-13). v1.0; no reference files listed.

## What it is

Photo of an object, product, character, creature or prop -> one clean textured GLB per object, sized
for its use (game / web-AR / 3D print / render), optional rigging and animation. Not for walkable
scenes or new camera angles of a location (`/3d-jutsu`, scene builder), sketch-to-image, or "build it
in Blender" (model it in Blender instead unless the user asks for image-to-3D).

## Models (via `generate_3d`; verify ids with `models_explore` `type:"3d"` if a call fails)

| Need | Model | Notes |
|---|---|---|
| Default (props, products, characters) | `meshy_v7_image_to_3d` | rig: `pose_mode:"a-pose"`, `enable_rigging:true`; stylized: `model_type:"lowpoly"` |
| 2–4 photos of same object | `hunyuan3d_v3_image_to_3d` | all photos in `medias` |
| Max detail print/render | `hunyuan3d_v3_image_to_3d` | `generate_type:"Normal"`, high `face_count` |

Creature/monster may trip Meshy `nsfw` -> use Hunyuan. Hunyuan files heavy (~40 MB at 50 000 tris) ->
prefer Meshy for web/AR/games. Tripo (`tripo_*`) failed in both tests (~10 min then `failed`) — only on request.
Fix-ups: `meshy_v5_remesh` (`model_url`, `target_polycount`, `topology`), `meshy_v5_retexture`
(`model_url` + `text_style_prompt` or `image_style_url`), rig existing GLB with `3d_rigging`, clips via `animation_actions`.

## Field names (wrong provider's field is silently dropped -> no polygon limit)

| Provider | Polygon budget | Texture | PBR | Quads |
|---|---|---|---|---|
| Tripo | `face_limit` | `texture: true` | `pbr` | `quad: true` |
| Meshy | `target_polycount` | `should_texture: true` | `enable_pbr` | `topology: "quad"` |
| Hunyuan | `face_count` (min 40 000) | always unless `generate_type:"Geometry"` | `enable_pbr` | `polygon_type:"quadrilateral"` with `generate_type:"LowPoly"` |

Budgets: game hero 10 000–30 000 tris, PBR, triangle; game prop/mobile 2 000–8 000, no PBR; **web/AR
(default) 30 000–50 000, PBR**; 3D print 200 000+ (Hunyuan 500 000), no texture; render/archviz
100 000–500 000, PBR, quad if user edits.
Call: `generate_3d` once per object, `params: { model, medias: [{ value: <job_id or media_id>, role:
"image_references" }], <fields> }` (Meshy 5 `image_to_3d` / `multi_image_to_3d` take role `image`).
Local photo -> `media_upload`; web URL -> `media_import_url`. Wait with `jobs_wait`.

## Flow and stops

1. Intake: one object per model (ask which, or one model each); use defaults to web/AR (say so);
   use 2–4 real views if available, never invent views; characters: ask only about rig/animation.
2. Prepare: busy background / hands -> `remove_background` first; cropped/blurred/tiny -> warn
   parts will be guessed; one side only -> back is invented (say so).
3–4. Pick model and fields; generate.
6. Fix: >3x over budget means wrong field name — regenerate, don't remesh; wrong shape -> next model once, then report.
7. Answer: GLB, model used, budget/topology applied, rigged or not, what was invented; offer one next step.

## Safety / prices

No specific safety section beyond the standard `use_unlim` opt-in block. Prices not stated.
