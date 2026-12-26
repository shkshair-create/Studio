# Topic Research Card

Turn public evidence into a short card: question, as-of date, up to five findings, and open questions. For each finding, keep claim, source URL and publication date, and status. Use GitHub first for project research and DuckDuckGo for broader discovery; open the primary source using Web Link Reader before crediting it. Never infer verification from search snippets or this formatter: set statuses only after reading cited evidence, and distinguish disputed from missing evidence. Do not publish, store private inputs, bypass restrictions, or use paid tools.

Source inspiration: [MCP reference servers](https://github.com/modelcontextprotocol/servers), via Studio Web Link Reader.

```js
function evidence(claims) {
  if (!Array.isArray(claims) || claims.length > 30) throw Error('Invalid claims');
  return claims.map(c=>({claim:c.claim,status:['supported','disputed','unverified'].includes(c.status)&&Array.isArray(c.sources)&&c.sources.length?c.status:'unverified',sources:Array.isArray(c.sources)?c.sources.slice(0,3):[]}));
}
```
