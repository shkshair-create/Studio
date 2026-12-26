# Paisa Card

Convert an amount on request. Use the free, no-key USD feed at https://latest.currency-api.pages.dev/v1/currencies/usd.json. Make one HTTPS fetch with a timeout; send no personal data or user-entered amounts. If the feed fails, do not invent rates. Cite its date, show both currencies, and round only for display. Label it an estimate that excludes provider fees and is not a quote.

Source: https://github.com/fawazahmed0/exchange-api (CC0-1.0).

```js
function paisa(feed, amount, from, to) {
  if (typeof amount !== 'number' || !Number.isFinite(amount) || amount < 0) throw Error('Invalid amount');
  if (typeof feed?.date !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(feed.date)) throw Error('Missing rate date');
  const rate = code => {
    if (typeof code !== 'string' || !/^[a-z]{3}$/i.test(code)) throw Error('Invalid currency');
    code = code.toLowerCase();
    if (code === 'usd') return 1;
    const table = feed.usd;
    if (!table || !Object.hasOwn(table, code) || typeof table[code] !== 'number' || !Number.isFinite(table[code]) || table[code] <= 0) throw Error('Rate unavailable');
    return table[code];
  };
  const value = amount * (rate(to) / rate(from));
  if (!Number.isFinite(value)) throw Error('Result out of range');
  return {value, date: feed.date};
}
```
