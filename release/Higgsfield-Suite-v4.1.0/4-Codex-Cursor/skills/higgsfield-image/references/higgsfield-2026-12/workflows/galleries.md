# Preset galleries — summary (names only)

Source: `get_presets` (read 2026-12-13): source `marketing_studio` (no category, limit 30), source `viral`
(limit 30), source `soul` (limit 30). Browsing only — nothing executed. Browsing never authorizes
`execute_preset`; for Soul styles the item `id` is the `style_id` for `generate_image` /
`generate_image_batch` with `model:"soul_2"` (never `execute_preset`; a style can combine with
`soul_id` but not with medias/image references).

## Marketing Studio (`source:"marketing_studio"`) — 649 templates total

Categories: `all`, `motion` (Motion), `product-shot` (Product shot), `effects` (Effects).
Template `type` values seen on the first page of 30 (the feed interleaves them):

| type | Preview | Examples (first page) |
|---|---|---|
| `product_shots` | image | Ice Cube Hover, Linen Lid Lift, Off Kilter, Pistachio Void, Buried in Ice |
| `product_shots_people` | image | Chilled Can, Brushed Tin, Golden Dew, Emerald Pajamas, Sky High Chili |
| `hypermotion` | video | Monospace Callouts, Wheatpaste Wall, Green Tea Macro, Claymation Storm, Slow ambient |
| `mixed_media` | video | Pixel Block Yard, 90s Bedroom CRT, Halftone Street Collage, Pink Balloons, Pastel Float |
| `2d_motion` | video | Pastel Shape Choreography, Retro Starburst Orbit, Storybook Page Turns, Fashion Editorial Reveal, Music Zine Collage |
| `saas_motion` | video | Echo Wave, Ink & Ribbon, Vibrant Carousel, Acid Graphic, Nova |

Routing per MCP server: `/product` -> category `product-shot`; `/motion` -> category `motion`;
generic Marketing Studio / UGC / ads / posters / marketplace -> `show_marketing_studio_v2`.

## Viral (`source:"viral"`) — 87 presets total

The response came back with category `effects` (same category list as Marketing Studio). All items
are `kind:"chain"` with video previews. First 30 names:
Floating fall, Vanish, Eyes in, Cutout, Wild ride, Lidar transition, Smash and grab, Incline, Clones,
Infinite clones, Selfception, Act natural, Monster dab, Street colossus, World morphing, Studio slide,
High flip, Lacewalker, Burning man, Melting, boarding pass, Frozen in motion, Architecture wave,
Scrapbook collage, Stop world, Agamemnon, Earth zoom, Ink Riot, Fallen angel, Bullet time.

Rough types (from descriptions): surreal body effects (Vanish, Melting, Burning man), clone/duplication
(Clones, Infinite clones, Studio slide, Selfception), camera moves/transitions (Eyes in, Wild ride, High
flip, Earth zoom, Bullet time), world/gravity warps (Incline, Lidar transition, World morphing,
Architecture wave), scale illusions (Street colossus, Lacewalker, Monster dab), time freeze (Act
natural, Frozen in motion, Stop world), product reveals (Floating fall, Smash and grab), layouts/collage
(Cutout, Scrapbook collage, Ink Riot), split-screen art recreation (Fallen angel), cinematic reveal
(Agamemnon), travel/outfit transition (boarding pass).

## Soul 2.0 styles (`source:"soul"`) — 33 total (single category "Soul Styles")

First 30 (user's own custom presets would be listed first; none appeared):
General, Warm ambient, Y2K studio, Swag era, Theatrical light, Y2K street, Flash editorial,
Old smartphone, Street photography, Retro BW, Asian nostalgia, Surreal solarization, Subtle flash,
Digital camera, Siren, Mystique city, Candy pop, Double exposure, 2000s band, Frutiger aero, Drain,
Extraterrestrial, Editorial street style, Nature light, New Indie, Underwater, 80s horror,
Disposable camera, Neutral pastel film, Warm vivid film.
(3 more on the next page, not fetched.)
