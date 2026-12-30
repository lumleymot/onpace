// PlanOwl has moved. This removes the old copy kept on the device. It does not touch saved figures.
var HERE = self.registration.scope;
self.addEventListener('install', function () { self.skipWaiting(); });
self.addEventListener('activate', function (e) { e.waitUntil(caches.keys().then(function (ks) { return Promise.all(ks.filter(function (k) { return k.slice(-HERE.length - 1) === ' ' + HERE; }).map(function (k) { return caches.delete(k); })); }).then(function () { return self.registration.unregister(); })); });
