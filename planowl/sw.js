// Keeps a copy of the app on the device so it opens with no signal. It sends nothing anywhere.
// The address is part of the name, so apps sharing a site never clear each other's copies.
var HERE = self.registration.scope, CACHE = 'planowl-0.27.4-add98c8f ' + HERE;
var FILES = ['./', 'index.html', 'manifest.webmanifest', 'icon-180.png', 'icon-192.png', 'icon-512.png', 'icon-mask-512.png'];
self.addEventListener('install', function (e) { e.waitUntil(caches.open(CACHE).then(function (c) { return c.addAll(FILES.map(function (f) { return new Request(f, { cache: 'reload' }); })); }).then(function () { return self.skipWaiting(); })); });
self.addEventListener('activate', function (e) { e.waitUntil(caches.keys().then(function (ks) { return Promise.all(ks.filter(function (k) { return k !== CACHE && (k.slice(-HERE.length - 1) === ' ' + HERE || k.indexOf('profit-levers-') === 0); }).map(function (k) { return caches.delete(k); })); }).then(function () { return self.clients.claim(); })); });
// The page itself is asked for fresh each time it opens. With no signal, or a slow one, the kept copy opens after two and a half seconds.
self.addEventListener('fetch', function (e) {
  if (e.request.method !== 'GET') return;
  var kept = function () { return caches.match(e.request, { ignoreSearch: true }).then(function (r) { return r || caches.match('./'); }); };
  if (e.request.mode !== 'navigate') { e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(function (r) { return r || fetch(e.request); })); return; }
  var fresh = fetch(HERE, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw 0; var a = r.clone(), b = r.clone(); return caches.open(CACHE).then(function (c) { return Promise.all([c.put('./', a), c.put('index.html', b)]); }).then(function () { return r; }); });
  e.waitUntil(fresh.catch(function () {}));
  e.respondWith(Promise.race([fresh, new Promise(function (ok, no) { setTimeout(no, 2500); })]).catch(kept));
});
