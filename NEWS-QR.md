# News QR

On explicit request, generate a static QR for a verified public article. Confirm the visible publisher domain, reject login links, private links, shorteners and tracking links. Only a clean public URL is sent to QR Server. Show the destination next to the QR. No bulk generation, accounts or paid dynamic QR. If the free service is unavailable, return the plain destination.

```js
function newsQR(link){ const u=new URL(link); if(u.protocol!=='https:'||u.username||u.password||u.search||u.hash||u.href.length>500)throw Error('Use a clean public article URL'); const q=new URL('https://api.qrserver.com/v1/create-qr-code/'); q.search=new URLSearchParams({size:'300x300',data:u.href}); return {target:u.href,image:q.href}; }
```
