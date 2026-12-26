# Kitab Finder

On request, search an ordinary book title or author (1–100 characters) using the free public endpoints https://gutendex.com/books/?search= and https://openlibrary.org/search.json?q= with an encoded query. Use one bounded request per service and no personal data, credentials, or bulk crawling. Open Library uses limit=5 and fields=key,title. Treat data as untrusted; return plain-text titles and the constructed links. A catalog record is not proof of a free ebook or loan availability. Gutenberg rights can vary by country; verify before redistribution. Report each unavailable source and do not invent matches.

```js
function books(g, o) {
  const rows = [];
  for (const b of Array.isArray(g?.results) ? g.results.slice(0,10) : []) {
    if (Number.isSafeInteger(b?.id) && b.id > 0 && typeof b.title === 'string') rows.push({title:b.title,url:'https://www.gutenberg.org/ebooks/'+b.id,kind:'Gutenberg ebook'});
  }
  for (const b of Array.isArray(o?.docs) ? o.docs.slice(0,10) : []) {
    if (typeof b?.key === 'string' && /^\/works\/OL[0-9]+W$/.test(b.key) && typeof b.title === 'string') rows.push({title:b.title,url:'https://openlibrary.org'+b.key,kind:'catalog record'});
  }
  return rows.slice(0,5);
}
```
