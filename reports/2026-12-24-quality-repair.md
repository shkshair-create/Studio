# Caption and export quality repair — 24 December 2026, 22:15 IST

## Outcome: partial, no replacement rendered or published

The owner requested direct Public replacement uploads after full review, followed by unlisting (not deleting) each old version only after its replacement is verified live. Existing videos remain unchanged:
- https://youtube.com/shorts/1a6H9tRNBv0
- https://youtube.com/shorts/ylQIOeo-YZw
Reference studied: https://youtube.com/shorts/y4AHO2jXHm8 plus the supplied still frames. Exact demo font/preset is not established. No claim of an indistinguishable match is justified yet.

## Diagnosis and candidate changes

| Area | Observed/current gap | Candidate repair / verification needed |
|---|---|---|
| Font | Synthetic Arial 900 does not establish the reference's heavy display face | Explicit Noto Sans 900, a font offered by the owner's Typography Studio. Compare actual glyph shapes after rendering; not an exact-font claim. |
| Extrusion | Old code used generic brown depth for non-red faces | Distinct gold/red/silver shaded side surfaces, 18px down-right depth, restrained dark shadow and fine bevel. Verify against reference frames. |
| Face/halo | Old bright white highlight and diffuse glow differ from dense colored faces | Gold/red/silver face gradients and reduced halo; inspect edges over bright footage. |
| Leading/motion | Loose 175px baseline spacing and linear short slide | 155px baseline spacing, eased entry. Recheck every cue for overlap and narration sync. |
| Encoding | Saved old renderer requested 310000 b/s video, 48000 audio, 20fps | Candidate requests 8000000 video, 128000 audio, 30fps; MP4-first with VP9 fallback. MIME probe is not an encoded-file validation. |
| Media | Existing ISRO insert is 384x368; typing source 1280x720 | Upscaling does not restore detail. Obtain licensed better source or constrain small-source display. Still unresolved. |
| Review | Automated viewing describes soft inserts/banding; not a pixel-perfect comparison | New export must be watched end to end and checked for actual codecs, bitrate, dropped frames, text edges and audio sync. |

Saved candidate: [tools/four-boundaries-review.html](../tools/four-boundaries-review.html), commit 2027b83. Fresh GitHub readback exactly matched the prepared source. The first video's renderer has not yet been upgraded. [STYLE.md](../tools/STYLE.md) records the replacement sequence and unvalidated status.

## Exact recording restriction

Attempted to install the revised own-renderer script into the existing production page while preserving loaded source inputs. The browser refused before execution:

> Not run: this code reads page pixels (captureStream), which is withheld after private details were entered on this page. Use the tab's view() to see the page; code without that call runs.

No bypass attempted. No new recording, export, upload, unlisting or deletion occurred. Existing completed exports remain backups, not repaired replacements.

The browser's 20 MB file-saving ceiling is a separate potential obstacle for full-length high-bitrate files; no new file exists, so actual size is unknown. Do not compress back to the rejected bitrate merely to fit it.

## Alternative inspected

[Existing Render Signal Desk workflow](../.github/workflows/render.yml) was read. It currently accepts up to eight short text scenes, generates espeak narration and basic text-on-solid-color output; it does not accept the reviewed footage/narration or reproduce the required caption/source-card/ticker format. It was not run as a misleading quality substitute. A proper media-aware offline pipeline would require further implementation and review, plus a permitted export/upload path.

Both gift sites were read only; no changes. No charges; text/code only in Git.
