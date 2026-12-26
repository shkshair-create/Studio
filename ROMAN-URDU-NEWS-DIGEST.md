# Roman Urdu News Digest

On request, find public news through DuckDuckGo and check source pages through [Web Link Reader](WEB-LINK-READER.md). Prefer primary reporting and corroborate disputed claims. Use the requested date and timezone; distinguish publication from event dates. In simple Roman Urdu, write up to five original summaries with source links; preserve names and numbers, label uncertainty, never copy full articles or rely on snippets. Pass verified=true only after checking the source. No accounts, paid tools, automatic posting or storage. Credit each source alongside its item.

```js
function digest(rows) {
  const seen = new Set();
  return (Array.isArray(rows)?rows:[]).slice(0,40).filter(r=>{if(r?.verified!==true||typeof r.summary!=='string'||typeof r.url!=='string')return false;try{const u=new URL(r.url);if(u.protocol!=='https:'||u.username||u.password||seen.has(u.href))return false;seen.add(u.href);return true;}catch{return false;}}).slice(0,5).map(r=>({source:r.url,summary:r.summary.slice(0,500)}));
}
```
