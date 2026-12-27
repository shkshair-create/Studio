# Professional 3D Game Skills — Expansion

Use alongside [the core guide](PRO-3D-GAME-DEVELOPMENT.md). Before building, record the engine, target hardware, frame budget, visual references, control schemes and one complete playable loop. These are agent playbooks, not installed engine features.

## 1. Rendering, assets and audio
- **Asset pipeline:** Standardize units, axes, pivots and export presets; validate imports with a reference-size prop and animated character. Track licenses and attribution.
- **PBR and lighting:** Verify texture color spaces, texel density and material response in neutral, bright and dim lighting. Test exposure, shadows, atmospheric effects and cinematic framing on the target device.
- **Animation:** Set skeleton and root-motion ownership, blend locomotion, use IK for contacts, and test retargeting, transitions, foot sliding and clipping.
- **VFX and sound:** Budget transparent overdraw, pool particles, and preserve gameplay readability. Separate music, ambience and SFX buses; test spatial cues, mono mix, mute and captions for essential cues.

## 2. Gameplay, world design and AI
- **Core loop and levels:** Define player verb, challenge, reward and retry. Greybox first; test navigation, landmarks, onboarding and checkpoint spacing with a first-time player.
- **Movement and physics:** Separate input, simulation and camera. Test slopes, stairs, moving platforms, camera collision and high-speed impacts at target frame rates.
- **Enemy AI:** Define perception, investigation, pursuit and recovery states. Test blocked and lost paths, group spacing and reaction times. Add state and path debug overlays.
- **Progression and persistence:** Keep authored data separate from runtime state. Version saves; test interrupted writes, migration, checkpoint restore and duplicate reward prevention.
- **Multiplayer when needed:** Define authority per entity, test replication and reconciliation under latency, packet loss and reconnect.

## 3. UX, accessibility and mobile performance
- **HUD and menus:** Prioritize actionable feedback, safe areas, readable scaling and stable focus. Test pause, settings and restart with controller, keyboard and touch as applicable.
- **Accessibility and localization:** Offer remapping, subtitles, motion reduction, and non-color-only cues. Verify translated text expansion and controller-only navigation.
- **Performance:** Profile a repeatable route on representative low-end hardware. Measure frame times, memory, loading and thermal behavior; tune LOD, culling, streaming, compression and quality tiers against explicit budgets.

## 4. Tools, QA and release
- **Build pipeline:** Validate imports and scene references; pin tools and verify a clean checkout can reproduce the build.
- **QA:** Smoke-test launch, core loop, pause/resume, restart and save/load. Add input, navigation and collision regressions; record build ID, platform and reproduction steps.
- **Release:** Verify installation and upgrades, audit licenses and packages, and retain a known-good build with rollback notes.

## Parallel integration contract
Run the four workstreams above against the same vertical slice. Agree scene ownership, input/event interfaces and budgets first. Each stream delivers changed paths, run instructions, measured acceptance results and open risks. Label untested hardware explicitly; documentation alone is not evidence of a working game.
