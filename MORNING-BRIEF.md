# Morning Brief

On request, summarize local weather and, if requested, a currency estimate using [Paisa Card](PAISA.md). Use only user-selected city-level coordinates. For non-commercial use only, query Open-Meteo forecast for current=temperature_2m, temperature_unit=celsius and timezone=auto with one bounded request, and credit Open-Meteo. If commercial or use status cannot be established, omit this weather source rather than using a paid endpoint. Label the weather time and currency source date separately. Missing fields stay unavailable; never infer a result. No automatic delivery, keys, private location history, or paid calls.

```js
function brief(weather, paisa) {
  const w = weather?.current;
  return {weather: typeof w?.time === 'string' && Number.isFinite(w.temperature_2m) && weather.current_units?.temperature_2m === '°C' ? {time:w.time,celsius:w.temperature_2m} : null,
    currency: typeof paisa?.date === 'string' && Number.isFinite(paisa.value) ? {date:paisa.date,value:paisa.value} : null};
}
```
