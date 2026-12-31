// Created: 2026-12-31 · Written for: Opus 5.6 · Replaces: none (new)
// Offline copy of the card, for the home-screen app only (index.html registers this only there).
// Fresh page first; if the network fails or takes over 3 seconds, the saved copy opens instead.
// That timeout matters: conference Wi-Fi often connects but never answers.
// If you add a file the card needs, add it to FILES.
const CACHE="connect-v1";
const FILES=["./","pattern.svg","dayn.jpg","manifest.webmanifest","apple-touch-icon.png","icon-192.png","icon-512.png","favicon-32.png"];
const URLS=FILES.map(f=>new URL(f,self.registration.scope).href);

self.addEventListener("install",e=>{
  self.skipWaiting();
  e.waitUntil(caches.open(CACHE).then(c=>c.addAll(URLS.map(u=>new Request(u,{cache:"reload"})))));
});
self.addEventListener("activate",e=>e.waitUntil((async()=>{
  for(const k of await caches.keys()) if(k.startsWith("connect-")&&k!==CACHE) await caches.delete(k);
  await self.clients.claim();
})()));
self.addEventListener("fetch",e=>{
  const u=new URL(e.request.url); u.search=u.hash=""; u.pathname=u.pathname.replace(/index\.html$/,"");
  if(e.request.method!=="GET"||!URLS.includes(u.href)) return; // contact file, kit and links: untouched
  const fresh=fetch(e.request).then(async r=>{
    if(r.ok) await (await caches.open(CACHE)).put(u.href,r.clone());
    return r;
  });
  e.waitUntil(fresh.catch(()=>{}));
  e.respondWith((async()=>{
    const saved=await caches.match(u.href);
    if(!saved) return fresh;
    const wait=new Promise(done=>setTimeout(()=>done(saved),3000));
    return Promise.race([fresh.then(r=>r.ok?r:saved).catch(()=>saved),wait]);
  })());
});
