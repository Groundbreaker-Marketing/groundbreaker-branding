# Groundbreaker Marketing video-machine run log

One entry per project, newest first. This is the client half of the SOP; the rules and the
engine lessons live in `documentation/ads-workflow-SOP.md` in the video-machine repo. Fill this
in at the end of EVERY project (ad-machine SOP step 7): what worked, what broke, what the agent
misunderstood, what was done by hand. A producer who cannot push to the engine repo puts engine
lessons under "For the engine"; whoever maintains the engine ports them into the SOP.

### 2026-11-09 mountainside-testimonial round 2 (Josh's notes: centering, left-speaker-only audio, dull audio; NOT uploaded)
Details and the A/B numbers: `projects/active/2026-11-08-mountainside-testimonial/07_notes/REVIEW.md`, "Round 2".
- Worked: John (and Max) centered in a tracked medium close-up, AI-upscaled with `podcast/upscale.py` (3.5 to 4.2x crops of a
  1080p two-shot); Ashley's questions on the two-shot open three sections; each speaker's own mic in both ears with a voice
  chain sized from the mic's measured highs; every file re-rendered, all kit audits and the Meta gate pass.
- Broke: the Resemble Enhance venv and pip install needed an approval an unattended job cannot get, so the A/B sample 3 is
  ffmpeg's harmonic exciter, not the model. The long-cut B-roll planner let 17 s of one picture through when the two-shot
  inserts did not count as picture changes (fixed). The brand-terms caption fix missed "John" (lowercase in Ashley's question).
- Agent misunderstood: nothing flagged (nobody available to ask).
- For the engine: video-machine PR #97 (merged): `dialogue/` package, selects.json `"audio"` map, `podcast.upscale --fps`.
  Next: a 16:9 long-form path in meta_ad so the project scripts (`build_long.py`, `framing.py`, `prep_close.py`) are not copied per client.
- Git: as in round 1, the project files in this repo were not committed by the unattended run.

### 2026-11-08 mountainside-testimonial (John Vandervalk, Mountainside ER+: VSL, Meta ads, website clips; NOT uploaded)
Josh asked, unattended on the Mac Mini, for first drafts from the 2026-10-28 on-site shoot (32 Sony files,
1080p): a 16:9 video sales letter, 4 to 6 Meta ads, website testimonial clips and an employee clip.
Review notes: `projects/active/2026-11-08-mountainside-testimonial/07_notes/REVIEW.md`.
- Worked: 3:17 VSL, 6 ads in 9:16, 4:5 and 1:1 (all kit audits and the Meta gate PASS, copy lint PASS), a 71 s
  website highlight, 3 topic clips, Max's clip. Face-tracked working crops per interview clip (the sit-down is a
  wide two-shot, so the kit's own face tracking was not usable); B-roll cutaways over every jump cut; end card.
- Broke: (1) hook and body pieces cut from one passage overlapped by about 0.2 s and repeated audio at the join:
  contiguous passages are now one piece. (2) The kit transcribes the cut with `small` for the captions and invented
  a first word ("But", "And"); transcribe with large-v3-turbo and drop an unscripted low-probability first or last
  word (`06_scripts/tools/prep_words.py`). (3) large-v3-turbo word starts can run 0.6 s early on a long stretched
  word ("after"): a piece took 0.7 s of dead air; pinned with explicit `in`. (4) The kit audits flagged the end card
  (frozen frames, dead air) and the cutaways (crop shift): audits now run before the card and skip cutaway stretches.
  (5) Linear loudnorm left a true peak of +4 dBTP on two ads: a limiter follows it. (6) A build hung on a local
  whisper pass and left a corrupt cached stage file once; the engine discards a corrupt cache on the next run.
- Agent misunderstood: nothing flagged by the user (nobody was available to ask).
- Done by hand: picked the angles, selects and hooks (Josh's go-ahead stood in for the STOPs); wrote the cards (Pillow),
  the VSL builder (`06_scripts/tools/build_long.py`) and the per-clip crop tool (`crop_tracks.py`).
- For the engine: video-machine PR #96, merged (new kit stages `broll` and `endcard`, `--seams` on
  audit-visual, audits before the card, the limiter, `06_scripts/extras.json`). Automate next: the face-tracked crop for
  wide two-shots, and a `meta_ad` long-form (16:9) path so the VSL builder is not project scripts.
- Git: the notes, scripts, copy and `brand.json` caption terms of this project were NOT committed by the unattended run
  (git in this repo needed an approval); they are on disk in this folder, ready for `flow save` and `flow ship`.

### 2026-10-16 ashley-shorts-oct-2026 (Ashley's own teleprompter Shorts, first batch)
- Worked: 75 scripts (content-machine reels/clients/groundbreaker/batches/2026-10-16.json) read off the
  Elgato Prompter (Camera Hub, five 15-script sessions) into one 58:25 Zoom cloud recording (meeting
  6620561605, 1280x720). podcast.zoom pull, then `reels.build --scripts` (first run of the batch-file
  path, video-machine #40): 57 of 75 matched, 51 rendered (1080x1920, -14 LUFS, crop on her face) and
  pushed with `opsboard push-shorts` to the Ops Content Review tab as batch ashley-shorts-2026-10-16
  (Ops id 34, all needs_review, no publish_at yet). Nothing touched Liam's FnD Review tab.
- Ashley's notes out loud: cut 14 on camera, skipped 8 (content-machine batches/2026-10-16-notes.md).
  Of the 57 matched, 37/51/56/70 are her on-camera cuts and 40/71 are held (her "septic client"
  ad-lib was about HVAC clients): all six `dropped` + `locked` in shorts.json.
- Done by hand: title line breaks on 04, 18, 30, 31, 66 (wrap() split "2 / months", "7:01 / AM"),
  locked. Caption footer: social.copy_rules FAILs "groundbreakermarketing.com" in any form as a brand
  misspelling, so the footer ends "Groundbreaker Marketing" (content-machine #37).
- First push --apply printed the plan but Ops had no batch afterwards; a second --apply created it
  (id 34) with all 51 items. Idempotent, so re-running is safe; check `opsboard status` after.
- For the engine: reels.build `wrap()` should not split a number from its word or "AM"/"PM" from the
  time; copy_rules should exempt a domain name from the brand-terms check.
- Review round, same evening: Ashley found the opening of #73 caught the end of the previous script
  ("hours"), then flagged #1 (a false-start "A" 8 s before the real take). A scan of all 51 found 10
  with the same stranded first word (01, 03, 25, 34, 41, 42, 44, 62, 63, 73): whisper stamped it
  right after the previous script's last word, seconds before it was spoken. Fixed by starting on
  the second word with the pair in the caption, locked, re-rendered and re-pushed (v2). Engine fix:
  video-machine #42 (`unstrand`; trim_start now re-renders). Same issue on Kim's birthing-gloves
  (2026-10-14 project): trim_start 0.82.
- 2026-10-19, million-views (Kim's episode): Ashley asked for clips of Kim's viral reels in it. Found on Kim's own
  TikTok @turnerseptic (linked from turnersepticservices.com): 7331828278770011434 "Septiiiic Truck" (2024-02-04,
  242.6K views, the "Mercedes" trend) and 7665766899061427487 water-facility POV (2026-07-23, 1.0M views).
  yt-dlp into 03_selects/broll/ (git-ignored); three `broll` cutaways (Kim's own shots only, never the original
  trend creator's); the water-facility clip zoomed 1.55x so its burned-in text clears our captions. Ask Kim
  before it posts: it is her content.

### 2026-10-06 podcast-episode (first Zoom podcast episode + 15 Shorts)
- Worked: podcast.zoom pull of a 30-minute personal-room recording (two parts); podcast.transcribe
  (large-v3-turbo, ~0.7x real time); podcast.episode built a 25:15 episode from 26:44 (61 fillers,
  22 stammered repeats, 4 talking-through-it phrases cut; -16.1 LUFS; MP3, SRT, chapters). 15
  Shorts 32 to 51 s from the same transcript; copy lint clean; audit-audio and audit-captions PASS
  on all 15. Delivered to Drive Podcast/Solo Episode - Publish Your Prices (Oct 6 2026) with a
  review doc of titles, descriptions and chapters.
- Broke: Zoom returned 404 on every download until the whole meeting finished processing (about
  8 minutes). A flat 104-term select expression crashed FFmpeg's parser ("Cannot allocate memory");
  nested as a balanced tree it works. A zero-length caption event (two words with one timestamp)
  made FFmpeg drop the lower third for the entire episode; caught on the review stills, fixed in
  both builders, episode and 3 clips re-rendered. Shell expansion ate "$500" in a chapter title.
  audit-visual FAILs 11 clips on Zoom's own 0.3 to 0.7 s picture holds (in the source, not the cut).
- Agent misunderstood: first read part 2 as a continuation; it was a full retake (part 1 unused).
- Done by hand: show name captioned WEQ from Emma's 10-06 email (Whisper heard WEC); title of the
  car-shopping clip says "five new drivers" since the ages were not stated.
- For the engine: turn on Zoom HD + "optimize for 3rd-party editor" before the 10-14 taping.
- v2 the same evening (Ashley: "a little too aggressively edited for ums and pauses, it gets cut
  off and awkward in a few places"; AI upscale look approved): measured 91 of 103 episode joins and
  77 of 88 Shorts joins in sound. Rebuilt with podcast/cutpoints.py (video-machine#13): ums and
  stammers cut only where the sound dips 25 dB both sides (17 of 61 ums), pauses up to 1 s kept,
  cuts placed by real voice edges. Episode 26:09, 27 joins, none in speech. Shorts: glued trims
  restored and hidden from captions, a few boundaries moved by hand (google-ai-calls lost its
  "first client" ending; description updated). Source AI-upscaled to 1080p (63 min). v1 kept in
  Drive under "v1 (first edit)". audit-visual "frozen" flags on 12 clips checked: no hold over
  4 frames; low motion after the upscaler removed compression noise.
- v3 2026-10-07: Ashley found the full AI look too strong ("about half way"; the editing itself
  "is great"), then loved half strength. Source = zoom-144723-ai50.mp4 (podcast.upscale --strength
  0.5, video-machine#15), same cut. Drive: main files = half AI; v1 and v2 (full AI) under
  "Older versions". Half strength is now the engine default.

### 2026-10-05 day-hooks (first organic Shorts)
- Worked: Zoom API pull (S2S app "GBM Recordings") of 11 takes recorded from the end-of-day hook
  scripts; 5 Shorts built with shorts.build (framed layout), copy lint clean, audit-audio and
  audit-captions PASS on all five.
- Broke: Zoom cloud recordings are 640x360 (no HD setting on), so a full-screen 9:16 crop looked
  soft; framed layout chosen by Ashley. Zoom froze the video 2.5 s mid-sentence in take 153052, so
  that sentence was spliced from take 152806. A 0.6 s freeze remains in the first second of
  lifetime-value (single take); two 0.36 s hitches mid-clip in smaller-map and are-you-staying.
- Agent misunderstood: nothing flagged yet.
- Done by hand: Ashley picked the layout, cut "Google headquarters in San Francisco" (Google's HQ
  is Mountain View), kept the "comment value" CTA (she sends the follow-up), confirmed the pump-truck
  client is OK with the clip.
- For the engine: whisper starts the first word early; build now trims to the first sustained voice.

### 2026-10-22 nowra-booth-ad (Meta ad, geofenced at NOWRA)
Ashley's iPhone take (IMG_0293.MOV, 74.6 s) inviting NOWRA attendees to booth 304 for the free
playbook or a personalized audit. Her ask: trim the start and end only, one smooth take, captions,
preview, then a geofenced ad in GBM's own account set up the way VibraWaste's NOWRA run was.
- Worked: one piece with explicit in/out (1.38 to 73.35 s) so nothing in the middle is cut; 72.0 s
  master, captions from a large-v3-turbo transcript of the cut, every kit audit and the Meta gate
  PASS on 9:16, 4:5 and 1:1, -14 LUFS. Upload dry run clean (410K to 483K people in the 5 miles);
  blocked only on copy approval.
- Broke: iPhone HDR footage (spatial audio track, HLG, Apple side data); fixed with an SDR working
  copy, IMG_0293-sdr.mp4. Recipe in video-machine's SOP (PR #51).
- Agent misunderstood: nothing yet ("Don Dominoes" = Jon Jouvenaux, VibraWaste).
- Done by hand: the SDR working copy; brand.json got GBM's ad account, Page and Instagram IDs
  plus "Groundbreaker" and "QR" caption terms.
- Ashley approved the video, copy and greeting as is ("it's perfect") and changed one thing: run
  Sunday through Wednesday, the whole conference, not expo hours only (Jon's too). Window now Sun
  10-25 12:00 am to Wed 10-28 11:59 pm MDT, $10/day.
- PUBLISHED 2026-10-22 at her ask, after reading every object back and 8 placement previews:
  campaign 120252401477540374, ad set 120252401584380374, ad 120252401938450374 (creative
  2116946749182205, multi-advertiser OPT_OUT, greeting intact). Ad was IN_PROCESS (Meta review) at
  publish; the ad set's start time holds delivery until Sunday.
- Broke: the 113 MB master got HTTP 413 from graph.facebook.com; uploading to
  graph-video.facebook.com worked (fixed in video-machine #53). A video still processing does not
  show in act/advideos, so a re-run right after a manual upload doesn't find it yet.

### 2026-12-09 winter-google-ads (Meta ads, cold-weather states, Zoom-only CTA)
Ashley's four iPhone takes (IMG_0521, 0524, 0530, 0532) pitching Google Ads to septic owners for
the winter slowdown, with Cobra Septic as proof. Her ask: Facebook ads at $100/day, ACQ style like
FnD, colder-weather states, a VSL script, and one Zoom call as the only CTA ("I don't want to do a
phone call").
- Worked: one selects.json across all four takes (per-piece `source`, `extra_transcripts`):
  4 angles (bleed-out, lay-off-crew, best-ones-back, take-control), 6 variants of 29 to 47 s, one
  ad set, 27 cold-state region keys, pixel 1233993797733750 optimizing for SCHEDULE. Copy lint
  PASS on all six after rewording two cross-variant repeats. Upload dry run clean: GBM account and
  Page, 91M to 107M people, every object PAUSED.
- Funnel built for the Zoom-only ask: groundbreakermarketing.com/winter/ (website PR #203, held)
  sends to the Ops survey `?from=winter`, which shows a stand-alone "Book your Zoom call" page and
  returns the booking to /winter/booked/ (ops-dashboard PR #283, live 2026-12-09). The booked page
  fires Meta Schedule once per booking, for visitors who accept cookies only.
- VSL script (4:54 plus a 75-second cut, Ashley presents, CTA one Zoom call):
  https://claude.ai/artifact/9M4XyYMCmwYdDajHAt6nn9
- Broke: the small whisper model misheard "Septic" (large-v3-turbo fixed it). Take 0524 opens with
  mouth sounds before the first word, so both lay-off-crew ads failed audit-audio with 480 ms of
  dead air; fixed with an explicit in-point (0.88 s) on hook h2. Captions wrote the Cobra numbers
  three ways ("173 000", "$173 ,000", "$173K"); brand.json caption_fixes now forces "$173,000",
  "$8,000" and "13-month-old".
- Agent misunderstood: nothing so far.
- Done by hand: HDR to SDR working copies of all four takes; brand.json brand term "Cobra Septic".
- Held for Ashley: copy approval; Meghan's OK to name Cobra Septic and the exact November 2025
  figure ($8,000 was an "I think"); three ads say "we only work with septic and excavation" out
  loud while non-septic clients remain (written copy, page and VSL say "specialize").
- For the engine: in SOP (video-machine PR #128).
- 2026-12-10: Meghan said yes to naming Cobra Septic and using its numbers, and corrected them:
  $15,000 in November 2025 and $168,000 in November 2026 (a drain field job slipped to December
  for weather). Ashley asked for the copy and the captions to say those numbers, so copy.json and
  brand.json caption_fixes now carry $15,000 and $168,000, and all six ads were rebuilt. The
  audio still says "eight thousand" and "173 thousand": captions and sound disagree until those
  lines are re-recorded or cut.
- 2026-12-10: Ashley: "There should be 4 videos, not 6." The six hook x body remixes were
  replaced by one ad per take, each take whole from first word to last (IMG_0521 bleed-out,
  IMG_0524 lay-off-crew, IMG_0532 best-ones-back, IMG_0530 take-control), 56 to 73 seconds.
  Lesson: when the producer hands over finished takes, ask before remixing them; the default for
  a founder's complete takes is one ad per take.
- 2026-12-11: Ashley: "upload them paused as they are." She approved the copy as written and the
  takes as recorded, so they keep the spoken old numbers, the spoken "only," and the 69 to 73
  second lengths. All four were uploaded PAUSED to act_500271296306142: campaign
  120253285834030374, one $100/day ad set 120253285834440374 (Facebook and Instagram only,
  Schedule pixel event, 9:16 files), and four ads with multi-advertiser ads opted out. Read back
  from Meta: every object PAUSED; two ads pending review, two still processing video. IDs are in
  08_docs/upload_manifest.json. Going live waits for Ashley to say so by name.

### YYYY-MM-DD <project>
- Worked:
- Broke:
- Agent misunderstood:
- Done by hand:
- For the engine:
