# Studio skills


- [Paisa Card](PAISA.md) — date-stamped currency conversion estimates. Source: [fawazahmed0/exchange-api](https://github.com/fawazahmed0/exchange-api), CC0-1.0.


- [JSON Field Picker](JSON-FIELD-PICKER.md) — bounded, offline field selection; inspired by [jqlang/jq](https://github.com/jqlang/jq).


- [Web Link Reader](WEB-LINK-READER.md) — public HTTPS text only; inspired by [MCP Fetch](https://github.com/modelcontextprotocol/servers/tree/main/src/fetch).


- [Local Memory Recall](LOCAL-MEMORY-RECALL.md) — read-only approved notes; inspired by [MCP Memory](https://github.com/modelcontextprotocol/servers/tree/main/src/memory).


- [Kitab Finder](KITAB-FINDER.md) — book discovery via [Gutendex](https://github.com/garethbjohnson/gutendex) and [Open Library](https://openlibrary.org/dev/docs/api/search).


- [Padhai Quiz](PADHAI-QUIZ.md) — [Open Trivia DB](https://opentdb.com/api_config.php), CC BY-SA 4.0.


- [Morning Brief](MORNING-BRIEF.md) — [Open-Meteo](https://open-meteo.com/en/pricing) and [Paisa Card](PAISA.md).


- [Topic Research Card](TOPIC-RESEARCH-CARD.md) — evidence card using [Web Link Reader](WEB-LINK-READER.md), inspired by [MCP](https://github.com/modelcontextprotocol/servers).


- [Passive Reverse Engineering](PASSIVE-REVERSE-ENGINEERING.md) — read-only website, media and code inspection; [ffprobe docs](https://ffmpeg.org/ffprobe.html).


- [Roman Urdu News Digest](ROMAN-URDU-NEWS-DIGEST.md) — public reporting via [Web Link Reader](WEB-LINK-READER.md); credit original publishers per item.


- [News QR](NEWS-QR.md) — static public article QR via [goQR.me](https://goqr.me/api/).


- [Namaz Card](NAMAZ-CARD.md) — [AlAdhan API](https://aladhan.com/prayer-times-api) and [terms](https://aladhan.com/credits-and-terms).


- [Video Style Blueprint](VIDEO-STYLE-BLUEPRINT.md) — video companion to [Passive Reverse Engineering](PASSIVE-REVERSE-ENGINEERING.md); [ffprobe reference](https://ffmpeg.org/ffprobe.html).
- [Video Shot Boundaries](https://ffmpeg.org/ffmpeg-filters.html#scdet) — use FFmpeg’s free local scene detector to propose hook cut points: `ffmpeg -i input.mp4 -vf "scdet=t=15,metadata=mode=print:key=lavfi.scd.time" -an -f null -`. Treat timestamps as candidates; review for flash, dissolve, and camera-motion false positives before editing. Source: FFmpeg project; synthetic hard-cut/no-cut smoke test: [.github/workflows/video-shot-boundaries.yml](.github/workflows/video-shot-boundaries.yml).
- [Professional browser 3D game development](PRO-3D-GAME-DEVELOPMENT.md) — Three.js engine, PBR materials and lighting, effects, sound, visual polish, cannon-es physics and controls, and CC0 asset intake.

## 3D Game Skills — Batch 2

- [Shader and VFX authoring](PRO-3D-GAME-SKILLS-BATCH-2.md#shader-and-vfx-authoring) — Studio original.
- [Seeded procedural terrain](PRO-3D-GAME-SKILLS-BATCH-2.md#seeded-procedural-terrain) — Studio original.
- [Browser save with localStorage](PRO-3D-GAME-SKILLS-BATCH-2.md#browser-save-with-localstorage) — Studio original.
- [Game feel and accessibility](PRO-3D-GAME-SKILLS-BATCH-2.md#game-feel-and-accessibility) — Studio original.
- [Multiplayer basics without paid infrastructure](PRO-3D-GAME-SKILLS-BATCH-2.md#multiplayer-basics-without-paid-infrastructure) — Studio original.

## Upstream skills with acceptance fixtures

- [Verification Before Completion](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md) — Jesse Vincent / obra (Superpowers), MIT. Require fresh evidence before claiming success; the fixture rejects stale green evidence after a fresh failure.
- [Frontend Design](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/frontend-design/SKILL.md) — Anthropic, Apache-2.0. Design to the brief; the browser fixture checks compact and desktop layouts, overflow and keyboard access.

## Professional 3D systems

Studio originals. The [five-job Actions workflow](.github/workflows/3d-systems-acceptance.yml) runs deterministic reference models. Validate rendering and performance separately in the target engine and scene.

- **Enemy AI — patrol, chase, search:** Use navmesh waypoints for patrol, line-of-sight plus range for chase, then last-known position and a timeout to resume patrol. Separate perception from path following; expose state and path debug overlays. Test lost line of sight, invalid paths and timeout transitions.
- **3D particles and VFX:** Choose world or local simulation space deliberately. Pool emitters and cap simultaneous particles, expire old particles, and reset reused state. Profile transparency overdraw and compare effect readability in a crowded scene.
- **Animation systems:** Set skeleton and root-motion ownership, blend idle and locomotion by speed, then apply foot IK after blending. Verify blend endpoints and normalized weights, and inspect clips in-engine for foot sliding and transition pops.
- **Day/night lighting and baked GI:** Wrap the cycle across midnight and vary direct sun, sky and exposure smoothly. Use baked indirect light for static surfaces and probes for moving meshes; avoid baking a strong noon direct-light contribution into a scene that must also look correct at night. Inspect dawn, noon and night in the target scene.
- **LOD and optimization:** Select by projected screen size, use hysteresis to prevent flicker, and lower triangle counts progressively while preserving silhouettes. Capture CPU/GPU frame times along a consistent camera route on target hardware; tune LOD, shadows and culling from measurements.

## 3D racing presentation and timing

Studio originals. Run [the five acceptance jobs](.github/workflows/3d-racing-presentation.yml) for reference math and event behavior, then validate in the target engine.

- **Engine audio synthesis and mixing:** Drive oscillator or loop pitch from RPM and firing cadence; blend load, exhaust, tire and wind layers using smoothed gains. Use a separate gain bus for checkpoint/start-gate cues, trigger cues on state edges, and reserve headroom. Check idle-to-redline sweeps, repeated gate contacts and cue audibility under a full mix.
- **3D rain and fog:** Bound camera-local rain particles and blend fog by view distance; vary wetness on materials independently of particle count. Use weather quality tiers and preserve checkpoint silhouettes in dense fog. Profile worst-case overdraw in-engine.
- **3D minimap and HUD:** Project X/Z positions relative to the player, rotate by heading only in heading-up mode, and clamp markers to safe areas. Show lap, split and checkpoint state independently of frame rate. Check both map orientations, narrow layouts and text readability.
- **Ghost replay and race timing:** Capture poses at fixed simulation ticks, interpolate for display and version track/replay data. Measure splits with monotonic ticks, accept checkpoints in order and suppress repeats. Ghost playback must not collide or affect the timer.
- **Cutscene and cinematic cameras:** Author 3D position and aim tracks on an explicit timeline, ease moves, use deliberate cuts, and expose skip/reduced-motion controls. Restore the gameplay camera and input on both skip and completion. Inspect occlusion and framing in-engine.

## EMBER/RIDGE — 3D racing systems

Studio originals. [Five executable checks](.github/workflows/ember-ridge-3d-racing.yml) validate reference models, not target-device performance or engine integration.

- **Vehicle physics and drift tuning:** Use fixed physics ticks. Start with tire contact and spring/damper telemetry per wheel, clamp normal force at zero, then apply longitudinal and lateral tire forces within a combined grip limit. Track front-to-rear load transfer under braking and acceleration. For an arcade drift, tune slip-angle response and rear grip progressively, preserve steering recovery, and log dry/wet skidpad runs before adjusting assists.
- **Collision and damage:** Use swept collisions for fast motion and separate contact response from damage. Deduplicate impact events by contact pair and physics tick; use a low-impact dead zone, cap damage per event, and clamp health. Reproduce barrier grazes and head-on impacts at different physics step rates.
- **Seeded tracks, turns and gates:** Build a deterministic centerline with bounded turn angles and spacing, smooth it before meshing, and place forward-facing gates by distance along the finished route. Validate drivable width, intersections, spawn and finish clearance, and ordered progression; reject invalid seeds rather than moving gates at runtime.
- **Post-processing:** Apply thresholded HDR bloom, bound motion blur, and keep chromatic aberration subtle and off the HUD. Offer reduced-motion or disabled effects and test fast turns, dark scenes and checkpoint legibility on the smallest target display.
- **Mobile performance:** Profile draw calls, mip-inclusive texture memory, CPU/GPU frame times and thermal behavior on a repeatable race. Use instancing for repeated props, compressed textures with the right mip levels, and quality tiers. The fixture's 100 draws, 64 MiB and 60 FPS are example budgets, not measured targets for the game.

## EMBER/RIDGE — 3D racing gameplay

Studio originals. The [five-job workflow](.github/workflows/ember-ridge-gameplay.yml) tests deterministic reference rules; validate handling, AI and UI separately in the target engine.

- **Rival drivers:** Follow a spline with curvature-based lookahead and braking targets. Use a bounded, optional pace adjustment rather than teleporting; disable it for competitive time trials. Attempt a pass only with predicted clearance, abort when the lane closes, and blend back to the racing line.
- **3D traffic:** Use a directed lane graph with speed limits and a forward gap target. Reserve both forward and rear clearance before changing lanes; yield when blocked. Spawn outside the visible gameplay region and test merges near junctions and sharp bends.
- **Career and progression:** Record a unique result ID and award points once. Define cars and tracks as data-driven unlock thresholds; save progress with a versioned schema. Test duplicate completion, invalid rewards, and save/reload at unlock boundaries.
- **Surface grip variety:** Assign asphalt, dirt and wet/puddle friction profiles per wheel contact. Smooth transitions as tires cross a boundary; keep particles and sound tied to contact without altering physics. Calibrate wet and dirt braking distances in-engine instead of treating example coefficients as final.
- **3D game settings and pause:** Persist graphics presets and per-bus sound levels, validate stored values, and preserve mute. In a solo race, freeze simulation ticks, ghost playback and race timer while pause UI still accepts input; resume without a time jump. Keep online pause behavior separate.

## EMBER/RIDGE — 3D modes, offline install and languages

Studio originals. Run [five reference checks](.github/workflows/ember-ridge-modes-pwa.yml); these do not deploy the game or prove device installability.

- **Drift scoring:** Measure signed slip angle relative to vehicle heading and horizontal velocity. Award at fixed ticks only within angle and speed windows; use hysteresis at boundaries, cap the combo and reset on impacts. Show provisional versus banked points separately. Test mirrored drifts and frame-rate independence.
- **Stunts and jumps:** Derive launch from ramp geometry and vehicle momentum, simulate with fixed steps and count air time from takeoff until confirmed contact. Score landing once using speed along the ground normal and stability; distinguish hard and clean landings and test edge contacts.
- **Fictional arcade pursuit:** Give game rivals a track-following AI and expose a capped wanted meter. Advance the meter from authored arena events; reset it on the game’s cooldown objective. Keep chase/fail/escape UI states deterministic and make retries clear.
- **Installable offline 3D PWA:** Target only GitHub Pages. Build with project-relative URLs, a manifest with standalone display and 192/512 icons, and a scoped, versioned service worker. Precache the game shell, track and required assets on a first online visit. Test install and offline restart on actual devices from the Pages deployment before claiming support.
- **Roman Urdu and Hindi:** Provide a persisted language switch for Roman Urdu (ur-Latn) and Hindi (hi). Keep shared keys and placeholders consistent, update the document language attribute, use Devanagari-capable fonts and verify narrow HUD layout. Keep UI strings outside gameplay state and define a fallback for missing keys.
