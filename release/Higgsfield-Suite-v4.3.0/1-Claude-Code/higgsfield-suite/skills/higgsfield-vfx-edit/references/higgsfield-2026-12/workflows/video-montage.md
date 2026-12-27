# Video Montage (`/video-montage`) — digest

Source: `/video-montage` + references `subtitles`, `caption-clearance` (read 2026-12-13). Other refs: `ugc-captions`, `website-captions`, `faceless-captions`.

## Scope
Finished-file edits: assemble existing clips into a finished video, add/change a soundtrack, and **own all speech-caption production** (transcription, authored-word alignment, placement, burning, caption QA). Not for: text-only subtitle translation/correction, transcription/SRT/VTT delivery alone, analysis, native Higgsedit projects / motion graphics (-> `/video-editing` + motion-craft), generative edits.
- Preserve the original clean master; a follow-up "translate the words" is a text task, not a re-render.

## Runtime contract
- Only tools of the current MCP host. Native elicitation if available, else one concise chat question.
- Local attachment: `media_upload_widget` (Apps UI) or `media_upload` -> PUT -> `media_confirm`. Authorized HTTPS image URL -> `media_import_url` first (generation inputs never get raw URLs).
- All ffmpeg/Python/downloads/transcription/assembly/uploads through `sandbox_exec`; scripts at `${HF_WORKFLOWS}/video-montage/scripts/`.
- Sandbox outputs: `media_upload` BEFORE the producing `sandbox_exec`, PUT in the same command, `media_confirm` only after HTTP 200.

## Assembly & soundtrack rules
- ffprobe every source. Preserve requested order, source resolution, aspect, timing. **Default hard cuts; no transitions unasked.**
- Matching codecs/dims/fps/audio: ordered concat manifest + ffmpeg concat demuxer with stream copy. Otherwise normalize only what's needed; keep A/V sync; inspect cut boundaries.
- Verify duration, streams, first/last frames, every join — never claim success from exit code.
- Music change: preserve speech, mix/duck for intelligibility, trim music to measured edit. Don't add music unrequested.
- Captions only after the clean edit is complete. Return one confirmed finished video; disclose any unverified stage.

## Subtitles pipeline (4 mandatory steps)
Routes: faceless clean master; finished sandbox video; user local video (upload); remote video (download in sandbox).
1. **Transcribe on the cleanest audio**: per-block voice files + assembler sidecar (best) > separate narration.wav > mixed video with `--mixed --language xx` (band-passes voice). `audio_to_captions.py ... --srt caps.srt [--script script_manifest.json]`. With authored text, `--script` is mandatory: Whisper is only the clock, words come from the script (brand names/numbers spelled right). Defaults: Whisper `small`, VAD on, ≤5 words / ≤32 chars per caption. Backend: OpenAI STT only if a key already exists, else local faster-whisper.
2. **Verify transcript** (hard gate): similarity <0.90 -> re-run with `--per-block` or model `medium`; spot-check start/middle/end cues (constant offset = wrong audio source; growing drift = bad alignment).
3. **Burn one look**: `subtitle_paper_burn.py --style paper|bold [--no-outline] [--font-key tiktok|caveat|patrick|marker|montserrat|anton]` or `burn_caps_clean.sh` (ffmpeg/libass). `paper` = torn cream paper scrap, handwritten; `bold` = ALL-CAPS white thick black stroke, one fitted size, ≤2 balanced lines, bottom inside safe zones (portrait: bottom 16.7% H, sides 11% W; landscape 17% / 7.5%); `clean` = slim white caps, thin outline, bottom ~12%. UGC-natural variant: `--no-caps --single-line --stroke-frac 0.045` + `--max-words 4`.
4. **Verify the burn**: duration within ~1 s; audio within 0.2 s of video; `caption_words == words`; inspect ≥2 frames at cue midpoints. Keep the clean master immutable; retries start from it.
- Hard rules: timings ONLY from Whisper on actual audio (script supplies words, never times); never ship unverified transcript; captions small (≤5 words/≤32 chars), bottom, never over the subject; styling = flags only; no animations, emoji or karaoke; never block delivery on captions (fallback = deliver unsubbed and say why); no hand-rolled ffmpeg burns.
- Fonts: run `fetch_fonts.sh` in the same sandbox command. TikTok Sans, Montserrat, Anton, Caveat cover Latin+Cyrillic; PatrickHand & PermanentMarker have no Cyrillic.
- Look question (interactive, no look given): TikTok caps (rec, `bold --font-key tiktok`) / Heavy impact caps (anton) / Clean geometric caps (montserrat) / Handwritten torn paper; then outline (rec) vs no outline. Headless default: `bold --font-key tiktok` with outline.
- `.srt` cannot be uploaded (backend whitelist) — don't promise it.

## Caption clearance (standalone & UGC captions)
- After transcription: `caption_evidence.py prepare` -> inspect ALL contact sheets (samples ≤0.25 s apart incl. cue edges) -> write `protected_regions.json` (whole faces incl. mouth/chin, product labels, tutorial step labels, hooks, baked text) covering every caption interval.
- `caption_regions.py prepare` -> review clean / boxed / **unprotected** views per sample (escaped fingertips, labels...) -> `region-review.json` -> `caption_regions.py verify` -> receipt.
- Budget per clean source: ≤2 maps, ≤2 render attempts; first render freezes the map. Never shrink boxes after a failure. At exhaustion return `caption_incomplete` with the clean master.
- Default burn: compact white outlined text in original case, no plate, no animation: `subtitle_paper_burn.py --style bold --no-caps --font-key montserrat --stroke-frac 0.045 --profile safe --protected-regions ... --region-review ...`. UGC: `--font-key metropolis --fontsize-frac 0.02604 --stroke-frac 0.12` (~50 px at 1920 h, ≤2 short lines).
- Placement: prefer low, else upper safe area; keep top 10%, bottom 17% (portrait) and side margins clear; never cover a face; don't add blank panels/crop/change aspect. New scene prompts should leave a compact plausible text location (never an empty half-screen).
- Min font size 2% of frame height (≥14 px); re-chunk instead of shrinking.
- Final: `caption_evidence.py prepare` on the burned MP4, review every sheet, `verify` -> receipt. Return receipts, SRT, map, clean source with the finished video.

## Unlim
Standard opt-in `use_unlim` policy (only when user explicitly asks; send flag, backend decides; stay inside "Unlim configs" rows; assembly/transcription never take unlim).
