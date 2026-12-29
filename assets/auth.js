/* A2Z Prep sign-in (Supabase, Google only).
   - Saves progress (localStorage keys starting "a2z-") to the user's row in the `progress` table and merges it across devices.
   - Mock tests and practice are open to everyone; signing in saves scores to the account and shows performance on My preparation. */
(function () {
  var C = window.A2Z_AUTH;
  if (!C || !C.url || !C.key) return;
  var LIB = 'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js';
  var ref = C.url.replace(/^https:\/\//, '').split('.')[0];
  var TOKEN = 'sb-' + ref + '-auth-token';
  var client = null, loading = null, me = null, lastPushed = '', pushing = '';

  function hasToken() { try { return !!localStorage.getItem(TOKEN); } catch (e) { return false; } }
  function sb() {
    if (client) return Promise.resolve(client);
    if (loading) return loading;
    loading = new Promise(function (res, rej) {
      var s = document.createElement('script'); s.src = LIB; s.async = true;
      s.onload = function () { client = window.supabase.createClient(C.url, C.key, { auth: { flowType: 'pkce', persistSession: true, detectSessionInUrl: true } }); res(client); };
      s.onerror = rej; document.head.appendChild(s);
    });
    return loading;
  }
  function user() { return sb().then(function (c) { return c.auth.getSession(); }).then(function (r) { return r.data.session ? r.data.session.user : null; }); }
  function qs(k) { var v = new URLSearchParams(location.search).get(k); if (v === null && k === 'next' && /^#next=/.test(location.hash)) v = new URLSearchParams(location.hash.slice(1)).get('next'); return v; }
  function loginUrl() { return '/login/#next=' + encodeURIComponent(location.pathname + location.hash); }

  /* ---------- progress sync ---------- */
  function synced(k) { return k.indexOf('a2z-') === 0 && !(k.indexOf('a2z-mock-') === 0 && k.indexOf('a2z-mock-hist-') !== 0); }
  function snapshot() { var o = {}; try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (synced(k)) o[k] = localStorage.getItem(k); } } catch (e) { } return o; }
  function J(s) { try { return JSON.parse(s); } catch (e) { return null; } }
  // daily quiz: days done on either device count, and the streak is worked out again from the joined days
  function mergeDaily(a, b) {
    var ah = a.hist || {}, bh = b.hist || {}, o = Object.assign({}, a), h = Object.assign({}, ah), later = (b.last || '') > (a.last || '') ? b : a;
    Object.keys(bh).forEach(function (d) { if (h[d] == null) h[d] = bh[d]; });
    var ks = Object.keys(h).sort(); while (ks.length > 90) delete h[ks.shift()];
    if (a.hist || b.hist) o.hist = h;
    if (later.last) {
      var n = 0, t = Date.parse(later.last + 'T00:00:00Z');
      while (!isNaN(t) && h[new Date(t).toISOString().slice(0, 10)] != null) { n++; t -= 864e5; }
      o.last = later.last; o.streak = Math.max(n, later.streak || 0, a.last === b.last ? Math.max(a.streak || 0, b.streak || 0) : 0);
      o.best = Math.max(a.best || 0, b.best || 0, o.streak);
    }
    if (b.day && b.day.d && (!a.day || !a.day.d || b.day.d > a.day.d)) o.day = b.day;
    else if (b.day && a.day && b.day.d === a.day.d) o.day = Object.assign({}, a.day, { p: Object.assign({}, a.day.p, Object.assign({}, b.day.p, a.day.p)) });
    return JSON.stringify(o);
  }
  function merge(k, local, cloud) {
    var a = J(local), b = J(cloud);
    if (a == null) return cloud; if (b == null) return local;
    if (k.indexOf('a2z-mock-hist-') === 0 && Array.isArray(a) && Array.isArray(b)) {
      var seen = {}, out = [];
      a.concat(b).forEach(function (x) { var id = JSON.stringify(x); if (!seen[id]) { seen[id] = 1; out.push(x); } });
      out.sort(function (x, y) { return String(x.d || x.date || '').localeCompare(String(y.d || y.date || '')); });
      return JSON.stringify(out.slice(-50));
    }
    if (k === 'a2z-daily' && typeof a === 'object' && typeof b === 'object') return mergeDaily(a, b);
    if (k === 'a2z-plan' && a.done && b.done) { a.done = Object.assign({}, b.done, a.done); return JSON.stringify(a); }
    if (k.indexOf('a2z-sch-') === 0 && typeof a.a === 'number' && typeof b.a === 'number') return a.a >= b.a ? local : cloud;
    if (typeof a === 'object' && typeof b === 'object' && !Array.isArray(a) && !Array.isArray(b)) return JSON.stringify(Object.assign({}, b, a));
    return local;
  }
  function pull(c) {
    return c.from('progress').select('data').eq('user_id', me.id).maybeSingle().then(function (r) {
      var cloud = (r.data && r.data.data) || {}, local = snapshot(), changed = false;
      Object.keys(cloud).forEach(function (k) {
        if (!synced(k)) return;
        var v = k in local ? merge(k, local[k], cloud[k]) : cloud[k];
        if (v !== local[k]) { try { localStorage.setItem(k, v); changed = true; } catch (e) { } }
      });
      return changed;
    });
  }
  function push() {
    if (!me || !client) return;
    var data = snapshot(), s = JSON.stringify(data);
    if (s === lastPushed || pushing === s) return;
    if (navigator.onLine === false) return;   // offline: progress stays on this device and is sent when the phone is back online
    pushing = s;
    client.from('progress').upsert({ user_id: me.id, data: data, updated_at: new Date().toISOString() })
      .then(function (r) { if (!r || !r.error) lastPushed = s; }, function () { })
      .then(function () { pushing = ''; });
  }
  function startSync() {
    sb().then(function (c) {
      return pull(c).then(function (changed) {
        push();
        setInterval(push, 30000);
        document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden') push(); });
        window.addEventListener('pagehide', push);
        window.addEventListener('online', function () { pull(c).then(push, push); });
        if (changed && !sessionStorage.getItem('a2z-synced')) { sessionStorage.setItem('a2z-synced', '1'); if (window.a2zBusy) window.dispatchEvent(new Event('a2z-synced')); else location.reload(); }
      });
    }).catch(function () { });
  }

  /* ---------- activity log (signed-in users only; see admin-setup.sql) ----------
     One "visit" row per page per browser session, plus a row when a mock test or the daily quiz is finished.
     Other scripts report a finish with: document.dispatchEvent(new CustomEvent('a2z:act', { detail: { kind: 'mock', ... } })) */
  var actQ = [];
  function act(kind, detail) {
    if (!me || !client) { if (actQ.length < 20) actQ.push([kind, detail]); return; }
    var row = { user_id: me.id, kind: String(kind).slice(0, 20), path: location.pathname.slice(0, 300) };
    if (detail) row.detail = detail;
    if (navigator.onLine === false) { if (actQ.length < 20) actQ.push([kind, detail]); return; }
    client.from('activity').insert(row).then(function () { }, function () { });
  }
  window.addEventListener('online', function () { if (me && client) actQ.splice(0).forEach(function (a) { act(a[0], a[1]); }); });
  function startActivity() {
    var k = 'a2z-v:' + location.pathname, seen = null;
    try { seen = sessionStorage.getItem(k); sessionStorage.setItem(k, '1'); } catch (e) { }
    if (!seen && !document.getElementById('admin')) act('visit');
    actQ.splice(0).forEach(function (a) { act(a[0], a[1]); });
  }
  document.addEventListener('a2z:act', function (ev) { var d = ev.detail || {}; var o = {}; Object.keys(d).forEach(function (x) { if (x !== 'kind') o[x] = d[x]; }); act(d.kind || 'event', Object.keys(o).length ? o : null); });

  /* For other scripts on the site (the admin page): the shared Supabase client and the signed-in user. */
  window.A2Z = { sb: sb, user: user, loginUrl: loginUrl };

  /* ---------- header account link ---------- */
  function acct(u) {
    document.querySelectorAll('[data-acct]').forEach(function (a) {
      if (u) { a.textContent = (u.user_metadata && (u.user_metadata.given_name || (u.user_metadata.full_name || '').split(' ')[0])) || 'Account'; a.href = '/login/'; a.title = 'Signed in as ' + u.email; a.classList.add('in'); }
      else { a.textContent = document.documentElement.lang === 'hi' ? 'मुफ़्त साइन इन' : 'Sign in free'; a.href = loginUrl(); }
    });
  }

  /* ---------- mock tests: open to all, sign-in optional ---------- */
  function gateMocks() {
    var st = document.getElementById('mk-start');
    if (!st) return;
    var note = document.createElement('p'); note.className = 'small muted mk-signnote';
    note.innerHTML = document.documentElement.lang === 'hi' ? '<b>साइन इन ज़रूरी नहीं है:</b> टेस्ट अभी शुरू करें। Google से मुफ़्त साइन इन करने पर आपका प्रदर्शन और आपकी परीक्षा के लिए किस पर ध्यान दें, यह "मेरी तैयारी" पेज पर हर डिवाइस पर दिखेगा। <a href="' + loginUrl() + '">मुफ़्त साइन इन करें</a>' : '<b>No sign-in needed:</b> start the test now. Sign in free with Google if you want to see your performance and where to focus for your exam on My preparation, on any device. <a href="' + loginUrl() + '">Sign in free</a>';
    if (!me) st.parentNode.insertBefore(note, st.nextSibling);
  }

  /* ---------- a short "free sign in" note near the end of learning and exam pages ----------
     Added by script so it is not repeated text in the page itself. Not on children's pages (/kids/, /school/), and not for signed-in users.
     A visitor can close it; it then stays away for 30 days on that device. */
  function signNote() {
    var p = location.pathname, hi = document.documentElement.lang === 'hi', main = document.getElementById('main'), K = 'az-signnote', T = null;
    if (me || !main || /^\/(kids|school|login|my-prep|request|contact|about|terms|privacy-policy|delete-account|admin|search|parent|challenge)\//.test(p)) return;
    if (/^\/mock-tests\/./.test(p) || document.querySelector('.mk-signnote')) return;   // these have their own note
    try { if (Date.now() - (+localStorage.getItem(K) || 0) < 30 * 864e5) return; } catch (e) { }
    if (p === '/') {
      if (document.querySelector('[data-signhome]')) return;
    }
    if (hi) T = 'मुफ़्त साइन इन करें: आपके मॉक टेस्ट के अंक, अभ्यास और पढ़ाई की योजना हर फ़ोन पर सुरक्षित रहेगी, और पता चलेगा कि कहाँ मेहनत करनी है।';
    else if (/^\/practice\/|\/practice\/$/.test(p)) T = 'Sign in free to save your practice answers and see your strong and weak topics on any phone.';
    else if (/^\/tools\/study-planner\//.test(p)) T = 'Sign in free to keep your study plan on every phone and computer you use.';
    else if (/^\/(study|study-material|semester|model-papers|previous-year-papers)\//.test(p)) T = 'Sign in free to save your practice and mock scores, and see which topics need more work.';
    else if (/^\/(current-affairs|daily-quiz|daily)\//.test(p)) T = 'Sign in free to save your progress and carry on from any phone.';
    else T = 'Sign in free to keep your exams, study plan and mock scores in one place, and see how ready you are.';
    var d = document.createElement('section'); d.className = 'signnote'; d.setAttribute('aria-label', hi ? 'मुफ़्त साइन इन' : 'Free sign in');
    d.innerHTML = '<div class="wrap"><div class="sn-in"><p></p><span class="sn-b"><a class="btn" href="' + loginUrl().replace(/"/g, '%22') + '">' + (hi ? 'मुफ़्त साइन इन' : 'Free sign in') + '</a><button type="button" class="sn-x" aria-label="' + (hi ? 'बंद करें' : 'Close this note') + '">×</button></span></div></div>';
    d.querySelector('p').textContent = T;
    d.querySelector('.sn-x').addEventListener('click', function () { d.remove(); try { localStorage.setItem(K, String(Date.now())); } catch (e) { } });
    // Below the first screen, between two blocks of the page, so it is seen without covering or pushing what is being read. Short pages: at the end.
    var at = null, x, c, t, vh = Math.max(500, window.innerHeight), H = main.scrollHeight, top0 = main.getBoundingClientRect().top;
    var list = [].slice.call(main.querySelectorAll('#main > section > .wrap > *, #main > section > .wrap > .prose > *, #main > section')), last = null;
    var pos = function (e) { return e.getBoundingClientRect().top - top0; };
    list = list.filter(function (e) {
      var q = e.previousElementSibling;
      return e.offsetHeight > 0 && q && !/^H[1-6]$/.test(q.tagName) && !e.closest('details,[hidden]') && !/^(ASIDE|SCRIPT)$/.test(e.tagName) && !(e.classList.contains('prose') && e.parentNode.classList.contains('reader'));
    }).sort(function (x1, x2) { return pos(x1) - pos(x2); });
    for (x = 0; x < list.length && !at; x++) {
      t = pos(list[x]);
      if (t > vh * 1.05) { at = t < vh * 3 ? list[x] : (last && pos(last) > vh * .45 ? last : null); break; }   // a very long block (a question list): put the note before it
      last = list[x];
    }
    if (at && at.closest('section') && at.closest('section').querySelector('[data-share]') && at.closest('section').offsetHeight < 600) at = null;
    if (!at) for (c = main.children, x = c.length - 1; x > 0 && !at; x--) if (c[x].querySelector('.morebox')) at = c[x];
    if (at) at.parentNode.insertBefore(d, at); else main.appendChild(d);
  }

  /* ---------- login page ---------- */
  function loginPage() {
    var box = document.getElementById('login'); if (!box) return;
    var next = qs('next') || '/';
    if (!/^\/[^/]/.test(next) && next !== '/') next = '/';
    var msg = document.getElementById('l-msg');
    function show(u) {
      document.getElementById('l-form').hidden = !!u;
      document.getElementById('l-signed').hidden = !u;
      if (u) document.getElementById('l-email').textContent = u.email;
    }
    document.getElementById('l-google').addEventListener('click', function () {
      msg.textContent = 'Opening Google…';
      sb().then(function (c) { return c.auth.signInWithOAuth({ provider: 'google', options: { redirectTo: location.origin + '/login/?next=' + encodeURIComponent(next) } }); })
        .then(function (r) { if (r && r.error) msg.textContent = 'Could not start Google sign-in: ' + r.error.message; })
        .catch(function () { msg.textContent = 'Could not reach the sign-in service. Check your connection and try again.'; });
    });
    document.getElementById('l-continue').addEventListener('click', function () { location.href = next; });
    document.getElementById('l-out').addEventListener('click', function () {
      push();
      sb().then(function (c) { return c.auth.signOut(); }).then(function () { document.documentElement.classList.remove('a2z-in'); show(null); acct(null); });
    });
    user().then(function (u) {
      show(u);
      if (u && qs('code')) { msg.textContent = ''; setTimeout(function () { location.href = next; }, 1200); }
    }).catch(function () { show(null); msg.textContent = 'Sign-in is not reachable right now. Please try again later.'; });
  }

  /* ---------- delete account page (needs tools/account-delete-setup.sql in Supabase) ---------- */
  function deletePage() {
    var box = document.getElementById('delacct'); if (!box) return;
    var msg = document.getElementById('da-msg'), ok = document.getElementById('da-ok'), go = document.getElementById('da-go');
    if (!me) { document.getElementById('da-out').hidden = false; document.getElementById('da-in').hidden = true; return; }
    document.getElementById('da-out').hidden = true; document.getElementById('da-in').hidden = false;
    document.getElementById('da-email').textContent = me.email || '';
    ok.addEventListener('change', function () { go.disabled = !ok.checked; });
    go.addEventListener('click', function () {
      if (!ok.checked || !confirm('Delete your A2Z Prep account and all its data? This cannot be undone.')) return;
      go.disabled = true; msg.textContent = 'Deleting…';
      sb().then(function (c) {
        return c.rpc('delete_my_account').then(function (r) {
          if (r.error) throw r.error;
          me = null; lastPushed = 'deleted';
          return c.auth.signOut().catch(function () { });
        });
      }).then(function () {
        document.documentElement.classList.remove('a2z-in'); acct(null);
        document.getElementById('da-in').hidden = true;
        msg.innerHTML = '<b>Your account and its data have been deleted.</b> Progress saved on this device stays here until you press "Reset saved data and refresh" at the bottom of the page.';
      }).catch(function () {
        go.disabled = false;
        msg.innerHTML = 'Your account could not be deleted right now. Check your internet connection and try again, or send us a message on Instagram at <a href="https://www.instagram.com/a2zprep.in/">@a2zprep.in</a> and we will delete it for you.';
      });
    });
  }

  /* ---------- start ---------- */
  var needLib = hasToken() || document.getElementById('login') || document.getElementById('admin') || /[?&]code=/.test(location.search);
  if (!needLib) { acct(null); gateMocks(); signNote(); loginPage(); deletePage(); return; }
  user().then(function (u) {
    me = u; acct(u);
    if (u) { document.documentElement.classList.add('a2z-in'); startSync(); startActivity(); }
    gateMocks(); signNote(); loginPage(); deletePage();
  }).catch(function () { acct(null); gateMocks(); signNote(); loginPage(); deletePage(); });
})();
