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
