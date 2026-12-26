# Namaz Card

On request, look up five prayer times by city, country and local date via the free, no-account AlAdhan timingsByCity endpoint. Use a specified method when provided, otherwise show the method returned. Use HTTPS and do not send an address or a precise location, use paid geocoding, store requests, or set alarms. Show date, timezone and method; label missing times unavailable. These are calculated times and may differ from local mosque guidance.

```js
function namaz(p){const d=p?.data;if(p?.code!==200||typeof d?.date?.gregorian?.date!=='string'||typeof d?.meta?.timezone!=='string')return null;const times={};for(const k of ['Fajr','Dhuhr','Asr','Maghrib','Isha']){const t=d.timings?.[k];times[k]=typeof t==='string'&&/^([01][0-9]|2[0-3]):[0-5][0-9]$/.test(t)?t:null;}return {date:d.date.gregorian.date,timezone:d.meta.timezone,method:d.meta.method?.name??null,times};}
```
