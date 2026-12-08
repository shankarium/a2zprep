/* A2Z Prep service worker: makes the site installable. Pages always come fresh from the network; nothing is cached, so content is never stale. */
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (e) => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', () => {});
