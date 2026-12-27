# Higgsfield workflow: /higgsfield-enhance-video — digest (Kling 4.0 1:1 upscale)

Use for: take a 480p/720p draft (e.g. Seedance 2.5 draft) to 1080p while keeping it the
SAME footage. Not for prompt-free upscales (use `topaz_video` / `bytedance_video_upscale`).

## Known behaviour (tested Nov 2026 on nine 480p Seedance 2.5 drafts)
- Call `kling4_0`, `mode: video-edit`, `resolution: 1080p|720p`, `duration` whole
  seconds, aspect 21:9/16:9/9:16/1:1/auto, media `video_references`.
- **Input short side must be ≥720 px** (432 px drafts fail) → Lanczos pre-scale.
- **Parts ≤ ~15 s.** A 30 s pass drifted ~1 s mid-clip; two 15 s halves held.
- Output always **24 fps** (30 fps in → 24 out). 21:9 → 2200×940; 9:16 → 1080×1920.
- **Colour is not held** per shot (one shot 17 levels darker) → per-shot colour match
  back to source (luma percentiles + chroma mean/spread) brings gaps under 2 levels.
- **Detail needs words:** header must ask for "crisp native detail, no blur or
  softness"; a flat/log look is tone only, never soft detail.
- **Sound unreliable** → put source audio back.
- Prompt ≤ ~2,840 chars (header ~1,200 + block ≤ ~1,650).
- Cost (live quote 2026-12-13, Kling 4.0 `video-edit`, 15 s): 1080p ≈ 3.75 credits/s (56.25 per 15 s); 720p ≈ 2.5/s (37.5 per 15 s).
- Fidelity: SSIM 0.76–0.89 (avg 0.83); faces, logos, dialogue held on all nine clips;
  typical miss = a cut a few frames late. Kling accepted fight/fire footage FLUX refused.

## Steps (all in `sandbox_exec`, scripts in `$HF_WORKFLOWS/higgsfield-enhance-video/scripts`)
1. `prep.py <video> [--res 1080p] [--split …]` → parts, contact sheets, detected cuts,
   Whisper transcript, tone report, cost estimate.
2. Write a **timed 1:1 block** per part (read `/higgsfield-enhance-video/references/brief` (קובץ בשרת Higgsfield, נטען ב-get_preset_instructions) first): every shot
   with time range, camera move, acting beats, dialogue word-for-word in original
   language, every readable text spelled exactly, "no captions or subtitles" if none.
3. `build_prompt.py` → header + block per part.
4. Upload parts, `build_prompt.py --media 01=<id>` → `batch.json`.
5. Quote estimate, run `generate_video_batch`.
6. `jobs_wait`, `fetch.sh`.
7. `finish.py` → retime shots back onto source cuts (≤20 %), colour match, join,
   restore source audio; QA: report.txt (SSIM, cut offsets), grid.jpg, compare.mp4.
8. Deliver final + compare with output size, SSIM and credits.
Rules: describe what the video SHOWS (not intent); no camera/lens brands, film titles
or real names; re-run a part if length off >1 frame or a cut off >2 frames.
