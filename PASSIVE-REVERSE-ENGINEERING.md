# Passive Reverse Engineering

Produce a read-only architecture note with sources, observed facts, inferences, and unknowns. No keys, paid services, heavy decompilation, or automation against targets.

- Websites: inspect one user-specified public page using Web Link Reader or ordinary browser developer tools. Describe visible DOM landmarks, declared assets, and ordinary response metadata such as status, content type and cache directives. Do not capture cookies, auth headers, tokens, or private traffic. No scanning, fuzzing, hidden endpoint discovery, request replay, bypassing protections or exploit development.
- Media: inspect only owner-authorized local files. Use an already installed, maintained ffprobe in a network-disabled, least-privilege sandbox with resource and time limits. Accept a verified local path only, never a URL or arbitrary flags. Read container and stream metadata; omit free-text tags, GPS and other private fields. If no suitable sandbox is available, use an owner-provided sanitized probe fixture instead.
- Open-source code: read files at a pinned public revision. Trace documented entry points, modules, I/O and data flow without running untrusted code or installing its dependencies. Cite file and line references, and preserve licensing. Do not analyze cryptographic weaknesses or produce exploit guidance.

Source: [ffprobe documentation](https://ffmpeg.org/ffprobe.html).

```js
function summarizeProbe(p) {
  const clean = x => typeof x === 'string' && /^[a-z0-9_,.-]{1,100}$/i.test(x) ? x : null;
  return {container:clean(p?.format?.format_name),streams:(Array.isArray(p?.streams)?p.streams:[]).slice(0,16).filter(Boolean).map(s=>({type:clean(s.codec_type),codec:clean(s.codec_name),width:Number.isSafeInteger(s.width)&&s.width>0?s.width:null,height:Number.isSafeInteger(s.height)&&s.height>0?s.height:null}))};
}
```
