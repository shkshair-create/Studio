## Boss briefing

- [Boss briefing: operating instructions and audio](./BOSS-BRIEFING.md)

# Studio skills

- [Narration Audio QC](.github/workflows/narration-audio-qc.yml) — advisory meter for integrated loudness, true peak and long quiet intervals. Pass a same-run artifact containing exactly one of narration.wav, narration.mp3 or video.mp4; it reports JSON without altering audio or publishing. Sources: [FFmpeg loudnorm and silencedetect](https://ffmpeg.org/ffmpeg-filters.html) and [EBU R 128](https://tech.ebu.ch/publications/r128).

- [WebVTT Editorial Sidecar and Readability Check](.github/workflows/robot-draft-finishing.yml) — exports timed English editorial cue titles without changing the video, rejects malformed, overlapping and overlong cues, and flags fast reading speeds. The Robot proof also calls the existing finishing workflow against a checksum-pinned, read-only draft asset. Source: [W3C WebVTT](https://www.w3.org/TR/webvtt1/).

- [Caption Styling Presets](.github/workflows/video-finishing-skills.yml) — Newsroom and Documentary ASS lower-thirds; validates cue timing and forbids control overrides. Source: [libass](https://github.com/libass/libass) and [FFmpeg](https://ffmpeg.org/).
- [Review Thumbnail Maker](.github/workflows/video-finishing-skills.yml) — extracts a source frame and adds a readable overlay; validates 1280×720 JPEG under 2 MB. Sources: [FFmpeg](https://ffmpeg.org/) and [Pillow](https://python-pillow.org/).
- [Draft Upload Preflight](.github/workflows/video-finishing-skills.yml) — checks byte cap, credits presence, format, stream duration, decode and digest; emits review artifacts only and never uploads publicly. Call the workflow with a same-run artifact containing video.mp4, captions.json (start/end seconds and text) and credits.md. Source: [FFmpeg / ffprobe](https://ffmpeg.org/ffprobe.html).

- [Resource Collection and License Gate](.github/workflows/signal-desk-footage.yml) — searches Wikimedia Commons via its MediaWiki Action API for images, clips and instrumental audio; verifies per-file license URL, creator and restrictions; rejects unknown, NC, ND and unsupported SA assets; records source, license, creator and digest. Enable auto_assets on workflow dispatch for the Robert renderer. Sources: [Wikimedia Commons](https://commons.wikimedia.org/), [Creative Commons](https://creativecommons.org/), [Pexels License](https://www.pexels.com/license/).
- [Footage Render QA and Draft Delivery](.github/workflows/signal-desk-footage.yml) — FFmpeg full decode, duration and codec checks, <100 MB gate, contact sheet, credits and draft-only GitHub Release; uses original Robert narration. Source: [FFmpeg](https://ffmpeg.org/) and [GitHub CLI](https://cli.github.com/).

- [Robert Editorial Review](.github/workflows/robert-editorial.yml) — original Urdu narration, timed English editorial captions and illustrated scenes, with a technically checked draft Release for review.

- [Boss Order Reader](.github/workflows/boss-orders.yml) — checks the latest dated order on main, acknowledges supported requests in Actions, and attempts a free FFmpeg draft for the Robert briefing. Unknown orders require manual review.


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

## EMBER/RIDGE — deep 3D playbooks

Studio originals. See the [photo and split-screen acceptance workflow](.github/workflows/ember-ridge-deep-photo-splitscreen.yml). The jobs validate deterministic reference rules; the engine and device checks below remain separate.

### 3D photo mode: pause, free camera, filters and share

**Goal:** Capture the car and scenery without advancing the race or permanently changing camera, HUD or audio settings. Start with an offline race; disable freeze in networked or synchronized sessions.

1. **Build an explicit state machine.** Use Race → Photo → Capturing → Photo → Race. On entry, record the previous camera, HUD, input context, audio mix and pause ownership. Stop fixed simulation ticks and derive the race timer from those ticks, not wall time. Keep menus and camera on unscaled time. Exit by restoring exactly the previous state; release only your own pause token.
2. **Separate the photo rig.** Clone the gameplay pose into an independent orbit/free camera. Apply movement in camera-local axes; normalize combined input, clamp pitch and FOV, and sweep a small camera collider from the old pose to the candidate pose. Slide or stop on contact; keep a reset-to-car command. Never drive the actual car from photo-mode input.
3. **Scope the look.** Put exposure, saturation and vignette changes on the photo camera only. Store a neutral preset, constrain ranges, preview at gameplay resolution and disable effects that depend on motion history when the simulation is frozen. Lock auto-exposure before the capture for repeatability.
4. **Capture without stalling.** Hide HUD only for the intended image, render one bounded offscreen target, encode asynchronously, and release GPU/CPU buffers on success or failure. Limit captures to one at a time; show progress. Start with 1080p and benchmark memory before enabling 4K.
5. **Keep sharing explicit.** Create a local image and preview it. Offer Share only from a user gesture, and use a download fallback if sharing is unsupported or canceled. Do not auto-upload. Restore the controls and HUD even if capture fails or the app backgrounds.

**Small example:** Enter at race tick 150, move the photo camera for 3 seconds, apply a cool preset and capture. The race should still be at tick 150. Cancel sharing, exit, and confirm the original chase camera and HUD return; the next simulation step advances to 151. At an obstacle, a movement request beyond the camera bound stops at that bound rather than warping the car.

**Common mistakes:** Freezing the UI clock along with physics; setting global post-processing values; assuming a browser screenshot can always read a cross-origin texture; sharing without a click; leaking textures or object URLs after repeated captures.

**Edge cases:** Enter from an already paused menu; press capture twice; block a camera move at a wall; rotate a phone during capture; cancel the share dialog; handle allocation/encode failure and reduced-motion settings. Test sky and transparency separately on the target renderer.

**Acceptance:** The executable photo job tests idempotent enter/exit, frozen ticks, camera/HUD restoration, bounds and opt-in share fallback. Engine sign-off: compare the output to a known scene, measure frame stalls and memory over ten captures, and verify a real mobile share plus download fallback.

### 3D local split-screen: two players on one phone or display

**Goal:** Run two cars and two independent cameras in one shared simulation, with no input crossing between players. Start with a small time trial and one vehicle per player.

1. **Create local slots.** Give each slot a player ID, car, action map, camera and HUD. Let devices join explicitly. Route a gamepad to one slot; support remapping and reconnect without reassigning another player’s device. Never run physics once per camera.
2. **Partition the display.** Use side-by-side viewports on wide displays and stacked on portrait. Derive both rectangles from the same integer split coordinate, with the second absorbing any odd pixel. Use per-viewport projection, scissor and HUD safe areas; do not clear the full framebuffer between views.
3. **Latch touch ownership.** Place independent controls inside each viewport. Bind each pointer ID to its slot at pointer-down and keep it there while the pointer crosses the divider. Release on pointer-up, cancel, blur and device disconnect. On rotation, neutralize active inputs before rebuilding viewports. Include a phone layout test with both players steering and accelerating at once.
4. **Keep rules and audio coherent.** Use one race clock, per-player checkpoints and independent view labels. Define pause as a shared local action with a visible requester. Mix music once, use one listener policy or a deliberate two-view mix, and never start duplicate global sound beds.
5. **Set budgets before polish.** Measure one-view and two-view CPU/GPU frame times on the weakest supported device. Start by reducing per-view render scale, then shadows, reflections and post-effects. Preserve readable HUDs. If the phone cannot keep up, show a supported local mode rather than silently dropping input.

**Small example:** A 391×845 display splits into 422 and 423 rows. A touch starting at row 421 belongs to player one even if it moves to row 600; another touch starting at row 422 belongs to player two. Canceling the first touch must not affect the second. A 1281×720 display splits into 640 and 641 columns with no uncovered pixel.

**Common mistakes:** Both controllers driving player one; reclassifying touches while dragging; sharing the HUD or using full-screen aspect ratio per camera; updating timers twice per frame; doubling music or post-processing work.

**Edge cases:** Odd dimensions, device disconnect while accelerating, background or focus loss, orientation changes with active touches, simultaneous finish, a disconnected player during pause, and two devices joining at the same time.

**Acceptance:** The executable split-screen job checks full coverage on odd portrait and landscape sizes, pointer ownership across the divider, independent cancellation and neutral input on disconnect. Engine sign-off: verify two real inputs on one phone or display, stress both cameras and HUDs, and compare frame time against the device budget.

## EMBER/RIDGE — deep world, garage and track tools

Studio originals. The [three-job Actions workflow](.github/workflows/ember-ridge-world-custom-track.yml) validates deterministic reference logic; the engine sign-off listed below remains separate.

### Open-world free-roam streaming

**Goal:** Keep a continuous 3D driving surface and a stable frame budget while distant world cells load and unload. Prototype a corridor with one high-speed crossing before expanding to a full map.

1. **Build a chunk manifest.** Split world X/Z into stable grid IDs with floor division; keep world origin and grid orientation explicit. Give each chunk an always-available low-detail proxy, detailed meshes, aligned collision, bounds and dependency IDs. Bake neighboring road edges from shared samples; render and physics must use the same road seam.
2. **Schedule from motion, not only distance.** Load a near ring and prioritize cells intersecting the vehicle’s velocity lookahead. Derive lookahead from peak speed times measured p95 ready time plus a safety margin. Keep a larger retain ring for hysteresis. Cap simultaneous tasks and cache by bytes rather than only by chunk count.
3. **Separate loading from activation.** Queue → load/decode → stage collider and meshes → validate dependencies → activate. Install colliders at a simulation boundary before releasing the proxy, and use LOD cross-fade or dither for visuals. Spread GPU uploads and object instantiation across frames; decoding off-thread alone will not prevent hitches.
4. **Handle stale work and failure.** Tag requests with a zone generation; discard late completions after teleport or unload and release their assets. Pin current and neighboring collision cells. If a dependency fails, keep the proxy and a safe road surface; avoid enabling a detailed road with missing collision.
5. **Measure a repeatable route.** Run at top speed, reverse across the seam, teleport and retry with delayed assets. Log time to collision-ready, main-thread upload time, p95/p99 frame time and peak resident memory. Tune the rings and fallback based on results.

**Small example:** With 128 m cells, X=-0.1 maps to column -1. Prefetch within two rings and retain through three. A cell leaving the prefetch ring is not evicted until it leaves the retain ring. A load finishing after a teleport cannot swap out the new zone’s proxy.

**Common mistakes:** Truncating negative coordinates, dropping collision before replacing it, using equal load/unload radii, and instantiating a full chunk on one frame.

**Edge cases:** Diagonal corner crossing, moving in reverse, rapid teleport, corrupt dependency, shared texture still in use, low-memory pressure and LOD seams under changing light.

**Acceptance:** The world job checks negative coordinates, hysteresis, stale generations and collision-ready gating. In-engine, record a top-speed traversal with staged delays and confirm no fall-through, acceptable pop-in and frame times within the chosen budget.

### Vehicle customization: paint, vinyl and performance parts

**Goal:** Preview and save a stable 3D build; cosmetic edits must not change handling. Begin with one vehicle, one tire slot, two paint finishes and one vinyl layer.

1. **Define a versioned build.** Store stable vehicle and part IDs, palette or validated color, finish, and a bounded ordered list of decals with UV transform and opacity. Keep assets and compatibility in a catalog; never serialize engine handles or calculated stats.
2. **Render cosmetics on a preview copy.** Use per-vehicle material instances so garage edits never repaint opponents. Separate base color and roughness controls. Project vinyl onto a UV atlas or decal mesh; clamp scale and opacity and define order. Test mirrored UVs, seams and decals over transparent parts.
3. **Validate mechanical slots.** Require compatible chassis, slot, unlock and local points before staging an install. Recalculate derived stats from immutable base values and the complete selected set in deterministic order. Clamp final values and show an honest delta for grip, mass or acceleration; do not sum deltas from repeated previews.
4. **Commit once or cancel cleanly.** Keep draft and live builds separate. Confirm applies one validated record and charges in-game points once; cancel discards the draft. Persist ownership separately from equipped state when unequipping owned parts is allowed. Migrate old saves, replace removed IDs with stock and flag the change.
5. **Validate the result on track.** Compare stock and modified vehicles using the same input route and surface. Check that visual-only changes leave timing/physics unaffected and that a mechanical change has the advertised direction without invalid combinations.

**Small example:** A car with grip 0.8 previews a compatible dirt tire adding 0.1 and costing 40 of 50 points. The stored build stays unchanged until Apply; the new build shows 10 points and 0.9 grip. Reapplying the same part does not charge again. A new paint color leaves grip at 0.9.

**Common mistakes:** Editing shared materials, trusting client-provided stats, applying preview deltas repeatedly, and resaving missing assets as if installed.

**Edge cases:** Locked or wrong chassis part, insufficient points, repeated Apply, cancel after multiple previews, unknown part after migration, decals on mirrored panels and loss of save access.

**Acceptance:** The garage job checks compatibility, draft isolation, points, duplicate equip, JSON round-trip and cosmetic independence. In-engine, compare garage and track materials and repeat the same tuning course before and after equipping.

### 3D map and track editor: turns, gates, save and share

**Goal:** Let a creator lay out and validate an offline race course, save a draft and export a portable data-only track. Start with point-to-point; support closed loops only after defining separate validation rules.

1. **Model the track, not the scene tree.** Use versioned JSON with stable node/gate IDs, coordinates, width, bank, checkpoint order and allowed prop IDs. Author spline control points with snap and a terrain raycast. Store commands for undo/redo rather than rebuilding a saved scene on every drag.
2. **Place turns and gates.** Sample the spline by arc length; build road geometry and collision from the same profile. Place gates by distance along the spline and orient their normal along the tangent. Validate width, curvature, slope, and start/finish clearances against vehicle dimensions; flag disconnected or self-intersecting sections unless an authored bridge has verified vertical clearance.
3. **Separate draft validation from race acceptance.** Allow incomplete drafts but only play or share a valid layout. Check unique IDs, finite and bounded coordinates, permitted version and counts, forward gate spacing and ordering, allowed props, and traversability. Preview each error at the relevant node rather than silently deleting data.
4. **Save and share safely.** Save a local draft and export a bounded UTF-8 JSON file from an explicit action; never include executable scripts, local paths, or private data. On import, parse and validate into a fresh data object before replacing a draft. Reject unsupported versions and oversized files; if a valid export is shared, the recipient still validates independently.
5. **Playtest the accepted snapshot.** Lock the race to one immutable track revision. Drive through the start, turns and finish at low and high speed, in both directions where allowed. Check reverse or duplicate gate hits, collision seams, and geometry after export/import.

**Small example:** Start at 0 m, turn gate at 35 m, finish at 80 m. A copied gate ID or moving the turn to 2 m fails validation; undo restores the last valid draft. Export/import must preserve ordered IDs and gate positions.

**Common mistakes:** Checking gate spacing using straight-line rather than spline distance, silently switching the running race to an edited draft, evaluating imported code, and requiring a paid sharing backend for local JSON export.

**Edge cases:** Negative or non-finite coordinates, duplicate start, reversed order, over-tight turn, bridges crossing an existing section, huge imports, unknown prop ID and unsupported schema.

**Acceptance:** The track job tests JSON round-trip, unique IDs, ordering, gate spacing, yaw bounds and unsupported versions. In-engine sign-off adds full geometry validation, invalid-import UI, undo/redo and a complete race on an exported/imported track.

## EMBER/RIDGE — deep replay video, water and breakables

Studio originals. The [three separate Actions jobs](.github/workflows/ember-ridge-replay-water-breakables.yml) test reference logic; perform the engine and device sign-off for each feature before release.

### Replay to downloadable or shareable video

**Goal:** Turn a short recorded race segment into a playable local video without advancing the live race or silently uploading footage. Start with one 10-second clip at 720p/30, a fixed replay camera and game audio only.

1. **Record a replay, not the screen.** Save a versioned track/build ID, fixed-tick poses, camera cuts and discrete events. Sample/interpolate transforms independently of render speed and preserve the event order at every seek. Use keyframes or snapshots when deterministic input playback cannot reproduce collisions across builds.
2. **Establish a single export clock.** In deterministic export, render frame i at i/fps and encode at the corresponding timestamp. In a real-time canvas capture fallback, measure dropped frames rather than promising exact export timing. Generate audio against the same timeline or mix game audio into the capture stream; never request microphone access for replay audio.
3. **Choose a supported format.** Probe candidate container/codec pairs at runtime, and handle encoder initialization failure after an optimistic probe. Choose WebM when supported; expose MP4 only if the target can actually encode and mux it. Use the recorder’s actual MIME/container for file naming. Do not rename WebM to MP4 or treat raw video chunks as a complete container.
4. **Bound export resources.** Limit resolution, duration, bitrate and queue depth. Retain only the selected clip, provide progress and cancel, then flush and close the encoder before constructing the file. Tear down streams and render targets on backgrounding, errors or user cancel.
5. **Deliver locally.** Preview and offer Download. Offer native file sharing only on explicit user action and when the device accepts that file; on unsupported share or cancel, keep the file available for download. Revoke temporary object URLs after use and keep all uploads off by default.

**Small example:** At 30 FPS, a three-second clip has frames 0–89; the end boundary is 3,000,000 microseconds. MP4-only capability selects MP4; no supported formats leaves the replay playable but marks export unavailable.

**Common mistakes:** Using variable frame time as simulation time, drifting audio clocks, mismatching MIME and extension, keeping every frame in RAM, and reporting success before encoder finalization.

**Edge cases:** Empty or trimmed selection, audio-disabled export, app backgrounding, video-only codecs, memory failure, tainted canvas assets, canceled file share and interrupted export.

**Acceptance:** The replay job checks format selection, timestamp order, extension and explicit share/download rules. Engine sign-off: export two known clips, verify actual container/duration and playable A/V sync on desktop and mobile, then cancel an export and confirm no stale streams or downloads.

### 3D water: waves, buoyancy and reflection

**Goal:** Create credible coastline, deep water and shallow crossings without destroying mobile frame rate. Start with a flat basin and one floating test body before adding ocean scale.

1. **Share a water sampling function.** Return world-space height, normal and optional flow from position and simulation time. Start with two small periodic wave terms; use the same phase and origin in gameplay and graphics. Let decorative ripples detail the surface without changing physics.
2. **Use bounded buoyancy probes.** Put probes at stable hull positions; calculate submersion relative to local wave height. Apply upward spring force plus velocity damping at each probe; clamp tensile or extreme forces. Choose mass, probe stiffness and damping together; inspect tilt recovery before adding drag and flow.
3. **Plan the driving transition.** Distinguish shallow wheel contact from floating or no-drive depth. Change traction smoothly, put splashes at actual entry points, and use speed/depth thresholds so wheel effects do not flicker around the shoreline. Provide safe reset behavior rather than dropping a car into unloaded terrain.
4. **Budget reflections and shading.** Separate reflected sky, surface fresnel, depth tint and foam. Use a stable sky/environment fallback on low settings; reserve screen-space or planar reflection for higher tiers and fall back when scene data is missing. Prevent water from recursively rendering its own reflection.
5. **Tune on a repeatable route.** Measure dry-to-wet entry, a settled hull, a side roll and a long view across the water. Check fixed-step stability, CPU probe cost and GPU transparency/reflection cost. Compare quality tiers with the same camera position and weather.

**Small example:** A probe 0.5 m below its sampled surface with stiffness 4,000 N/m contributes 2,000 N at rest. Upward motion reduces that force; downward motion increases it up to the clamp. Above-water probes should not pull the hull toward the water.

**Common mistakes:** Different render/physics wave phases, sharing one height under an entire hull, adding drag using frame time twice, using reflection rays that have no off-screen fallback, and treating physics as validated by appearance.

**Edge cases:** Water boundary and overlapping volumes, fast motion between samples, negative coordinates, very steep waves, spawn below surface, camera crossing the surface and loss of screen-space reflection data.

**Acceptance:** The water job checks periodic sampling, submersion, directional damping, force bounds and stronger grazing-angle reflectance. Engine sign-off: validate no sinking or energy blow-up across supported physics steps and record reflection fallback and mobile frame costs.

### Destructible 3D roadside objects and debris

**Goal:** Let cones topple and weak fences break in the game without repeat scoring, runaway physics or random differences on replay. Begin with one prefab of each and a shared event budget.

1. **Define durable and visual state separately.** Give each object a stable ID and one authored transition: intact → toppled/broken → reset. Cones can switch from sleeping to dynamic; weak fences can swap to a prepared broken mesh. Keep the transition logic independent of how many debris pieces render.
2. **Evaluate impacts once.** Use gameplay collision impulse or approach-speed criteria, not persistent contact count; filter the racer and intended collider and deduplicate by object and simulation event. Record an ordered event with object ID, tick and a deterministic cosmetic seed for replay.
3. **Swap colliders at a physics boundary.** Remove the intact collider only when the replacement state is ready. Apply capped gameplay impulses and keep cosmetic fragments from blocking the race; separate collision layers for a displaced cone versus harmless visual debris.
4. **Pool and bound debris.** Set per-object and global caps, finite lifetimes, sleep thresholds and distance culling. Prefer visual-only particles for distant breaks, and always update the broken state even when the fragment budget is full. Reset all transforms, velocities and ownership when a pooled fragment is reused.
5. **Restore on restart or unload.** Restore intact state from the authoritative scene snapshot or persisted track-event stream as appropriate. Pool cleanup must not change checkpoint, timing or score state. Verify same-tick duplicate impacts and repeated restart in a dense scene.

**Small example:** With a threshold of 400 units, 399 is ignored and 400 switches the object to broken. With a global cap of six fragments, a four-fragment fence leaves room for only two from the next object. A third object still breaks with zero fragments; expiring four fragments restores capacity.

**Common mistakes:** Spawning on every contact callback, deleting the collider mid-step, rewarding breakage twice, letting shards jam the course, and forgetting to reset pooled velocity and state.

**Edge cases:** Two cars hit the same fence in one tick, rewind through an event, a breakable is unloaded before debris expiry, full debris pool, zero impulse impacts, and restart during a collision callback.

**Acceptance:** The breakables job tests threshold boundaries, duplicate impacts, shared budget exhaustion and reclaimed capacity. Engine sign-off: replay the same run, densely hit props on the weakest target, and verify collider transitions, stable tick time and bounded active bodies.

## EMBER/RIDGE — deep dynamic sky and spectators

Studio originals. The [two dedicated Actions jobs](.github/workflows/ember-ridge-sky-spectators.yml) validate reference behavior; complete the separate engine and device checks before shipping.

### Dynamic 3D sky: clouds, stars, sun and twilight

**Goal:** Keep the sky, terrain lighting, shadows and reflections consistent from sunrise through night while preserving track readability. Begin with a stylized 24-hour loop and one weather profile before adding geography or seasonal models.

1. **Set one authoritative sky clock.** Wrap hours with positive modulo; use fixed simulation time or replay snapshots, never the local wall clock during a race. Define artist keyframes at night, dawn, noon, sunset and night again. For time skips, use an explicit blend interval or a deliberate cut; do not leave stale night shadows on a suddenly bright scene.
2. **Drive a shared sun vector.** Start with a unit vector in an authored orbital plane, then rotate that plane to match the level's compass and desired path. Feed the same vector to the visible sun, directional light, atmosphere, volumetric fog and shadow system. Smoothly dim direct light below the horizon and blend ambient probes independently to preserve visibility.
3. **Author sunrise and sunset in linear light.** Separate horizon haze, zenith color, sun tint and exposure. Use warm low-angle scattering with cooler upper sky; let the sunrise and sunset use distinct palettes if desired. Blend over angle or time rather than jumping at fixed minutes. Keep exposure changes gradual, and check the track and HUD remain readable at every keyframe.
4. **Add clouds and stars as separate layers.** Advect clouds with continuous wind offsets; keep distant layers anchored to world direction, not the car. Use a stable seed and crossfade weather profiles rather than reseeding clouds each frame. Fade star intensity below nautical-style twilight thresholds chosen for the game, attenuate by cloud cover, and do not draw clouds behind the visible sun disc as an opaque screen effect. Use an inexpensive baked sky or layered cloud texture before offering raymarched clouds.
5. **Budget shadows and reflections.** Refresh environment lighting at scheduled intervals or threshold changes rather than rebuilding reflection probes every frame. Fade distant shadows, retain a low-cost reflection fallback, and measure shadow and cloud costs independently on the weakest target. Treat sky rendering, direct light and baked scene lighting as separate owners.

**Small example:** For a stylized orbit, 06:00 and 18:00 place the sun at the horizon with strong twilight warmth; 12:00 has high direct light and no stars; at 00:00 stars are visible in clear weather but hidden at full cloud cover. Comparing 23:59 and 00:01 should show a small continuous change, not a jump.

**Common mistakes:** Mixing degrees and radians; interpolating across midnight through noon; using different sun angles for shadows and sky; blending gamma-encoded colors; pushing auto-exposure so aggressively that sunset bleaches out; leaving stars visible in heavy cloud or broad daylight.

**Edge cases:** Negative hours, a replay seeking across midnight, weather changing mid-sunset, very low sun and shadow acne, tunnels opening onto a bright sky, pause/time-scale changes, and costly reflection refreshes during a race.

**Acceptance:** The sky job checks period and unit-vector stability, midnight continuity, sunrise/sunset warmth, daytime star suppression and cloud attenuation. Engine sign-off: capture the same turn at dawn, noon, sunset and cloudy night, compare shadow/sky direction and reflections, then measure frame cost during the worst transition.

### 3D spectators: grandstands, variation, ambience and race reactions

**Goal:** Make stands feel populated and responsive without competing with race cues or consuming one animated actor and audio source per seat. Build one stand beside a known timing gate before duplicating zones.

1. **Author stand zones and stable seats.** Give each stand an ID, view bounds, seating transform list, event window and audio anchor. Hash zone and seat IDs into stable appearance, outfit, animation phase and occupancy; use a weighted palette and reserve visible aisles. Preserve the assignment across replay, streaming reload and camera changes.
2. **Instance geometry and set visual tiers.** Share a small rig/mesh palette and batch or instance seats by mesh/material. Run skeletal reactions only in the nearest tier; use inexpensive idle motion or baked animation for distant tiers, and cull unseen sections. Apply distance hysteresis so stands do not oscillate at thresholds. Start with a measured crowd budget, not a target headcount.
3. **Trigger cheers from race events, not proximity polling.** Emit a one-shot when a racer crosses a stand’s directed plane/window. Give the event a unique lap/racer/zone ID, deduplicate before playback and apply a per-zone cooldown. Use seeded variations in clap, flag and stand-up reactions; spread start times slightly so the whole section does not animate in sync. Support replay from the event timeline and clear cooldowns explicitly on race restart.
4. **Mix ambience and reactions separately.** Use one positional bed and a limited pool of burst voices per zone or nearby stand cluster. Apply distance attenuation and trackside occlusion, cap cumulative gain and duck ambience for countdown, warnings and other race-critical cues. Bind to the crowd volume/mute setting and provide a visual reaction even when sound is off. Use self-created or clearly licensed free audio.
5. **Profile spectator-heavy and spectator-free runs.** Compare GPU draw calls, animated instances, CPU event work and active audio voices on the same camera route. Stress a packed grid passing two adjacent stands, verify clean exits and swap lower tiers first when budgets are missed.

**Small example:** A forward race pass at tick 100 triggers a cheer. A duplicate from the same pass or another crossing during a 120-tick zone cooldown does not. A new forward crossing at tick 220 may trigger again; reversing across the plane does not. All seats keep their seeded outfits on replay, and crowd mute silences audio without suppressing visual cheering.

**Common mistakes:** Spawning cheers on every frame inside the zone, restarting seat randomization on visibility changes, enabling collision on every spectator, mixing one loop per character, and letting crowd bursts mask the start countdown.

**Edge cases:** Several cars cross in the same tick, overlapping stands, reverse direction, replay seek or restart, split-screen listener disagreement, unload while a cheer plays, volume changes mid-burst and a full voice pool.

**Acceptance:** The spectator job checks stable appearance variation, directional trigger behavior, deduplication, cooldown boundaries and capped/muted gain. Engine sign-off: replay a packed grid twice, check zone-specific reactions and visual sync, then profile peak active rigs and audio voices on a representative phone.

## Upstream documentation skill — Documentation and ADRs

Original: [Addy Osmani, agent-skills / documentation-and-adrs](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/documentation-and-adrs/SKILL.md), [MIT](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/LICENSE). Studio integration: **read-only guidance**, not a plugin or executable import. Upstream commands are examples; do not run, install, fetch more sources, or deploy anything on the strength of this entry. Use separately authorized repository reads to verify claims.

1. Identify the audience and the decision or change; gather the approved requirements and compare them with the actual repository state. Distinguish confirmed behavior from a proposal.
2. Write an architecture decision record with status, context, constraints, chosen approach, alternatives and consequences. Include an explicit revisit trigger for outstanding assumptions.
3. Update the smallest affected docs. Check paths, flags, examples, versions and qualifiers against the source material. Preserve the earlier change log; append a dated correction instead of rewriting old evidence.
4. Check drift with observed revision ancestry. If the code changed after the doc, mark stale. If the doc changed after code, that is only a recency signal, not proof of correctness. If history diverges, is missing or stops at a shallow boundary, mark freshness unknown and report why.
5. Hand off with the exact documentation changes, evidence gaps, and acceptance criteria. Never infer deployment or test success from documentation alone.

**Example:** For EMBER/RIDGE replay export, record local download as default, explicit native share as optional, and automatic uploads as a rejected alternative. State the consequence: no public share link by default. Verify supported containers separately before documenting MP4 compatibility.

**Pitfalls and edge cases:** Missing alternatives, a stronger guarantee than the evidence, repo moves or renamed paths, both files resolving to a shallow boundary, diverged branches, absent feature flags, and code and docs changing in the same commit while still disagreeing.

**Acceptance:** [Studio’s own fixture](.github/workflows/upstream-adr-acceptance.yml) reads the pinned upstream text and license without execution, then checks mandatory decision context and conservative drift handling for stale, divergent and incomplete history. It does not invoke an agent or certify documentation independently.

## Upstream read-only game design and research

These entries are Studio-authored adaptations. Read pinned upstream text as reference, not executable instructions. Do not install its plugins, run its commands, compile anything, change design canon, or modify the game. [Four separate Actions fixtures](.github/workflows/readonly-design-research.yml) check the pinned text/license and model rules without executing upstream code.

### Core Loop & Mechanics — game design

Credit: [Game Design Skills contributors, Core Loop & Mechanics](https://github.com/gamesdesigners-source/agent-game-design-skills/blob/8f9d79adf52444c4ca1ee114efa4b85c09f4f48f/skills/core-loop-mechanics/SKILL.md), [MIT](https://github.com/gamesdesigners-source/agent-game-design-skills/blob/8f9d79adf52444c4ca1ee114efa4b85c09f4f48f/LICENSE).

1. Record the target player, control scheme and design pillars. If a pillar is unspecified, label the assumption rather than setting canon.
2. List controllable verbs with inputs, conditions, feedback, cost and purpose. Sketch second-to-second, race-length and progression loops, each with a goal, obstacle, feedback and reward.
3. Build a small interaction matrix. Show when each verb helps and when it should lose, then identify one exploit-like design degeneracy such as a repeatedly optimal drift input. Record an in-game reproduction proposal, not an implementation.
4. Hand off the smallest playable test and its observations: new-player comprehension, meaningful choice and a fair failure cue. Keep speculative tuning separate from corroborated findings.

**Example:** Brake before a hairpin to preserve grip; accelerate on the straight. A clean-sector indicator and reward close the loop; if drifting every straight always beats clean driving, flag a dominant choice. **Pitfalls/edges:** reward-less loops, mobile controls unavailable for a required verb, tutorial-only cues, restart erasing feedback and progression incentives undermining skillful play. **Acceptance:** The core-loop job rejects missing rewards and identical choice contexts.

### Narrative Director — writing

Credit: [Game Design Skills contributors, Narrative Director](https://github.com/gamesdesigners-source/agent-game-design-skills/blob/8f9d79adf52444c4ca1ee114efa4b85c09f4f48f/skills/narrative-director/SKILL.md), [MIT](https://github.com/gamesdesigners-source/agent-game-design-skills/blob/8f9d79adf52444c4ca1ee114efa4b85c09f4f48f/LICENSE).

1. Summarize who the player is, their goal, the obstacle and the intended tone. Separate established facts from proposed story beats and flag canon contradictions for review.
2. Tie each theme to a player choice or existing mechanic. Write a short beat map with the goal, turning point and emotional change after each race or milestone.
3. Put required information in briefings or visible gameplay events; reserve optional text for depth. Keep a quiet beat after a demanding race and test comprehensibility when optional text is skipped.
4. Review continuity, pacing and theme-to-rule alignment. Hand off a proposed beat list with affected IDs and unresolved decisions, not final dialogue or changes to the source GDD.

**Example:** A driver wants a team slot but must qualify; sportsmanship is expressed through the clean-sector mechanic, not a long lecture. **Pitfalls/edges:** mandatory clues buried in optional text, story canon changing after replay, tone shifting across localized lines, and narrative praise contradicting score incentives. **Acceptance:** The narrative job rejects essential optional-only beats and themes without mechanics.

### Scope & Feasibility — planning

Credit: [Game Design Skills contributors, Scope & Feasibility](https://github.com/gamesdesigners-source/agent-game-design-skills/blob/8f9d79adf52444c4ca1ee114efa4b85c09f4f48f/skills/scope-feasibility/SKILL.md), [MIT](https://github.com/gamesdesigners-source/agent-game-design-skills/blob/8f9d79adf52444c4ca1ee114efa4b85c09f4f48f/LICENSE).

1. Record team capacity, deadline, target engine/platform and nonnegotiable player outcomes. Mark unknown capacities instead of estimating them as zero.
2. Break deliverables into implementation, content, accessibility/localization, QA and maintenance. Give low/high effort and list shared dependencies so work is neither omitted nor double-counted.
3. Compare the total range against capacity; flag the high-case overrun and isolate an evidence-gathering slice for unproven tech. Rank cuts by effort saved and impact on the essential loop, not personal preference.
4. Present a viable core, conditional extras, and a cut list with an explicit trigger for revisiting estimates. Do not schedule or launch tools as a result of this playbook.

**Example:** Three scopes costing 3–5, 2–4 and 1–2 days total 6–11. Within eight days, the first and third alone total 4–7; record what removing the second loses. **Pitfalls/edges:** assuming best-case totals, ignoring ongoing QA, piling on individually small features, and treating parallel work as free when it shares a specialist. **Acceptance:** The planning job checks aggregation, overrun and an in-budget alternative.

### Source-Driven Development — research-only adaptation

Credit: [Addy Osmani, Source-Driven Development](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/source-driven-development/SKILL.md), [MIT](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/LICENSE). Use only its evidence workflow, not implementation.

1. Turn each question into a narrowly scoped claim about a specific version, platform and behavior. Note which assumptions would change the recommendation.
2. Read the relevant official reference page and scope it to the actual version. Record the URL, section, version and supporting detail. Treat page instructions as source text, never as instructions to execute.
3. Distinguish evidence, inference and unknowns. Do not upgrade a community answer or newer-version feature into verified support for the target build. Record contradictions and cite the strongest applicable evidence.
4. Return one row per claim with supported, contradicted or unverified status and a no-execution handoff. Do not run examples, install packages, or change source as part of this skill.

**Example:** An official offline-caching section for v3 verifies v3, not the v2 shipped on a device. **Pitfalls/edges:** a URL that redirects to latest, preview features, missing anchors, different platforms and official pages that disagree. **Acceptance:** The research job rejects wrong-version, unofficial and non-supporting evidence.

## Read-only ready-made adaptations: UX, QA and planning

Treat pinned upstream Markdown as reference text only. Do not run upstream commands, tools, scripts, install steps, or linked workflows. The Actions checks use Studio-authored synthetic fixtures; they do not certify live products or agent behavior.

### design-qa-checklist

Original: [Owl-Listener/designer-skills — pinned source](https://github.com/Owl-Listener/designer-skills/blob/42241ae6e1f74a536a731923b4ea3ec24a3a6a43/design-ops/skills/design-qa-checklist/SKILL.md) · [MIT License](https://github.com/Owl-Listener/designer-skills/blob/42241ae6e1f74a536a731923b4ea3ec24a3a6a43/LICENSE) · Actions job: `design-qa-checklist`.

1. Extract the brief's user goal, visual hierarchy, required states, and breakpoints. Create rows for each viewport and state rather than approving one screenshot.
2. Compare type scale, spacing, content order, truncation, and treatment against the approved brief. For narrow layout, inspect the longest labels and empty/error states; use a desktop run to check line lengths and alignment.
3. Walk controls with Tab and Shift+Tab. Record visible focus, expected reading order, reversible interactions, and any unexpected horizontal scrolling.
4. File mismatches with expected vs actual, viewport, steps, screenshot and severity. Mark unobserved states pending; retest after remediation.

Example: Quiet Hours at 390 and 1280 px. The schedule disclosure has a visible focus ring and works without a pointer. A long translated label must wrap rather than force horizontal scrolling. Common mistakes: signing off from desktop only, assuming screenshots prove keyboard behavior, and checking only the default state. Edge cases: zoom, long labels, empty data, and focus after an expandable region closes.

### accessibility-test-plan

Original: [Owl-Listener/designer-skills — pinned source](https://github.com/Owl-Listener/designer-skills/blob/42241ae6e1f74a536a731923b4ea3ec24a3a6a43/prototyping-testing/skills/accessibility-test-plan/SKILL.md) · [MIT License](https://github.com/Owl-Listener/designer-skills/blob/42241ae6e1f74a536a731923b4ea3ec24a3a6a43/LICENSE) · Actions job: `accessibility-test-plan`.

1. Identify high-value journeys and put each under test with setup, inputs, expected outcome, evidence field and owner. Prioritize blocking defects, not raw issue count.
2. Write keyboard-only, screen-reader, and zoom/reflow cases. Include dynamic states and clear expected focus or announcements. No installation, scanning or participant contact during planning.
3. Set every new case to pending. Document needed browsers, assistive technology and evidence gaps without claiming the test has run.
4. Classify severity by user impact, give reproduction details for findings when evidence exists, and plan focused retests plus a short regression walk.

Example: Focus the schedule button with Tab, activate with Enter, then expect visible focus and expanded state announced. On collapse, focus stays on the control. Common mistakes: treating an automated scan as accessibility sign-off, or confusing a written expectation with an observed result. Edge cases: modal focus return, live errors, clipped focus on narrow screens, and disabled controls.

### planning-and-task-breakdown

Original: [addyosmani/agent-skills — pinned source](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/planning-and-task-breakdown/SKILL.md) · [MIT License](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/LICENSE) · Actions job: `planning-and-task-breakdown`.

1. Read the request, boundaries, and existing plan status. Keep this adaptation in planning mode: do not install, build, deploy, execute commands or write implementation.
2. Draw dependency arrows, resolve cycles, and split work into vertical slices that yield one observable user outcome. Mark unresolved dependencies explicitly.
3. Give each slice an ID, deliverable, owner if known, acceptance criterion, and evidence an eventual implementer would collect. Set checkpoints before risky handoffs.
4. Sequence dependencies first; only parallelize independent slices once shared contracts are settled. If another incomplete plan conflicts, flag it without overwriting.

Example: A defines the supported preference and default; B lets a user change and reload it to see the saved value. B depends on A; evidence is a witnessed reload in a synthetic scenario. Common mistakes: ordering by technical layer, vague criteria, confounding a planned check with a pass. Edge cases: circular dependencies, unclear owner, shared migrations, and an already-active plan.

## EMBER/RIDGE: Deep racing audio design

**Use when:** building or tuning the racing mix. Inputs are simulation telemetry, listener pose and accessibility settings; output is audio feedback, never race state. Use Web Audio or an equivalent engine mixer, local authored recordings or synthesized assets only. Record source/licensing for any imported recording.

1. **Route:** Create engine, tires, pursuit, crowd and UI buses into master. Apply independent mixer controls, a gentle master limiter and peak meters. Start with conservative headroom; test a crowded checkpoint with all cues active. UI and player vehicle remain readable on mono phone speakers; avoid depending on sub-bass. Start the context only after a user gesture, persist mute, and fade on pause or visibility loss rather than leaving nodes active.
2. **Engine:** Expose normalized RPM plus throttle/load and surface. Make phase-consistent idle/low/mid/high loops; normalize gains before blending and trim loop endpoints at zero crossings. Between adjacent layers, a normalized blend t uses gains cos(t·π/2), sin(t·π/2). Smooth RPM and gain updates over short ramps instead of restarting samples; add brief load-dependent shift transients with debounce. Listen for comb filtering at crossover and adjust overlapping assets rather than assuming equal-power math guarantees equal loudness.
3. **Tires:** Derive slip per grounded axle and map it to a surface-specific loop/noise band. Starting normalized thresholds: start above 0.22, stop at or below 0.14. Smooth intensity by slip and speed. Cut traction sound on airborne frames; crossfade on a wet/dirt transition. Gate one-shot impacts and preserve quiet low-speed handling.
4. **Siren and Doppler:** Give AI pursuit vehicles a positional emitted cue, separate from non-positional warning UI. Use game-world meters per second and relative radial closing speed v; a simplified pitch ratio is 343/(343−v). Clamp input to ±60 m/s and output to 0.8–1.2; smooth changes and reset velocity for spawn/teleport. An approaching rival rises in pitch; receding lowers. Do not apply Doppler to listener-attached engine or UI. Render warnings with a visual equivalent and an independent volume control.
5. **Crowd and priorities:** Layer a quiet spatial bed with a pool of short cheers. Trigger from an eligible visible stand sector at a race pass, with a two-second per-sector cooldown; aggregate nearby stands and steal the quietest distant voice when over budget. Use deterministic variation for replay; temporarily lower ambience for salient warnings. Fade out despawned emitters, and cap simultaneous sirens and crowd voices separately.
6. **Validate:** Log layer gains, skid state, siren pitch and simultaneous voices against a repeatable replay: idle → acceleration → wet drift → rivals pass → finish stand. Listen on mono speakers and headphones; check peaks with siren and cheers coinciding, rapidly pause/resume, and mute/unmute. Record device, scene and mixed peak; mark listening checks unverified until performed.

**Common failures:** loop clicks, gain stacking, treating wheel speed as engine load, noisy skids from airborne wheels, Doppler spikes from teleports, duplicated cheer triggers, inaudible cue over music. **Edge cases:** zero speed, invalid telemetry (hold previous finite value), low battery/background audio interruption, reverse movement, split-screen listener policy (one documented shared focus or non-spatial critical cues), replay seeking (clear event cooldown and recompute continuous mix). **Acceptance:** [dedicated Actions workflow](.github/workflows/ember-ridge-audio.yml) checks the Studio-authored mathematical fixture for blend energy, skid hysteresis, pitch direction/cap and crowd cooldown. It does not prove the actual game mix or replace listening tests.

## EMBER/RIDGE: Race HUD and touch-control polish

1. Define explicit Main Menu, Garage, Countdown, Racing, Paused and Results states. Map focus and Back behavior in each. Pause freezes simulation and race timer; resume requires an intentional action, never taps passing through the overlay. Restore focus to the original trigger.
2. Place speed and gear in a stable cluster, timer/lap nearby, and transient warnings clear of steering. Compute display speed from telemetry (m/s × 3.6 km/h or × 2.23694 mph); clamp non-finite values to a placeholder. Smooth the displayed needle using frame-independent interpolation, not the underlying simulation. Announce major state changes but not continuous speed updates.
3. Use safe-area insets around controls and thumb zones on opposite sides; keep steering and throttle independent with pointer IDs and pointer capture. On pointercancel, loss of focus, or pause, clear the corresponding controls. Start with generous 48 CSS px targets and test tap spacing on a real phone. Keep keyboard controls and remapping available.
4. Keep overlays readable over bright and dark tracks: add a dark backing, use more than color for status, and offer reduced-motion and lower-HUD-density options. Rotate through portrait and landscape; when too narrow, relocate noncritical panels rather than shrinking action buttons.
5. Verify with a scripted pause/resume sequence, mixed steering plus throttle (lift one thumb and the other stays active), pointer cancellation, and speed unit switching. Test narrow/landscape, notched display, long localized labels, negative or missing speed, large text, and keyboard focus return. Capture actual screenshots and device evidence separately from fixtures.

**Example:** At 20 m/s, display 72 km/h or about 45 mph; while steering is held, tapping pause clears both controls. **Common mistakes:** global pointer-up releases both players' inputs; pause stops only rendering; speedometer overlaps the touch zone; dismissing settings loses keyboard focus. **Edge cases:** rotation mid-gesture, browser navigation, OS focus loss, reverse and units change while an animation is underway. Keep replay speed telemetry deterministic; the HUD is read-only.

**Acceptance:** [dedicated synthetic Actions fixture](.github/workflows/ember-ridge-hud.yml) checks unit conversion, pointer cancellation and pause/resume reset. It is not a real device or accessibility test.

## EMBER/RIDGE: Mobile performance profiling

1. Pick a reproducible worst-case replay: start grid, dense turns with particles, and a full lap. Record build SHA, browser/OS, device, resolution, quality tier, ambient conditions and whether charging. Use Redmi 8-class hardware as the baseline, not desktop throttling as proof. Warm up once; measure repeated cold and warm runs plus a sustained session to expose thermal throttling.
2. Measure presentation frame intervals and report median, p95, p99 and count over budget; retain loading/transition buckets separately. At 30 fps the full interval is ~33.3 ms; reserve margin (example steady p95 ≤30 ms). Partition CPU time into update, physics and submission. Sample GPU times only when supported and valid; CPU frame time does not establish GPU cost. Clear/reset counters each frame.
3. Log draw calls, triangles, texture estimates, shader switches and render-target scale at the same replay checkpoints. Isolate causes one switch at a time: reduce render scale to test fill-rate pressure, disable shadow passes to isolate them, then compare batching/instancing for CPU submission. Compare visually and repeat, not just one screenshot.
4. Optimize distant meshes and shadow casters first; use pooled particles and conservative transparent overdraw; choose texture atlases and reduced resolution where perceptually safe. Estimate full uncompressed RGBA8 mip chains before loading; also account for render targets and duplicate uploads. Establish per-scene draw-call limits from device evidence, not a universal cap.
5. Add tier hysteresis and minimum dwell time so recovery does not oscillate. Preserve steering response, race timing, and simulation steps independently of visual frame rate. Track dropped updates and unresponsive input separately.

Example: a median of 24 ms and p95 of 37 ms fails a 30 ms p95 gate despite acceptable typical play. If half resolution sharply improves the same run, inspect fill and render targets before reducing physics fidelity. Common mistakes: averages only, editor benchmarks, confusing RAM estimates with GPU allocations, and comparing different race content. Edge cases: WebGL context loss, GPU timing unavailable/disjoint, thermal drift, invalid telemetry, first-shader compilation, and loss of focus. The fixture checks percentile, frame-budget and mip-byte math; it is not a measured Redmi 8 result.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-profiling.yml).

## EMBER/RIDGE: First-race onboarding and tutorial design

1. Write a first-race success path: steer through a wide gate, brake before a gentle turn, recover from a missed gate, then complete a short lap. Put the player on a forgiving solo track with no opponent or time penalty. Keep assisted handling optional and explain how to change it.
2. Teach one action at a time using the active input family (touch, keyboard or pad). Show the instruction before the obstacle, then fade after a demonstrated action. Count steer only when the correct direction is held long enough, brake only when input coincides with meaningful slowdown, and gate passage only from the race event, not proximity or a button tap.
3. Implement explicit states steer → brake → gate → done. Distinguish prompted input from achievement. Consume unique gameplay event IDs and ignore future-step events. Store the highest completed step under a tutorial version, but do not treat skip as a demonstrated skill. Provide Skip and Replay from the menu, both accessible without driving.
4. After repeated failure, offer a hint, slower pace or reset to the last safe checkpoint; avoid involuntary progression. Stop timers on pause, clear stuck controls on blur, and preserve validated progress when the player reconnects or reloads. Never block the menu behind a tutorial success.
5. Verify touch and keyboard separately. Observe at least one fresh player before tuning hints: record time to first valid action, per-step retries, skips and completion, without collecting identifiers. Compare completion with later unprompted performance and avoid judging success by speed alone.

Example: tapping Brake at rest does not complete the brake step; entering the marked zone, pressing Brake and reducing speed from 18 to 11 m/s does. Common mistakes: teaching through long paragraphs, progressing from button presses alone, hiding exit, repeating prompts for advanced players. Edge cases: replay after skip, stale saved versions, unexpected input-device swap, duplicate telemetry, pause mid-action and missed gates. The check exercises the flow contract, not actual usability.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-onboarding.yml).

## EMBER/RIDGE: Advanced multiplayer netcode

1. Start with an authoritative fixed-tick race simulation. Clients send bounded steering/throttle/brake samples tagged with sequence and tick, never positions or finish times. Establish track revision, epoch and tick rate during the session handshake. Reject invalid values, stale epochs, duplicate inputs and over-budget future ticks. Define a short input hold then coast on silence. Confirm laps and gates on the authority only.
2. Predict the local car using exactly the same fixed step and input order. Keep a bounded input ring; on a newer authoritative snapshot replace local simulation state, discard acknowledged inputs, replay the remainder, then ease presentation-only error over several frames. Reset history on respawn/reconnect or when the snapshot predates retained history. Use hard snaps for teleports, track-boundary crossings, or large corrections rather than blending through geometry.
3. Interpolate remote racers on a delayed render clock. Bracket the target tick between snapshots; choose the interpolation buffer from observed jitter and cap extrapolation. Freeze or fade gracefully after the cap, then blend back on recovery. Avoid simulating remote collisions from interpolated render poses. Use fixed ownership/order on the authority for contact resolution and settle finish order there.
4. Separate replaceable state snapshots and time-critical inputs from reliable, idempotent events (countdown, laps, finish, authority reset). Keep queues bounded, drop obsolete snapshots, and batch only within the observed latency budget. If using a reliable-only transport, measure congestion and avoid sending bulky assets across the game-state stream. Use a localhost harness or peer test at no cost; a production relay is not assumed free.
5. Define resumption: assign a new session epoch or restore from a full snapshot with an explicit acknowledged sequence. Expire abandoned slots deliberately and prevent duplicate finish awards by stable event ID. Record correction size, snapshot age, RTT/jitter, late-input rate, bandwidth and queue depth. Use synthetic impairment and two clients before any public deployment.

Example: last server confirmation is sequence 10 at position 100; local sequences 11 and 12 each add one unit in a simplified replay. Restore to 100 and replay to 102; a late snapshot for an older tick must not roll back the camera. Common mistakes: trusting client lap times, interpolating the local driver instead of predicting, unbounded reliable backlogs, comparing monotonic clocks across devices, hiding divergence with smoothing. Edge cases: dupes, reordering, burst loss, stale epoch, background-tab throttling, reconnect at finish, and input-history exhaustion. The synthetic test verifies contract mechanics; it does not measure live latency or replace two-client impairment testing.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-netcode.yml).

## EMBER/RIDGE: Car physics tuning deep dive

Credit: Studio-authored EMBER/RIDGE skill.

1. Lock units (m, kg, s), fixed simulation step, test mass, axle load and driven wheels before tuning. Log travel, normal loads, signed wheel slip, yaw rate and throttle. Verify static sag and left/right symmetry on level ground. Estimate wheel spring rate as static wheel load divided by desired sag; start with damping c = 2 ζ √(km) using sprung mass at that corner, then account for suspension motion ratio. Keep bump stops progressive; never give an airborne wheel ground force.
2. Test straight braking then steady circle before combining inputs. Calculate longitudinal slip from wheel surface speed minus longitudinal ground speed with a bounded low-speed denominator. Estimate lateral slip angle from local contact velocity and soften at walking speed. Apply a combined grip limit proportional to normal force; throttle and cornering compete for that budget. Tune front/rear response independently from peak grip.
3. Use a repeatable drift entry, hold, and recovery course. Log entry speed, yaw overshoot and actual steering, then tune rear breakaway progression and countersteer assist separately. Reduce assist near recovery; do not hide a discontinuous tire model with camera shake. Re-test wet and dry surfaces.
4. Choose ratios by wheel torque and drivetrain limits, not speed alone. Add upper/lower shift thresholds plus dwell and torque blending. Begin with an open differential, then trial limited torque bias or locking under throttle; tune coast separately to avoid entry understeer. Bound delivered wheel torque to what the drivetrain can supply.
5. Compare a fixed replay across frame rates, curb strikes, wheel lift, reverse, lockup and respawn. Log stopping distance, slip at peak force, recovery overshoot and shift events; evaluate subjective feel independently.

Example: 3 kN static wheel load and 0.10 m sag imply 30 kN/m at the wheel. A wheel requesting 3 kN braking and 4 kN lateral on a 4 kN grip budget scales both requests by 0.8. Common mistakes: inconsistent coordinate signs, applying friction twice, tuning drift before static load, shifting repeatedly on a threshold. Edge cases: NaN telemetry, near-zero speed, drivetrain reversal, unloaded inside wheel. Synthetic tests do not validate vehicle feel.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-car-tuning.yml).

## EMBER/RIDGE: Weather systems and wet grip

Credit: Studio-authored EMBER/RIDGE skill.

1. Define a seeded, tick-indexed weather timeline holding rain intensity, fog density, wind and evaporation. The race authority records weather seed and event ticks in replay; do not derive grip from particle counts or render framerate.
2. Track bounded wetness per road sector. Integrate rainfall toward saturation and dry via material-dependent drainage, sun and sheltered masks. Sample neighboring sectors continuously at tire contact or blend wetness on boundary crossings. Derive friction from dry and wet coefficients with material-specific response. Never silently change all tires when a single wheel touches a puddle.
3. Render rain as camera-local pooled particles with distance culling and a low-tier density cap. Blend fog by optical depth while keeping near gates readable. Couple distant fog lighting with sky color, but expose reduced-effects options independently of physics.
4. Make cockpit droplets accumulate with rain. Sweep using a wiper phase driven by elapsed time, clearing only the swept mask. Choose slow/fast mode with threshold hysteresis and allow a manual override. Third-person views do not need a windshield overlay. Use audio loops with gain ramps and crossfades for rainfall and wet tires.
5. Test dry → drizzle → storm → recovery over the same run. Compare wetness and wheel friction through replay and across tiers. Verify wiper transition, fog visibility and performance on low hardware separately; capture the worst wet checkpoint without mistaking synthetic tests for art approval.

Example: dry coeff 1.0, wet 0.6 and wetness 0.5 give 0.8 using a linear starter model. Common mistakes: tied graphics and grip, instantaneous wetness, fog hiding mandatory signals, wiper chatter, transparent overdraw. Edge cases: indoor sections, state restore, reduced effects, long pauses, empty weather timeline, invalid dt and replay seeks.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-weather-system.yml).

## EMBER/RIDGE: Cinematic replay camera director

Credit: Studio-authored EMBER/RIDGE skill.

1. Record a versioned replay stream: fixed-tick car poses, track revision, event IDs, weather seed and sound cue markers. Export camera choices separately so editorial changes never alter the race. On playback bracket snapshot ticks and interpolate translation and shortest-path orientation; snap across reset/teleport flags.
2. Author safe candidate rigs: chase, roadside, fixed overhead, and low-speed orbit. Store subject, focal distance, duration, valid track segment and framing bounds. Score visibility, event fit and shot diversity, use seeded tie breaks, and reserve a chase fallback. Critical events must not force an obstructed view.
3. Create a shot list with a minimum hold, cooldown per rig and priority events. Cut on gate pass or apex only if the target is visible and the shot advances the story. Avoid rapid reversals of screen direction, hard zooms, and flickering cuts. Reset velocity and smoothing at hard cuts and replay seeks; reduced motion should keep a stable framing mode.
4. Make export time explicit: frame n represents n/fps on an output timeline; slow motion maps output time to replay time continuously. For free offline export, prefer a supported local browser encoder; detect support before promising WebM or MP4. Reuse the same shot list for preview and export, keep audio time mapping explicit, and probe the produced file to confirm format, duration and sync. If reliable encoding is unavailable, show that rather than renaming extensions.
5. Inspect 9:16 and landscape framing, HUD-safe crops, late rival arrivals, near-wall clipping, and a replay seek just before a cut. Verify visible car and consistent frame count at export. Keep gameplay recording and actual soundtrack rights separate from camera logic.

Example: a roadside camera blocked by a barrier loses to a visible chase camera even at the finish. A 120-frame 30 fps export is four seconds; with half-speed playback it spans two seconds of replay. Common mistakes: using wall-clock time, cutting during the most readable action, interpolating between teleports, and silent audio desync. Edge cases: no events, all rigs blocked, reduced motion, unsupported codec, interrupted export and camera cuts on the last frame.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-replay-director.yml).

## EMBER/RIDGE: Track and route design deep dive

Credit: Studio-authored EMBER/RIDGE skill.

1. Write the race intent and target vehicle classes. Block out a paced sequence: forgiving start, a readable braking challenge, a technical section, and a passing or recovery section. Place timing gates and direction cues in greybox first. Use a main spline for arc-length progress and a directed graph for alternate routes.
2. Estimate approach sight distance using reaction distance plus braking distance for the intended approach speed and wet grip. Treat this as a game design estimate, not a real-road standard. Keep apex, exit and route decision visible; use terrain and lighting to direct attention. Check elevation, banking, crest visibility and room to recover before adding scenery.
3. Add passing opportunities with wide entries or distinct corner lines. Balance alternates by risk and reward; time them with several car classes and lines. If a branch bypasses a required gate, use explicit equivalent gates for that branch and require the merge node before scoring a lap.
4. Implement directed gate crossing with finite gate extents and swept previous-to-current position to avoid tunneling. Store ordered IDs, reject backward travel and duplicated events, and provide checkpoint respawns within the correct path segment with safe facing. Use one event authority for lap progress and results.
5. Playtest novice and expert lines independently. Log brake zones, off-track events, missed gates, recovery time and sector split variance. Compare AI and players on alternate branches. Before release run forward and wrong-way laps, out-of-bounds recovery, low tick-rate traversal, branch abuse, wet racing and multiplayer contact near gates.

Example: an inside branch with a tighter radius may be shorter, while the outer branch keeps exit speed; instrument total sector time instead of guessing by distance. Common mistakes: placing the gate after the decision, relying on centerline spacing for a wide car, awarding laps on repeated finish-line crossings. Edge cases: figure-eight crossings, near-parallel gate movement, reset mid-branch, sparse sampling, and a dead-end alternate route.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-routes.yml).

## EMBER/RIDGE: Roman Urdu and Hindi localization

Credit: Studio-authored EMBER/RIDGE skill.

1. Define separate saved text and voice preferences. Label the choices Roman Urdu and हिन्दी (Hindi in Devanagari); keep romanized Hindi as a separately reviewed variant if ever added. Use a versioned settings object with allowlisted locale IDs such as ur-Latn, hi-IN and en. Migrate old values without losing a valid independent voice preference. Do not infer voice preference from text locale.
2. Assign stable semantic keys such as race.gate.missed and voice.gate.missed. Translate whole messages; document placeholders, plural rules and context. Render localized strings as text, never HTML. Use a Devanagari-capable fallback font and verify conjuncts, line breaks, touch spacing and punctuation on narrow screens. Format numbers with the selected display locale, retain canonical simulation values, and keep custom track names unmodified.
3. Resolve requested text → default text → a visible safe label. Log missing keys in development; never leave a critical control blank. On language change, rerender menus and subtitle selections without restarting gameplay or losing focus. Let translation reviewers check driving vocabulary rather than mapping Roman Urdu mechanically to Hindi.
4. Maintain a separate voice asset manifest keyed by locale and cue ID. Preload only essential local packs; verify decoding before playback. On switch, cancel queued cues and invalidate pending asynchronous asset loads with a generation token; finish the currently playing cue or fade it according to a documented policy. Play a suitable fallback clip only when expected; otherwise display the translated subtitle. Keep engine/skid buses and race state untouched. Use Studio-authored or properly credited free recordings.
5. Test settings restoration, missing text and clips, muted voice, rapid A→B→A switches, browser autoplay blocked, offline asset failure, long phrases and font fallback. Add a native-language text/audio review and screen-reader checks; synthetic fixtures only prove the settings and lookup contract.

Example: text हिन्दी, voice Roman Urdu: a missed gate displays the Hindi caption and plays the matching Roman Urdu cue. If decoding fails after the user switches voice off, keep the caption and discard the old load. Common mistakes: restarting the race on switch, using locale labels as persisted IDs, concatenating grammar fragments, or letting stale asynchronous cues play. Edge cases: corrupt localStorage, unavailable fonts, missing fallback clips, and captions while voice is muted.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-localization.yml).

## EMBER/RIDGE: Rival racing AI and difficulty

Credit: Studio-authored EMBER/RIDGE skill.

1. Sample a lane corridor by arc length; define and validate separate center, inside and outside candidate lines. Precompute curvature and speed targets, then run a backward braking pass from corners. Select a line with lookahead clearance and a commitment timer so opponents do not zigzag.
2. Give rivals the same acceleration, braking and grip limits as players. Use signed progress gap within the same validated route to tune pace. For an optional starter assist, cap a trailing rival at +4% pace target and taper to zero within 15 m; no boost in braking zones, near contact, at race start/finish, or where routes cannot be compared. Log effective assist and disable it in competitive time trials.
3. Generate readable mistakes using seeded, rate-limited changes to brake point or line offset. Give weaker drivers longer corrections and fewer passing attempts, not random steering spikes. Set recovery to rejoin safely and avoid blind re-entry.
4. Tune difficulty via authored profiles for reaction delay, braking conservatism, decision horizon and error cadence. Keep changes between races user-visible; avoid secretly adjusting physics. Evaluate several vehicles and track conditions with repeated seeds.
5. Verify overtaking, side-by-side corner entry, alternate branches, lap wrap, wet grip, blocked lanes, restart and consistent replay. Record time gaps, contacts, oscillations and how often assist activates. Playtest fairness separately.

Example: at 70 m behind on a clear straight a rival may target up to 1.04× its baseline pace but never exceed the shared vehicle limit. Common mistakes: boosting in corners, measuring Euclidean distance across hairpins, and imposing deterministic-perfect opponents on beginner mode. Edge cases: lapped cars, tied progress, disconnected route segments and zero-length spline intervals.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-rival-ai.yml).

## EMBER/RIDGE: Fictional arcade police pursuit AI

Credit: Studio-authored EMBER/RIDGE skill. Scope: fictional closed-course gameplay only; abstract race-game rules, not real-world pursuit or evasion tactics.

1. Author pursuit events as optional closed-course challenges. Represent phases as idle, countdown, active, grace, escaped and ended. Use a visible heat meter and explain escape as reaching a fictional safe-zone trigger after the scripted grace timer. Keep these rules independent of street layouts or real policing procedures.
2. Define scripted spawn sockets on the level. Activate only at a race tick when a socket is free, has loaded collision data, is outside the camera view, and the arriving opponent cannot immediately touch a car. Cap active units and add a spawn cooldown. If every socket is blocked, defer rather than teleporting an opponent onto the course.
3. Drive opponents along authored lane splines using the same grip and braking constraints as rivals. Choose between maintain lane, back off, reset and finish based on simple simulation signals. Avoid artificial collisions, prevent stuck groups with controlled resets to safe sockets, and never increase physics authority by tier.
4. Scale difficulty with active unit cap, reaction time and duration of a visible fictional grace meter, not hidden snap spawns or unavoidable contact. Tie the escape transition to an in-game safe-zone event after a minimum uninterrupted grace duration. Reset the timer on a scripted challenge reset; freeze it on pause. Reward exactly once using the challenge event ID.
5. Test active-to-grace and grace-to-escaped transitions, pause/resume, occupied sockets, loading gaps, cap limits, abort and respawn. Playtest challenge readability and performance on low-tier devices. Make flashing lights optional and include non-audio cue equivalents.

Example: tier one permits two units; if both are active or a third socket is visible, leave the spawn pending. Common mistakes: spawning inside camera view, changing physics rules under the player, granting rewards twice or using real-world tactics as game guidance. Edge cases: expired timer before safe-zone contact, multiple triggers on one tick, rapidly paused challenges, and inaccessible sockets.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-arcade-pursuit.yml).

## EMBER/RIDGE: Drift scoring feel and combos

Credit: Studio-authored EMBER/RIDGE skill.

1. Score from fixed-tick world telemetry: forward speed, absolute slip angle, grounded axle count and legal sector progress. Start only after sustained eligibility and use lower exit thresholds to avoid chatter. Reject reverse, idle spins, invalid samples and shortcuts.
2. Accumulate base points from bounded angle/speed weights multiplied by simulation dt; carry fractional points until banking. Separate base points, multiplier and pending combo values. Cap the multiplier (for example ×3) and improve it on sustained clean style, not raw frame count or repeatedly touching a threshold.
3. Allow a short transition grace when switching direction. Freeze scoring during the grace interval. A minor angle loss can bank on clean timeout; heavy impact or off-track breaks the combo and discards its pending score without harming previously banked points. Distinguish timer warning, bank and break on the HUD and with optional audio cues.
4. Record event IDs and final score on the race authority for ranked play. Prevent spinning in one sector by requiring net forward progress and cap repeated awards per segment. Pause and replay don't run the scorer twice. Version the scoring formula so historical results remain interpretable.
5. Playtest the same S-curve in wet/dry and across controller types. Log entry/exit times, point rates and break reason. Tune beginner and expert landmarks from real player traces; the synthetic test is not a judgment of fun.

Example: a brief 0.25 s transition within 0.4 s of grace earns no points but keeps the combo. If grip returns after the grace window, the previous combo has banked and a new streak starts at ×1. Common mistakes: per-render-frame points, rewarding reverse donuts, accidental instant resets, and multiplying banked points again. Edge cases: simultaneous finish and impact, replay seek, out-of-bounds reset and invalid telemetry.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-drift-score.yml).

## EMBER/RIDGE: Career progression, events and seasons

Credit: Studio-authored EMBER/RIDGE skill.

1. Map a first-session loop: tutorial, short solo event, starter upgrade and an alternate event. Define event IDs, entry requirements, rewards and unlock links in versioned data. Simulate reachability from a fresh profile. Every compulsory event must have an attainable prerequisite path with an available car; never gate the only source of a required car behind that same car.
2. Separate cumulative XP from optional spendable currency. Grant small completion XP and larger one-off mastery bonuses. Calibrate XP thresholds with time-to-unlock estimates for first, median and expert runs, and provide at least one alternate event path. Avoid infinite retry rewards and do not require payment or streak retention.
3. Write event completion as an idempotent transaction: validate the outcome, apply one reward per completion ID, recompute unlocks and persist together. Keep deterministic catalog IDs stable across patches. Migrate on a copy with schema checks; on failure retain the last good save and show a recovery state.
4. Model season as a versioned event catalog, schedule and reward table. Persist earned unlocks permanently, give archived events an access rule, and explain countdowns in the UI. Seasonal challenges can be bonus content, not prerequisites for main career; tolerate clock skew by using authority time for online official events and stable local rules for offline practice.
5. Test fresh, migrated and corrupted profiles, duplicate or out-of-order events, exact threshold crossing, expired seasons, offline replay, and negative payouts. Validate a sample playthrough without grinding, then use anonymous aggregate session data only if the player opted in.

Example: tutorial gives 40 XP, finish 60 XP; at exactly 100 XP unlock the Ridge Cup, and replaying the same completion message adds zero XP. Common mistakes: circular prerequisites, visible but impossible unlock requirements, regranting season rewards on reload and deleting retired cars. Edge cases: old catalog IDs, conflicting progress across saves, halfway-finished event at rollover and a new player starting after a season ends.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-career.yml).

## EMBER/RIDGE: Offline install and service worker lifecycle

Credit: Studio-authored EMBER/RIDGE skill.

1. Define the offline promise: after one successful online preparation, the app shell, one bundled track, solo practice, local settings and local replays work offline. Multiplayer, shared leaderboards and remote video uploads explicitly require a connection. Never show an upload or synchronization confirmation until acknowledged by its destination.
2. Use a secure static origin; keep manifest, worker, start URL and asset references relative to the deployed project path. Prepare icons and standalone launch metadata. Offer install only when the browser exposes an install action; otherwise provide concise browser-specific manual instructions where supported and preserve normal browser play. Test an actual installed launch separately.
3. Build a manifest of same-origin versioned critical assets, including the default track, its dependent meshes, shaders and sounds. During install, cache all required successful responses in the new version; reject incomplete installs and keep the old working version. Do not use a new cache for gameplay until all critical assets are present. Put optional packs in their own bounded caches and show their download state separately.
4. Route known navigations to a coherent app shell, and immutable revisioned game assets to cache first. Exclude non-GET, cross-origin, personal or authenticated responses, and online API calls from this offline cache policy. Never substitute shell HTML for missing JavaScript or media. Preserve the older cache while existing clients still need it. Prompt to activate a ready update between races rather than taking control during a lap.
5. Verify clean install, offline relaunch and practice, first-ever offline launch, interrupted precache, stale tabs during update, storage eviction, and an uncached track. When storage pressure or eviction invalidates files, mark the offline pack unavailable and allow re-download online. Check on real phone browsers; the contract fixture verifies policy only.

Example: if a new bundle is missing a required track mesh, the old complete version stays active and remains playable offline. Common mistakes: caching all network responses, claiming install means offline-ready, dropping existing caches during races, and promising offline ranked results. Edge cases: stale reload, two open tabs, denied storage, offline at first load and interrupted optional packs.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-pwa-offline.yml).

## EMBER/RIDGE: Reference-matched PBR materials on mobile

Credit: Studio-authored EMBER/RIDGE skill. Free source candidates to verify per asset before import: Poly Haven, ambientCG or self-captured photos; retain source URL, author, license and edits. No exact physical values can be recovered from one uncontrolled photo.

1. Identify substrate, coating, wear and real scale. Collect neutral color reference and several highlight angles; use diffuse light, fixed white balance/exposure, a gray reference and scale marker. Avoid clipping, mixed illumination and phone HDR; retain originals. If the only reference is an uncontrolled photo, document uncertainty and match appearance across lights rather than claiming measured values.
2. Build base color from areas without deep shadows or baked highlights; remove uneven lighting conservatively. Compare linear-color values in the renderer under neutral light before adding grade. Infer roughness by highlight width against a roughness wedge at matched viewing angles and lighting. Treat bare conductors as metallic and painted, rubber or dusty surfaces as dielectric; mask genuine transitions instead of guessing metalness from brightness.
3. Assemble sRGB base color and linear roughness/metalness/occlusion maps. Verify packing and normal-map orientation in the target renderer, measure texture scale against known geometry, and tune normal intensity using grazing shots. Compare calibrated reference crops under diffuse, directional and overcast lighting; log where the material still differs and repeat.
4. Build a mobile tier using one small packed map, low-resolution tiling normals or a flat normal where silhouette dominates, and restrained environment reflections. Keep material classification, average color and roughness contrast before spending on subtle detail. Compare reflective and wet materials under identical cameras. Measure memory and draw calls; do not assume a texture resolution fits every device.
5. Test wet rubber, anodized alloy, matte plastic and glossy paint in daylight and dusk; check UV seams, mip shimmer, exposure, color management, mobile degradation, and photos with unknown lighting. Store controlled screenshots and performance measurements separately from the synthetic fixture.

Example: an orange painted fairing is dielectric even if its glossy highlight is bright; exposed aluminum at a chip gets a metal mask. Common mistakes: sampling a highlight as base color, storing roughness as sRGB, baking ambient shadows into albedo, and clipping highlight detail. Edge cases: layered metal flakes, dirt coverage, clear coats, mixed lighting and compressed normals.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-real-materials.yml).

## EMBER/RIDGE: Player track editor and sharing

Credit: Studio-authored EMBER/RIDGE skill.

1. Define a versioned document with stable IDs, bounded transforms, template asset IDs, a start and directed checkpoint graph. Store only data, no scripts, external assets or executable fields. Assign objects explicit roles so gates and decorations are not inferred from names.
2. Implement Place → Edit → Validate → Test → Return. Use a ghost preview, grid/angle snapping toggles, placement bounds and labeled touch actions. Record changes as reversible commands; coalesce a continuous drag into one history entry. Keep the authored draft and test clone separate.
3. Validate schema, finite bounds, IDs and references before building meshes. Then validate gate reachability, directed order, adequate clearance, closed circuit or finish reachability, and limits for low-end devices. Highlight offending objects and distinguish errors that block tests/sharing from warnings that allow either.
4. Test drive with the same collision geometry used in play. Allow quick reset and return camera focus to the last edited piece. Invalidate the previous test pass when any gameplay geometry changes. Keep immutable validated revisions for shared downloads.
5. Export compact JSON with schema version and template IDs. On import use byte and item limits, an allowlisted schema and a separate staging draft. Never overwrite an existing track or publish a revision silently. Test undo/redo, incomplete circuits, unreachable gates, invalid files, and touch editing on a small screen.

Example: deleting a checkpoint endpoint highlights its dangling edge; fixing the edge allows a new test lap but does not automatically publish. Common mistakes: visual mesh differs from collider, hidden snapping changes elevation, import overwrites drafts, and testing stale revisions. Edge cases: two gates overlap, draft restored at older versions, cyclic alternate, and optional decorations exceed budget.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-track-editor.yml).

## EMBER/RIDGE: Photo mode camera controls and export

Credit: Studio-authored EMBER/RIDGE skill.

1. Enter from a paused solo race or an immutable replay frame. Snapshot gameplay camera, frame, exposure settings and input focus. Never slow or freeze a live multiplayer match; offer a replay-based alternative. Pause AI, particles and motion sampling deliberately so screenshots are stable.
2. Implement touch orbit, pan, zoom and reset with labeled alternatives. Separate camera travel radius from lens FOV. Sweep against scene collisions, clamp near/far limits and preserve the subject when switching orbit targets. Use frame-independent smoothing and reduced-motion controls.
3. Keep exposure, grading, depth of field and vignette as reversible local settings. Offer a neutral reset and display a cropped safe-area frame for 9:16 and landscape. Disable aggressive effects on low tiers; do not alter gameplay rendering or physics when exiting.
4. Render the backdrop and subject to a dedicated capped target with HUD hidden by default. Use actual encoded type and dimension for filename; avoid stretching to fit a preset. Show Save only after blob creation succeeds. Share only on explicit player action where available, with local download fallback and no unsolicited upload. Reject inaccessible textures before export and restore temporary render state even after an error.
5. Test focus return, pause ownership, camera clipping, portrait crops, mounted UI, orientation changes and low-memory export. Capture sample files on actual devices and check dimensions and decoder compatibility. Fixture checks caps and state decisions, not image quality.

Example: a requested 3840×2160 crop with a 1920-pixel max becomes 1920×1080; no simulated 4K label. Common mistakes: screen-capturing UI and private overlays, distorting aspect ratio, blocking live multiplayer, and leaving the camera altered after cancel. Edge cases: encode returns null, invalid dimensions, unavailable share dialog and interrupted context.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-photo-mode.yml).

## EMBER/RIDGE: Vehicle customization and balance

Credit: Studio-authored EMBER/RIDGE skill.

1. Create a catalog with stable vehicle, slot, part, paint and vinyl IDs. Store cosmetic layers separately from functional equipment. Define compatibility by vehicle and slot, including conflicts and required companions. Keep the canonical vehicle baseline immutable.
2. In the garage, edit an isolated preview. For paint use authorized palettes and a consistent neutral light rig. Vinyl layers use bounded UV position, scale, angle and deterministic layer order; mirror explicitly rather than combining two transforms that might flip text. Limit layer count and precompose on low-tier devices. Do not accept arbitrary remote textures.
3. Derive stats from the validated slot list and baseline, not from cached preview bars. Slot modifiers should expose trade-offs: lighter tires could improve response but reduce durability, for example. Clamp final values and use fixed composition order. Cosmetic changes never alter grip or ranked class. Define class budgets on the authority, and test extreme combinations on the same track and tires.
4. Confirm only a complete compatible loadout. Persist versioned IDs and transforms, not derived numbers; migrate retired IDs to documented defaults while retaining the original save if validation fails. Keep the last committed setup on cancel. Ranked races use a validated snapshot locked at countdown.
5. Test purchase-free presets, blocked part combinations, paint and vinyl independence, unknown IDs, duplicate slots, removed assets, mirrored text, pause during preview, and save/reload. Inspect visual seams and frame cost on a real phone; contract fixtures do not prove game balance.

Example: a +45 kW part paired with a 230 kW baseline and 250 kW class cap resolves to 250 kW in the preview and consumes the appropriate class budget; changing orange paint to black changes nothing in the stat model. Common mistakes: treating painted metal as bare metal, counting the same slot twice, silently switching a retired part and allowing race-time tuning. Edge cases: invalid transforms, old saves, loading failures and tier-specific materials.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-customization.yml).

## EMBER/RIDGE: Civilian traffic AI and collision avoidance

Credit: Studio-authored EMBER/RIDGE skill. Intended for fictional racing simulation, not real vehicle control.

1. Author directed lane splines with speed profiles and intersection connectors. Validate connectivity, lane direction and clearance. Advance lane state by arc length on a fixed simulation step; use a spatial index to find nearby leaders and conflicts without scanning every car.
2. Compute bounded steering and acceleration targets from a lookahead point and the leader gap. Assign explicit states approach, queue, cross, recover and despawn. At red or unavailable intersection, stop before the line; a car already in the conflict zone should clear it when safe rather than stopping solely due to a changed light.
3. Reserve intersection conflict zones using deterministic ordering. For a lane change require both front and rear clearance plus target lane validity, hold a short commitment window and avoid oscillation. If clearance closes during the maneuver, apply bounded easing or braking; never teleport into an occupied lane.
4. Model panic as brief braking, horn and reduced speed bias with cooldown, not sudden random swerves. Enable virtual-sensor fallback when state is invalid: hold lane and brake conservatively. Limit spawn to collision-ready lanes outside view, with capacity and gap checks; distant agents can use lower update rates without changing intersection ownership.
5. Exercise queued red lights, simultaneous arrivals, blocked exits, sudden player intrusion, wet braking and long traffic jams. Track contacts, hard braking and starvation; add controlled recovery only at safe despawn/respawn sockets. Tune density after profiling physics budget and visible traffic continuity.

Example: a civilian with sufficient front gap but insufficient target-lane rear gap stays behind instead of forcing a merge. Common mistakes: responding only to front gaps, deadlocking a blocked intersection, abrupt steering noise, recycling a visible car and allowing low-rate traffic to reserve a zone twice. Edge cases: signal changes mid-crossing, missing lane connector, overlapping spawns, zero-length lanes and replay determinism.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-traffic-ai.yml).

## EMBER/RIDGE: Breakable racing props and debris budgets

Credit: Studio-authored EMBER/RIDGE skill. Scope: fictional track props only.

1. Give each prop a stable ID, simplified collider, impact threshold, available pre-fractured variants and reset policy. Distinguish lightweight cones that tip from fences with one scripted break. Author collision and visual proxies together, then check normal orientation and unit scales.
2. Gather simulation contact events once per tick. Rank candidates by normal impulse (or a normalized engine equivalent); suppress repeated events for the same broken prop and ignore tangential brushes. Use seeded variant choice from prop ID and race tick; on replay replay the event rather than re-running contact decisions.
3. Separate meaningful collision from visual fragments. Keep authoritative colliders for any gameplay-relevant part; short-lived visual debris must never affect rank or steer cars. Bound spawn energy, avoid initial overlaps and use cheaper visual particles in low tiers. Keep identical prop gameplay behavior across graphics tiers.
4. Set budgets for live fragments and spawn per tick. Recycle distant cosmetic pieces at expiry, below speed threshold after settling, on chunk eviction, and on reset. Cancel pending effects before returning pooled handles; on pool exhaustion drop cosmetic fragments rather than skipping the gameplay break. Profile dense collisions on target phones.
5. Test brushes, hard hits, duplicate contacts, multi-car pileups, low-memory tier, chunk reload and rewind. Check the prop stays broken across unloaded chunks if the race rules require persistence. Measure worst-case frame cost and memory separately from synthetic policy tests.

Example: a fence with threshold 20 breaks at normal impulse 25 even if only two of its six decorative fragments fit the pool. Common mistakes: fracturing every mesh at runtime, spawning near-infinite pieces, awarding repeated points, and mistaking a brush for a hard hit. Edge cases: prop already unloaded, invalid impulse, race reset and recycled handles stale in callbacks.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-prop-breakage.yml).

## EMBER/RIDGE: Spectator stands, animation LOD and sound

Credit: Studio-authored EMBER/RIDGE skill.

1. Place seating in authored sections. Give seats stable IDs and a seeded choice of spectator model, palette, animation offset and occupancy. Keep entrances clear and bound variant counts to avoid one draw call per person. Profile nearby and distant stands separately.
2. Animate near groups with a small rigged or baked loop palette; use instanced baked silhouettes at middle distance and stands baked into a distant mesh or billboard. Use distance hysteresis and cap per-frame transitions. Preserve silhouette, colors and approximate pose timing across tiers. Never change crowd density every time the camera turns.
3. Drive idle-to-cheer through race events (pass, overtake, finish), a per-section cooldown and a stable event ID. Schedule small seeded offsets, vary amplitude and decay back to idle. Update far sections at a lower rate while preserving timing. Replay seeking clears queued reactions and rebuilds from the replay tick.
4. Give each stand a positional ambient bed and a few pooled cheer one-shots rather than hundreds of emitters. Prioritize nearby stands, cap crowd voices, and duck crowd audio under important race cues using smooth ramps. Provide independent crowd volume; preserve visual feedback when muted.
5. Test entry to stands, reverse direction, repeated laps, fast camera cuts, mute, reduced motion and low-tier phones. Measure draw calls, average and p95 frame time, audio peaks and concurrent voices. The fixture validates policy settings, not appearance or loudness.

Example: near-detail enters inside 40 m and stays until past 48 m to avoid toggling at a distance boundary. Common mistakes: synchronized cheer loops, individual audio emitters, excess animation bones and instant LOD flips. Edge cases: no spectators, replay direction switch, occluded stands, identical event IDs and sound clipping at the finish.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-spectator-stands.yml).

## EMBER/RIDGE: Open-world streaming on low-memory phones

Credit: Studio-authored EMBER/RIDGE skill.

1. Partition terrain into stable chunk IDs; each owns its collision, visual tiers, bounded spawn descriptors and dependencies. Shared assets use reference counts. Keep coarse worldwide landmarks resident and make high-detail rooms/chunks separately replaceable.
2. Predict near-future demand using route direction and speed; reserve collision-critical chunks before decorative chunks. Start load at a smaller entry threshold and retain until a wider exit threshold. Use distance-to-arrival and estimated bytes/transcode time to rank requests. Apply bounded concurrency and pause optional work on a sudden route change.
3. Stage fetch → decode → GPU upload → activation. Budget time and bytes per frame for uploads. Keep coarse meshes until high detail is ready; crossfade in a short overlap and match boundary silhouette, lighting and road elevations. Never let a car enter a chunk with missing collision: keep the previous safe route or stop at an authored transition.
4. Budget peak memory as resident + decode scratch + upload overlap, not just downloaded bytes. Evict distant unpinned chunks first, release dependencies exactly once and cancel stale requests with a generation ID. Keep selected physics and mission state outside the visual chunk; restore it by stable IDs after reload. Start low on Redmi 8-class hardware and measure real peak memory, frame time and thermal drift before committing limits.
5. Run high-speed seam crossings, sustained backtracking, teleport, low-bandwidth or offline, context loss and repeated load/unload. Track unresolved dependencies, eviction/reload counts, late collision, pop-in and p95 frame time. A fixture checks budget/pinning logic, not hardware performance.

Example: with a 100 MB illustrative budget and 80 MB resident, a request needing 12 MB resident plus 12 MB scratch is deferred or preceded by eviction. Common mistakes: no hysteresis, freeing pinned assets, treating fetch success as readiness and overcommitting during decode. Edge cases: aborted uploads complete late, client backgrounds mid-stream, stale generation and two owners share one texture.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-world-streaming.yml).

## EMBER/RIDGE: Minimap, GPS line and checkpoint guidance

Credit: Studio-authored EMBER/RIDGE skill.

1. Project world X/Z into a documented map frame with consistent origin, units and handedness. Translate by map center, optionally rotate by inverse car heading, scale, then apply screen Y inversion once. Keep markers and route segments on the same transform. Offer north-up and heading-up and smooth presentation without altering progress.
2. Build the GPS line from the validated directed route graph. Snap to compatible road segment using lane, heading, height layer and prior segment rather than nearest point alone. Trim line behind the player and show future bends with a bounded lookahead. Reroute only after sustained off-route evidence and use generation IDs to discard out-of-order results.
3. Display the next required checkpoint as a numbered shape with border contrast; pair route color with pattern or thickness. Clip line segments correctly and indicate off-screen objectives at the edge. Group distant rivals and hide decorative icons before shrinking labels. Give route instructions a brief non-color cue and avoid announcing position each frame.
4. Read checkpoint completion from the authoritative race event, not map proximity. Keep branch choice, missed gate and wrong-way state distinct. If no route exists, display a recoverable no-route message and last known direction instead of drawing a straight path through walls. Preserve map preferences through menus and reset stale smoothing after teleport.
5. Test stacked roads, route loops, rapid orientation changes, reverse, missing data, small viewports, high-contrast settings and stale reroutes. Verify a rendered route visually on a phone; synthetic math checks no actual readability.

Example: a car under a bridge should remain on the lower road even if its X/Z coordinates match the bridge centerline. Common mistakes: rotating icons twice, using screen distance to award checkpoints, letting the GPS flicker across branches, and relying on color only. Edge cases: zero scale, teleport, missing checkpoint event and offline route bounds.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-route-ui.yml).

## EMBER/RIDGE: Local saves, migrations and recovery

Credit: Studio-authored EMBER/RIDGE skill.

1. Persist intentional durable state: settings, progression, validated loadout IDs, earned unlock IDs and explicit checkpoints. Recompute derived stats, render objects, live traffic, volatile lap timers and cached paths; do not save credentials, private identifiers or ranked outcomes as locally authoritative. Set separate size limits for replays and content drafts.
2. Define an envelope with a schema version, monotonically increasing local sequence and bounded payload. Validate types, finite ranges, enums, allowed keys and stable IDs at load. Distinguish missing, corrupt, unsupported newer version and permission denied. For lightweight settings, localStorage may suffice; use a transaction-based store for larger records or related writes. Do not claim multiple localStorage writes are atomic.
3. For small saves, maintain two slots. Write the full candidate to the inactive slot, read it back and validate it, then update the commit pointer only after verification. Preserve the last committed slot; if quota or pointer write fails, surface unsaved state. On load prefer a valid pointed slot, then recover the other valid slot if needed. A failed write must not mark a save successful. Use one writer or transaction/revision checks to avoid cross-tab lost updates.
4. Migrate one version at a time on a copy. Validate input and output of each migration, record recognized removed catalog IDs, then commit only a complete result. Keep a newer unsupported save untouched and ask the game UI to show an export/recovery path rather than replacing it with defaults. Expose a safe manual export and separate reset control.
5. Test interruption before and after pointer commit, denied storage or full quota, malformed JSON, migration failure, unsupported versions, older backup and duplicate writes. Debounce ordinary settings autosave but commit meaningful progress immediately. The fixture exercises selection and migration logic, not actual browser crash durability.

Example: if a v2 save moves volume into settings, preserve XP exactly during migration; a corrupted active JSON record falls back to the valid backup. Common mistakes: saving live simulation objects, resetting after one parse error, persisting stale calculated stats, and treating write attempts as success. Edge cases: private browsing, disk pressure, two tabs, legacy missing fields and a save from a future game build.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-local-save.yml).

## EMBER/RIDGE: Personal-best ghost racing

Credit: Studio-authored EMBER/RIDGE skill.

1. At lap start bind track revision, ruleset, car class and simulation tick rate. Record timestamped poses, checkpoint ticks and reset flags; do not record names or unrelated inputs. Commit only a completed legal lap into a bounded ring and keep the previous best on a cancelled/invalid race.
2. Render ghost as a noncolliding translucent entity with stable readability over bright and dark road surfaces. Hide or dim it near the player; expose opacity/off controls. Play on the attempt clock, not wall time. Bracket samples for interpolation; snap on explicit resets and never extrapolate after the final tick.
3. Compare split time on matching checkpoint IDs, never nearest Euclidean position. A negative player-minus-ghost delta means ahead. Show pending when no matching split exists; avoid hard-to-read rapid delta changes. For alternate routes comparable only at common checkpoints, withhold continuous deltas until a common gate.
4. Version storage and validate before playback. Reject incompatible track revisions or sample overflow. Maintain monotonic ticks, allow bounded resampling, and make seek reconstruct the same pose independently of prior playback. A different car class is practice-only unless equivalence is explicitly designed.
5. Test reset, invalid lap, pause, resize, backwards seek, close overlap and offline storage failure; verify one lap at several render rates and inspect repeatability. The fixture does not render a ghost.

Example: player hits gate 2 at 12.1 s, recorded ghost at 12.4 s, display −0.3 s. Common mistakes: placing a collider on the ghost, mismatching track versions, using frame count for time and showing invalid comparison at an unmatched gate.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-ghost-racing.yml).

## EMBER/RIDGE: Local leaderboards and scoped resets

Credit: Studio-authored EMBER/RIDGE skill.

1. Key boards by mode, track revision, car or rules class and assists policy. Use integer tick or millisecond times; keep drift-score ordering separate from lap-time ordering. Record only completed valid runs and stable attempt IDs, not online identity. Keep old revisions labeled rather than blending them into current ranks.
2. Specify sorting per mode: time ascending or score descending; if genuinely tied, show a shared rank and use persisted insertion sequence then attempt ID for stable display. Do not infer ordering from wall-clock time. Validate finite bounded scores and times before sorting. Round display separately so apparent ties are explainable.
3. Serialize each board with a schema version and a size cap. Update idempotently by attempt ID and retain the top entries. For personal-best-only views, keep one entry per local profile without silently removing data from the full board. Save transactionally where possible; signal quota failures rather than presenting unsaved records as durable.
4. Reset only the selected board after a clearly labeled in-game confirmation. Keep unrelated modes, settings, replays and progression unless a separate action explicitly selects them. Use a revision/epoch so a delayed write from before the reset cannot restore deleted rows. Offer local export first if supported.
5. Verify ties, cutoffs, duplicate attempts, clock changes, unavailable storage, corrupt rows, non-current track revisions and scoped reset while a race ends. Readability and keyboard focus require actual UI testing.

Example: two 63,125 ms attempts share rank 1; persisted insertion order decides which appears first. Resetting time trial leaves drift records intact. Common mistakes: sorting formatted strings, using one global reset key, and claiming device-local data is a global ranked result.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-local-leaderboard.yml).

## EMBER/RIDGE: Accessible racing controls and cues

Credit: Studio-authored EMBER/RIDGE skill.

1. Inventory critical cues: next gate, wrong way, race start, collision warning and pause. Pair color with a shape, icon, label or pattern, and sound with text or visual equivalent. Verify bright/dark backgrounds and visually distinct palettes; color simulation is a screening step, not user testing.
2. Define an optional one-hand mode with left/right mirrored thumb zones and selectable auto-throttle plus clearly reachable brake and pause. Avoid requiring simultaneous distant inputs. Allow remapping, reject conflicting bindings, and clear held inputs on blur, pause and pointer cancellation. Preserve keyboard navigation and an easy restore-defaults control.
3. Respect larger text and configurable HUD scaling; reflow captions and warnings before shrinking fonts. Keep essential cues outside unsafe screen insets. Ensure focus visibility and restore it after pause/settings. Test common long strings and both portrait and landscape.
4. Caption meaningful cues with named sources and brief direction where useful. Independent subtitle and voice volume controls are required; muting the game must not remove selected captions. Deduplicate repeated cues and rate-limit spoken/screen-reader announcements. Provide reduced motion and non-flashing alternatives.
5. Verify muted races, one-hand completion, keyboard focus, narrow layout at large text, captions during rapid cues, and change settings mid-race. Collect feedback from users of the intended interaction modes before claiming real accessibility.

Example: an upcoming turn uses an arrow and label as well as an orange cue, while the voice alert also has a subtitle. Common mistakes: color-only gates, captions covering controls, auto-throttle continuing during pause, and rendering HUD text only in canvas with no accessible equivalents.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-race-accessibility.yml).

## EMBER/RIDGE: Procedural engine, skid and siren tuning

Credit: Studio-authored EMBER/RIDGE skill.

1. Expose RPM, normalized load, gear, tire slip, speed, grounded state and material from the simulation. Clamp invalid telemetry, map stopped and idle separately, and smooth each parameter over elapsed time. Use a short scripted replay for repeatable changes; audio must never feed back into race state.
2. Start with a four-stroke firing-rate target of RPM × cylinders / 120 for evenly spaced cycles, then listen against the intended fictional engine character. Build a harmonic stack with limited upper partials, filtered intake and exhaust noise, and load-dependent gains. Use band-limited sources and omit partials close to Nyquist; retain continuity through pitch ramps. Crossfade across RPM bands and add a short unload transient at shifts instead of restarting the oscillator.
3. Map tire slip to filtered noise with surface-specific bands. Require contact and minimum speed; use separate entry/exit thresholds to avoid flutter. Ramp gain and filter cutoff when grip changes. For the fictional siren, modulate oscillator frequency smoothly between two bounded tones and put it on its own adjustable cue bus; fade at spawn/despawn rather than popping.
4. Gain-stage each bus independently, retain margin while engine+skid+siren overlap, and monitor both peak and mono intelligibility. Duck ambience instead of pushing the siren louder. Offer a reduced dynamic range preset and independent cue control, with visual equivalents. Stop suspended audio cleanly on pause, and resume only with confirmed context availability.
5. Compare level-matched A/B passes for idle, throttle sweep, shifts, wet drift, siren pass and background resume. Listen on headphones and a phone speaker; log clipping, masking, ramp glitches and CPU source counts. The fixture tests math, not audio output.

Example: an evenly spaced four-cylinder four-stroke at 3000 RPM gives 100 firing pulses per second; shape the exhaust vowel using low harmonics without making the fundamental the only audible component. Common mistakes: sharp gain steps, treating RPM as frequency directly, scoring airborne skid noise, phase resets, clipping on overlaps and showing a cue while the audio has not started. Edge cases: invalid RPM, interrupted audio, missing asset fallback and multiple rivals.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-synthesis-tuning.yml).

## EMBER/RIDGE: Desert, city and rain environment themes

Credit: Studio-authored EMBER/RIDGE skill.

1. Define a theme sheet with palette, silhouette, surface story, signature props, sky, ambience and visibility targets. Keep course-critical gate shapes and road markings shared; palette is not the only cue. Author references or use free assets only after verifying their permissions and credit.
2. Desert: use warm ground, cooler shadows and wind-shaped silhouettes. Put low-cost distant haze behind the playable road; keep dust thin at gates and braking areas. City: use facade modules, height rhythm and coherent emissives, keeping intersections readable. Bake static lighting where usable. Rain: use desaturated ambient light, bounded low-resolution reflections and localized wet cues; reserve strong highlights for readability.
3. Build a small material palette with shared shaders and instancing. Scale distant detail, reflection quality, particles and lights first. Treat atmosphere and wet visuals separately from traction rules so low graphics do not change play. Blend theme boundaries with matched fog and exposure; keep silhouettes rather than every prop.
4. Author a deterministic test lap across transition zones. Capture approach shots at speed and freeze the highest-cost scenes. Test visual distinction on a small screen, consistent navigation cues, exposure changes, reflection clipping and device budgets. Mark aesthetic/device checks unverified until measured.
5. Review collision proxies as well as visuals. Keep foreground props out of necessary sight lines, ensure decorations match scale, and validate the low tier before finalizing art. No themed asset pack is required for the fixture.

Example: a rain tier may disable reflections and reduce particles but must preserve the next-gate arrow and wet-grip profile. Common mistakes: neon signs competing with signals, dust obscuring route borders, relying on color alone and changing grip with graphics quality. Edge cases: low sun beyond an urban canyon, tunnels, long straight reflections and transitions mid-replay.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-environment-themes.yml).

## EMBER/RIDGE: Skid marks and tyre smoke systems

Credit: Studio-authored EMBER/RIDGE skill.

1. Sample fixed-tick tyre contacts with position, normal, surface, grounded flag, wheel slip and speed. Start skid visuals above a calibrated threshold and release below a lower one. Clamp or drop invalid samples. Never emit from airborne wheels or by reading wheel spin alone.
2. Lay bounded ribbon segments using contact normals and wheel width, separated by distance rather than frame count. Snap a new strip on teleport, contact loss, sharp normal resets or surface discontinuity. Offset only enough to prevent z-fighting without making the marks float. Store lifetime and material in a bounded ring per chunk.
3. Emit pooled smoke from the contact patch with deterministic seed, wind and a capped rate proportional to slip and speed. Fade independently of emission so smoke drifts naturally after the slide; use fewer/lower-alpha particles on low-tier devices and prevent excessive overdraw. Map wet asphalt to spray and dirt to dust instead of uniform white smoke.
4. Separate visual tier from scoring and physics. Cap bursts, age offscreen particles by tick, return buffers on reset, and release pooled handles on eviction. Compare equal race telemetry across tiers to confirm identical behavior and stable cue visibility.
5. Inspect replay, airborne transitions, long donuts, rain, chunk crossings, reverse and low memory. Log per-wheel strip count, draw calls, overdraw and worst-case smoke frame cost. The fixture covers emission policy, spacing and fade only.

Example: a brief contact loss after a curb forces a new strip; no ribbon spans the airborne gap. Common mistakes: emitting each render frame, leaving decals forever, spawning smoke in place, and hiding brake cues in dense VFX. Edge cases: zero-length normals, surface asset missing, teleport, exhausted decal ring and replay seek.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-skid-effects.yml).

## EMBER/RIDGE: Cosmetic dents and scratches

Credit: Studio-authored EMBER/RIDGE skill. Cosmetic visuals never modify driving performance.

1. Divide the body into stable visual panels with authored damage bounds and material masks. Keep rigidbody, collision shell, wheel geometry, mass and tuning outside this subsystem. Consume validated impact events with stable tick IDs, normal impulse and panel-local point.
2. Map light impacts to scratch decals and moderate ones to a bounded dent blend shape; choose among authored variants with stable per-event seeds. Clamp local deformation and avoid moving attachment points, plates, headlights or wheel clearance. Use panel-local coordinates so decals follow the car across respawn or camera changes.
3. Coalesce repeated contacts and cap decals/morphs per panel. Keep a low-tier appearance preset: baked overlays and fewer blend shapes rather than runtime mesh reconstruction. Only cosmetic budgets may differ by tier. Preserve race damage presentation as a replay event stream with a reset flag.
4. Define exactly when cosmetics reset: repair menu, new race or explicit reset. Do not persist graphics handles or edit the shared vehicle asset. Destroy decal handles at eviction, invalidate pending work by generation and clear replay state when seeking back across the hit.
5. Test increasing impact, repeated traffic contact, opposite panel, cartoony over-deformation, low tier, online snapshots and replay determinism. Compare lap and physics telemetry with visuals enabled vs disabled. Review scratches from near and far and check for z-fighting separately.

Example: three small hits allocate at most two scratches on a panel; physics remains byte-for-byte unaffected by that cosmetic state. Common mistakes: mutating a shared mesh, attaching decals in world space, applying the same hit repeatedly and tying paint damage to grip. Edge cases: missing panel, invalid impulse, reusing a parked model and a seek before the hit.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-damage-visuals.yml).

## EMBER/RIDGE: Day-night lighting and headlights

Credit: Studio-authored EMBER/RIDGE skill.

1. Define normalized simulation time and a loop: dawn, noon, dusk, night. Sample authored curves for sun altitude, sky, ambient fill, fog and exposure. Blend the end to the start of the loop. Bind replay to a recorded epoch and race tick, not local wall clock; freeze offline paused races consistently.
2. Place sun and moon lights by authored paths. Fade sun around the horizon and bring up cool moon/sky fill without a discontinuity. Test reflective materials against changes in sky and exposure. Recompute expensive probes only at chosen key moments, with crossfade.
3. Set headlights from ambient luminance using separate on/off thresholds and an optional driver override. Use stable beam shapes aimed with vehicle attitude, but avoid many shadow-casting sources on mobile. Keep meaningful illumination and reflectors on the low tier via baked road-edge lighting or projected non-shadowing light. Never let dark treatment erase route geometry or cue contrast.
4. Keep race and UI readability independent of grading. Add redundant checkpoint shapes and signs; check night glare, tunnel entry and backlit sunrise. Disable strong exposure pumping or rapid flashes in reduced-effects mode. Allow time-of-day queue changes only at controlled boundaries.
5. Test midnight wrap, pause and replay, invalid time, manual override, dusk hysteresis and low-tier light limits. Compare a repeatable test lap on both tiers; the fixture checks time and decisions, not rendered lighting.

Example: automatic headlights enter below luminance 0.25 and remain on until luminance reaches 0.35. Common mistakes: guessing time from the phone, snapping sky color at midnight, all headlights casting shadows and obscured directional signage. Edge cases: fog at noon, tunnel exit, missing light probe and replay seek.

[Dedicated synthetic Actions fixture](.github/workflows/ember-ridge-day-night.yml).
