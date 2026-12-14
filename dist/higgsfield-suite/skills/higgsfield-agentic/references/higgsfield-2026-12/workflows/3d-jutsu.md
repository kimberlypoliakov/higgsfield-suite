# Higgsfield workflow: /3d-jutsu — digest

Hosted, revision-controlled 3D scene built with Python (bpy 5.2) through
`scene_builder_3d_*` tools. **Free to build/edit/render**; only AI image/video made
from a render spends credits. Alternatives: Blender Studio (rented GPU, billed per
second, `/gpu`) or the user's own Blender (`/scene-builder`). Ask the route once.

## Why a director cares
- **Blocking previs / "white model"**: build the set at metre scale, place the
  delivery camera, render EEVEE frames → use as Seedance 2.5 start frame
  (`scene_builder_3d_generate_video` = Seedance 2.5 with the render as start frame)
  or as a layout reference.
- **New angles of a supplied location**: load `/3d-jutsu/references/location-new-angles`
  (camera calibration, hidden layout, shot acceptance) — fixes the "reverse view"
  and spatial-drift problems.
- `3d_jutsu_angles` image model (Seedream 5.0 Pro) for angle stills.

## Loop
get_project → query_python (inspect, free) → run_python with `revision` +
`expectedSceneSequence` guards and a stable `operationId` → on conflict re-query, never replay.
Name by role (`HERO_`, `ENV_`, `CAM_main`, `LGT_key`). Blockout first: delivery camera +
key + fill (Sun/Spot/Point; Area lights drop in viewer/GLB). Gates: silhouette →
proportion → depth → contact → camera read (small EEVEE render) → detail.
Publish renders via `artifacts.file(...).publish()` (≤8 files/op). Models only from the
curated catalog (`search_assets` → `import_asset`). Show with `scene_builder_3d_show_scene`.
