// Keeps a copy of the app on the device so it opens with no signal. It sends nothing anywhere.
// The address is part of the name, so apps sharing a site never clear each other's copies.
var HERE = self.registration.scope, CACHE = 'planowl-0.19.2-ac2ad4fd ' + HERE;
var FILES = ['./', 'index.html', 'manifest.webmanifest', 'icon-180.png', 'icon-192.png', 'icon-512.png', 'icon-mask-512.png'];
self.addEventListener('install', function (e) { e.waitUntil(caches.open(CACHE).then(function (c) { return c.addAll(FILES); }).then(function () { return self.skipWaiting(); })); });
self.addEventListener('activate', function (e) { e.waitUntil(caches.keys().then(function (ks) { return Promise.all(ks.filter(function (k) { return k !== CACHE && (k.slice(-HERE.length - 1) === ' ' + HERE || k.indexOf('profit-levers-') === 0); }).map(function (k) { return caches.delete(k); })); }).then(function () { return self.clients.claim(); })); });
self.addEventListener('fetch', function (e) { if (e.request.method !== 'GET') return; e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(function (r) { return r || fetch(e.request); })); });
