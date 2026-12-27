# Professional browser 3D game development

Use for Telegram requests to BUILD original playable 3D games, not to play or automate other games. Deliver a mobile-first vertical slice before expanding scope. No paid assets, engines or keys. Never ask for secrets in chat. Do not deploy private repo contents; publish only the intended game build.

## 1. Three.js engine
Pin a single version for Three.js and addons. Build a scene, perspective camera and renderer; resize from the viewport and cap device pixel ratio. Use requestAnimationFrame, clamp elapsed time, pause on visibility loss, and dispose GPU objects on restart. Use labeled touch controls and keyboard equivalents. Test resize, input and repeated restarts.

## 2. Realistic materials and lighting
Use glTF and MeshStandardMaterial. Treat color maps as sRGB and normal, roughness and metalness maps as data. Use metalness only for exposed metals, vary roughness plausibly, and keep scale consistent. Add prefiltered environment lighting and a directional key with tight, tuned shadow bounds. Test material channels, shadow settings and fallback lighting.

## 3. Effects
Use RenderPass, optional bloom and final OutputPass; make vignette and fine grain subtle. Pool short-lived particles; cap the count and reduce emission on mobile. Respect reduced motion and disable strong flashes. Test particle limits, expiry and low-effects settings.

## 4. Sound
Unlock Web Audio on the Start gesture, route through a master gain, and offer mute with persistent preference. Use locally bundled verified CC0 clips or synthesized sounds; do not block play when audio fails. Test unlock, mute and missing-audio fallback with a mocked AudioContext.

## 5. Visual polish
Set sky and fog together, choose a readable contrast hierarchy, and use tone mapping and exposure consistently. Provide a cheaper quality profile. Test fog bounds and quality switch without changing gameplay state.

## 6. Physics and controls
Use pinned cannon-es with a fixed 1/60-second step and bounded substeps; use cheap convex or primitive collision shapes and sync render transforms after stepping. Route buttons and keyboard to the same actions; clear input on blur or pointer cancellation. Test collision, reset and input equivalence.

## 7. Free asset intake
Check individual asset pages on Kenney, Quaternius, Poly Pizza and ambientCG. Include only items explicitly marked CC0 for this workflow; not every item on an aggregator qualifies. Record title, author, URL and license in an asset manifest, bundle only needed files, and test manifest coverage and safe relative paths. Use procedural replacements if licensing is unclear.

## Release gate
Run one named CI check per skill plus a real browser smoke test for Start, touch, keyboard, scoring, restart and mute. Mock passes are not proof of rendering or Telegram discovery. Merge only after checks pass; verify the Pages URL and sync only to the confirmed backup repository.
