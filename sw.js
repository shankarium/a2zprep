/* A2Z Prep no longer saves the site on phones for offline use.
   A phone that saved it earlier fetches this file on its next visit: it deletes the saved copy and removes
   itself, so every page loads fresh from the internet. Scores, study plan, streaks and sign-in are kept in the
   browser's own storage, which this file does not touch. */
self.addEventListener('install', function () { self.skipWaiting(); });
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return /^a2z/.test(k); }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.registration.unregister(); }).catch(function () { }));
});
