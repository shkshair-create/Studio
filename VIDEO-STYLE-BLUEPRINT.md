# Video Style Blueprint

Video-focused companion to [Passive Reverse Engineering](PASSIVE-REVERSE-ENGINEERING.md). Input: public reference link or authorized local clip, plus optional original narration. Use public playback, user-provided frames/timecodes, or existing approved media tools only. Do not bypass restrictions or download from YouTube without permission. No paid tools. If visuals or audio cannot be inspected, mark those fields unverified; do not guess from metadata.

## Reference observations
- Hook: timestamp first promise, visual change, payoff, and map reveal. Record edit counts over sampled windows, median shot duration, faster/slower segments, cuts, transition types and purposeful pauses. Separate observations from guesses.
- Captions: sample timestamp, font category (exact family only if verified), estimated color, position as frame percentages, max lines, outline and animation.
- B-roll: tag shot roles (map, archival, establishing, detail, animated data), connection to narration, and source/license needs.
- Audio and color: note audible beats, cut-to-beat examples, music ducking, SFX, contrast, saturation and warmth; do not invent a BPM, LUT or grade settings.

## Geography edit handoff
Create a shot list tied to the actual narration: start/end seconds, narration cue, map or B-roll brief, search phrase and source/license, caption, transition, audio cue and color target. If audio is not yet provided, label the plan provisional: 0–15s hook, 15–45s location and stakes, 45–420s evidence and regional chapters, 420–465s synthesis, 465–480s close. Once narration is available, follow its real duration, preserve speech, fact-check geography claims, and mark gaps rather than inventing audio. Use original maps, graphics, captions and cleared music; borrow general editorial techniques, not distinctive footage, scripts, or assets. Produce a timecoded Markdown table and flag timeline gaps for review.

References: [ffprobe](https://ffmpeg.org/ffprobe.html) for authorized local metadata; [Passive Reverse Engineering](PASSIVE-REVERSE-ENGINEERING.md) for inspection bounds.

```js
function blueprint(shots, seconds=480){if(!Number.isFinite(seconds)||seconds<=0||!Array.isArray(shots)||shots.length>200)throw Error('Invalid timeline');let end=0;return shots.map(s=>{if(!Number.isFinite(s.start)||!Number.isFinite(s.end)||s.start<end||s.end<=s.start||s.end>seconds)throw Error('Invalid shot range');end=s.end;return {...s,duration:s.end-s.start};});}
```
