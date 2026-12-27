# Video Editing Coach

Use with [Video Style Blueprint](VIDEO-STYLE-BLUEPRINT.md) for Studio video planning, editing, and review. This is an agent workflow, not weight training. Explicit instructions for the current video override project defaults; a one-off correction is not automatically a permanent rule.

## Plan and edit
1. Extract deliverable, audience, runtime, narration language, caption style, audio constraints and available assets. Make a beat sheet: time range, narration cue, shot purpose, map view, object motion, transition, and verification. Inspect references for pacing and visual intent; use only assets cleared for the intended use. Do not scrape training data.
2. For Earth Atlas, use the eight-map opening over roughly 4.4 seconds as a reference, not a quota for unrelated videos. Vary geography, scale and map treatment; keep the cuts readable, build toward a globe reveal, and time camera moves to narration. Compare two hook options on clarity and momentum before choosing.
3. Give every animated ship, current, cloud or tide a story purpose. Anchor it to map coordinates, check projection and occlusion, and preview the motion at normal speed. Keep overlays subordinate to what the narration explains. Distinguish illustrative movement from observed data.
4. When requested, use Urdu narration and the approved white captions with gold keyword and side rule for Earth Atlas. Compare cue count against the actual source, check for missing/overlapping cues, and inspect script shaping, contrast, sync and safe area on a phone. Do not add music unless requested. Do not infer music from ambiguous wording.

## Practice assignment — next run
Use the existing Earth Atlas project assets. Make two 12–15 second previews with the same narration and captions: A recreates the approved pacing; B changes the hook sequence and adds one motivated, map-anchored motion beat. If assets are missing, report which and produce a timed storyboard instead of claiming a render. Review both at normal speed on a phone-sized canvas. Record timestamps, the specific trade-off, and which version to use. Fix the weakest scored item and recheck before committing to a full render.

## Score and learn
Score each 0–2: hook clarity and variety; narration/camera sync; caption accuracy and readability; map and motion coherence; export quality. 0 = broken, 1 = usable with a fix, 2 = pass. Target 8/10 or higher, with no zero and no hard failures (missing requested audio/captions, added unrequested music, wrong geography, uncleared asset, or corrupt export). Verify duration, aspect ratio, audio presence, and playback at opening, middle, ending and render joins. Label unverified checks and never claim a render without a playable output. Owner feedback decides subjective quality.

After each review, record: date | clip and timestamp | observed issue | correction | one-off or reusable | regression check | result. Use project-approved tracking; keep private feedback out of public files. Promote a lesson to a reusable rule only after owner confirmation or repeat evidence, and run its regression check on the next edit. Example: unrequested music → remove track → confirm narration-only mix; reusable for this project unless the brief overrides it.

## Earth Atlas v7 delivery preset
- First ~4.5 seconds: eight distinct map shots; motivate camera movement with the narration. Use ships, current particles, drifting clouds, day-night line, pulsing city lights and tides where the narration calls for them.
- Default animated Style 5: white text, #FFD257 keyword, 3px side rule, 10px padding, black shadow, 9px upward entrance. system-ui, weight 900, font size 10.3% of caption-stage width, line-height 1, letter-spacing -0.06em, 320ms ease-out fade, 48ms stagger per line. Alternate: Style 1 Gold Extrusion, #FFD257 throughout.
- 9:16 at 1080x1920. Put disclaimers in the description only, not on screen. Include the channel end card. Publish the quality-first master on GitHub Releases only for requested full deliveries. No YouTube uploads.
- Split long renders into parallel Actions parts with identical stream settings. Stitch without re-encoding, then verify duration, dimensions and audio in Actions and inspect the joins. Fail on mismatches; do not publish a failed master.

## LESSONS log
For each video append: date | video/version | owner rating (pending until given) | timestamped feedback | what to fix next | regression check | result. Do not invent a rating. Start with the practice assignment above; save both previews, checklist scores, and the selected cut with its evidence. Use only free tooling and existing cleared assets, not Pixabay training data.
