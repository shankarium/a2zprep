/* A2Z Prep service worker.
   - Online: pages and files always come fresh from the network, and every page you open is also saved on the phone.
   - In the installed app (or after "Save for offline use" on /app/): the whole site is saved, using the list in
     /offline.json. Later checks fetch only the files whose hash changed and drop files that were removed.
   - Offline: saved pages and files open from the phone; a page that was never saved shows /offline/.
   Progress (mock scores, study plan) lives in the browser's own storage, so it works offline too; sign-in
   syncs it to the account when the phone is back online. */
var SITE = 'a2z-site';      // saved pages and files, keyed by path without the query string
var EXT = 'a2z-ext';        // libraries the site loads from other sites
var META = 'a2z-meta';      // what is saved (/__have: path -> hash) and the last check (/__state)
var KEEP = [SITE, EXT, META];
var EXTRA = [
  'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js',
  'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js',
  'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js'
];
var SHELL = ['/', '/offline/', '/app/', '/assets/site.css', '/assets/site.js', '/assets/auth.js', '/assets/logo-h120.jpg', '/favicon.png', '/manifest.webmanifest'];
var NO_CACHE = /^\/(admin\/|offline\.json$|sw\.js$|\.well-known\/)|\.(mp4|mp3|zip)$/;
var PAGE_WAIT = 4000;       // ms to wait for the network before showing the saved copy of a page
var FILE_WAIT = 2500;       // the same for scripts, styles and data files
var RECHECK = 6 * 3600e3;   // a complete copy is checked for updates at most every 6 hours
var RETRY = 10 * 60e3;      // an incomplete copy is retried at most every 10 minutes
var WORKERS = 6;

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(SITE).then(function (c) {
    return Promise.all(SHELL.map(function (p) {
      return fetch(p, { cache: 'no-cache' }).then(function (r) { if (good(r)) return c.put(self.location.origin + p, r); }).catch(function () { });
    }));
  }).then(function () { return self.skipWaiting(); }));
});

self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return KEEP.indexOf(k) < 0; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});

function good(r) { return !!r && r.status === 200 && (r.type === 'basic' || r.type === 'cors' || r.type === 'default') && !r.redirected; }
function keyOf(u) { return u.origin + u.pathname.replace(/\/index\.html$/, '/'); }

self.addEventListener('fetch', function (e) {
  var r = e.request;
  if (r.method !== 'GET' || r.headers.has('range')) return;
  var u = new URL(r.url);
  if (u.origin !== self.location.origin) {
    if (EXTRA.indexOf(u.href) >= 0) e.respondWith(fromExt(r));
    return;   // analytics, sign-in and other sites go straight to the network
  }
  if (NO_CACHE.test(u.pathname)) return;
  if (r.mode === 'navigate') {
    if (/^(app|play)$/.test(u.searchParams.get('source') || '')) e.waitUntil(autoSync());
    e.respondWith(networkFirst(e, r, keyOf(u), true));
    return;
  }
  e.respondWith(networkFirst(e, r, keyOf(u), false));
});

function networkFirst(e, r, key, isPage) {
  return caches.open(SITE).then(function (c) {
    var net = fetch(r).then(function (res) {
      if (good(res)) { var copy = res.clone(); e.waitUntil(c.put(key, copy).catch(function () { })); }
      return res;
    });
    e.waitUntil(net.catch(function () { }));
    return lookup(c, key).then(function (hit) {
      if (!hit) return net.catch(function () { return fallback(isPage); });
      return new Promise(function (resolve) {
        var done = false, t = setTimeout(function () { fin(hit); }, isPage ? PAGE_WAIT : FILE_WAIT);
        function fin(x) { if (!done) { done = true; clearTimeout(t); resolve(x); } }
        net.then(function (res) { fin(res.ok || res.type === 'opaqueredirect' ? res : hit); }, function () { fin(hit); });
      });
    });
  });
}

function lookup(c, key) {
  return c.match(key).then(function (hit) {
    if (hit || /\/$|\.[a-z0-9]+$/i.test(key)) return hit;
    return c.match(key + '/');   // /ssc-cgl opened offline: use the saved /ssc-cgl/
  });
}

function fallback(isPage) {
  if (!isPage) return Response.error();
  return caches.open(SITE).then(function (c) { return c.match(self.location.origin + '/offline/'); }).then(function (r) {
    return r || new Response('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Offline | A2Z Prep</title><body style="font-family:sans-serif;padding:24px"><h1>You are offline</h1><p>This page is not saved on your phone yet. Connect to the internet once and open the A2Z Prep app to save everything for offline use.</p><p><a href="/">Go to home</a></p>', { headers: { 'Content-Type': 'text/html; charset=utf-8' } });
  });
}

function fromExt(r) {
  return caches.open(EXT).then(function (c) {
    return c.match(r.url).then(function (hit) {
      if (hit) return hit;   // these library addresses carry a fixed version, so a saved copy never goes stale
      return fetch(r).then(function (res) { if (good(res)) c.put(r.url, res.clone()); return res; });
    });
  });
}

/* ---------- saving the whole site ---------- */
function readJSON(c, k) { return c.match(k).then(function (r) { return r ? r.json() : null; }).catch(function () { return null; }); }
function writeJSON(c, k, v) { return c.put(k, new Response(JSON.stringify(v), { headers: { 'Content-Type': 'application/json' } })); }
function tell(msg) {
  return self.clients.matchAll({ includeUncontrolled: true, type: 'window' }).then(function (cs) { cs.forEach(function (c) { c.postMessage(msg); }); });
}
function getState() { return caches.open(META).then(function (m) { return readJSON(m, '/__state'); }).then(function (s) { return s || {}; }); }
function putState(s) { return caches.open(META).then(function (m) { return writeJSON(m, '/__state', s); }); }

function autoSync() {
  return getState().then(function (s) {
    if (s.off) return s;
    var age = Date.now() - (s.checked || 0);
    if (s.complete && age < RECHECK) return s;
    if (!s.complete && s.checked && age < RETRY) return s;
    return sync();
  });
}

var running = null, progress = null;
function sync() {
  if (running) return running;
  running = (function () {
    var meta, site, list, have, todo = [], gone = [], total = 0, done = 0, fails = 0, full = false;
    return caches.open(META).then(function (m) { meta = m; return caches.open(SITE); })
      .then(function (s) { site = s; return readJSON(meta, '/__have'); })
      .then(function (h) { have = h || {}; return fetch('/offline.json', { cache: 'no-store' }); })
      .then(function (r) { if (!r.ok) throw new Error('list'); return r.json(); })
      .then(function (l) {
        list = l;
        var want = list.files;
        todo = Object.keys(want).filter(function (p) { return have[p] !== want[p]; });
        gone = Object.keys(have).filter(function (p) { return !(p in want); });
        total = Object.keys(want).length; done = total - todo.length;
        progress = { t: 'offline', s: 'saving', done: done, total: total, todo: todo.length, bytes: list.bytes };
        if (todo.length) tell(progress);
        var i = 0, since = 0;
        function worker() {
          if (i >= todo.length || full) return Promise.resolve();
          var p = todo[i++];
          return fetch(p, { cache: 'no-cache', credentials: 'same-origin' }).then(function (res) {
            if (!good(res)) { fails++; return; }
            return site.put(self.location.origin + p, res).then(function () { have[p] = want[p]; });
          }).catch(function (err) { fails++; if (err && err.name === 'QuotaExceededError') full = true; })
            .then(function () {
              done++; progress.done = done;
              if (++since >= 40) { since = 0; return writeJSON(meta, '/__have', have).then(function () { tell(progress); }); }
            }).then(worker);
        }
        var ws = []; for (var k = 0; k < WORKERS; k++) ws.push(worker());
        return Promise.all(ws);
      })
      .then(function () { return Promise.all(gone.map(function (p) { delete have[p]; return site.delete(self.location.origin + p); })); })
      .then(function () { return caches.open(EXT); })
      .then(function (c) {
        return Promise.all(EXTRA.map(function (u) {
          return c.match(u).then(function (hit) { if (!hit) return fetch(u, { mode: 'cors' }).then(function (r) { if (good(r)) return c.put(u, r); }); }).catch(function () { fails++; });
        }));
      })
      .then(function () {
        var st = { v: list.v, checked: Date.now(), complete: fails === 0 && !full, total: total, saved: Object.keys(have).length, bytes: list.bytes, fails: fails, full: full, off: false };
        return writeJSON(meta, '/__have', have).then(function () { return writeJSON(meta, '/__state', st); }).then(function () {
          tell({ t: 'offline', s: full ? 'full' : fails ? 'partial' : 'done', done: st.saved, total: total, todo: todo.length, bytes: list.bytes, checked: st.checked });
          return st;
        });
      })
      .catch(function () {
        // no connection (or the list could not be read): keep what is saved and try again later
        return (have && meta ? writeJSON(meta, '/__have', have) : Promise.resolve()).then(getState).then(function (s) {
          s.checked = Date.now(); s.complete = false; if (have) s.saved = Object.keys(have).length;
          return putState(s).then(function () { tell({ t: 'offline', s: 'nonet', done: s.saved || 0, total: s.total || 0, bytes: s.bytes || 0 }); return s; });
        });
      });
  })().then(function (x) { running = null; progress = null; return x; }, function (x) { running = null; progress = null; throw x; });
  return running;
}

function clearAll() {
  return Promise.all([caches.delete(SITE), caches.delete(EXT)]).then(function () { return caches.open(META); }).then(function (m) {
    return m.delete('/__have').then(function () { return writeJSON(m, '/__state', { off: true }); });
  });
}

self.addEventListener('message', function (e) {
  var d = e.data || {}, src = e.source;
  function reply(s) {
    if (!src) return;
    if (progress) return src.postMessage(progress);
    src.postMessage({ t: 'offline', s: s.off ? 'off' : s.checked ? (s.complete ? 'done' : 'partial') : 'none', done: s.saved || 0, total: s.total || 0, bytes: s.bytes || 0, checked: s.checked || 0 });
  }
  if (d.t === 'status') e.waitUntil(getState().then(reply));
  else if (d.t === 'sync') e.waitUntil(autoSync().then(function (s) { if (!running) reply(s); }));
  else if (d.t === 'save') e.waitUntil(getState().then(function (s) { s.off = false; s.checked = 0; return putState(s); }).then(sync));
  else if (d.t === 'clear') e.waitUntil(clearAll().then(function () { if (src) src.postMessage({ t: 'offline', s: 'off', done: 0, total: 0 }); }));
});
