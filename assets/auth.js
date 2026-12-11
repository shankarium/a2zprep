/* A2Z Prep sign-in (Supabase, Google only).
   - Saves progress (localStorage keys starting "a2z-") to the user's row in the `progress` table and merges it across devices.
   - Full mock tests need a free sign-in; notes and practice stay open. */
(function () {
  var C = window.A2Z_AUTH;
  if (!C || !C.url || !C.key) return;
  var LIB = 'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js';
  var ref = C.url.replace(/^https:\/\//, '').split('.')[0];
  var TOKEN = 'sb-' + ref + '-auth-token';
  var client = null, loading = null, me = null, lastPushed = '';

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
  function qs(k) { return new URLSearchParams(location.search).get(k); }
  function loginUrl() { return '/login/?next=' + encodeURIComponent(location.pathname + location.hash); }

  /* ---------- progress sync ---------- */
  function synced(k) { return k.indexOf('a2z-') === 0 && !(k.indexOf('a2z-mock-') === 0 && k.indexOf('a2z-mock-hist-') !== 0); }
  function snapshot() { var o = {}; try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (synced(k)) o[k] = localStorage.getItem(k); } } catch (e) { } return o; }
  function J(s) { try { return JSON.parse(s); } catch (e) { return null; } }
  function merge(k, local, cloud) {
    var a = J(local), b = J(cloud);
    if (a == null) return cloud; if (b == null) return local;
    if (k.indexOf('a2z-mock-hist-') === 0 && Array.isArray(a) && Array.isArray(b)) {
      var seen = {}, out = [];
      a.concat(b).forEach(function (x) { var id = JSON.stringify(x); if (!seen[id]) { seen[id] = 1; out.push(x); } });
      out.sort(function (x, y) { return String(x.d || x.date || '').localeCompare(String(y.d || y.date || '')); });
      return JSON.stringify(out.slice(-50));
    }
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
    if (s === lastPushed) return;
    lastPushed = s;
    client.from('progress').upsert({ user_id: me.id, data: data, updated_at: new Date().toISOString() }).then(function () { });
  }
  function startSync() {
    sb().then(function (c) {
      return pull(c).then(function (changed) {
        push();
        setInterval(push, 30000);
        document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden') push(); });
        window.addEventListener('pagehide', push);
        if (changed && !sessionStorage.getItem('a2z-synced')) { sessionStorage.setItem('a2z-synced', '1'); location.reload(); }
      });
    }).catch(function () { });
  }

  /* ---------- mock rank and percentile ---------- */
  // Saves the signed-in user's first score on a mock (later attempts are not saved), then returns
  // { takers, above, below } for this score among all first attempts. Counts only; no one else's data.
  window.A2Z_rank = function (mock, score, max) {
    if (!me) return Promise.resolve(null);
    return sb().then(function (c) {
      return c.from('mock_scores').insert({ mock_id: mock, user_id: me.id, score: score, max_score: max })
        .then(function () { return c.rpc('mock_rank', { p_mock: mock, p_score: score }); })
        .then(function (r) { var x = r && r.data && r.data[0]; return x ? { takers: +x.takers, above: +x.above, below: +x.below } : null; });
    });
  };

  /* ---------- header account link ---------- */
  function acct(u) {
    document.querySelectorAll('[data-acct]').forEach(function (a) {
      if (u) { a.textContent = (u.user_metadata && (u.user_metadata.given_name || (u.user_metadata.full_name || '').split(' ')[0])) || 'Account'; a.href = '/login/'; a.title = 'Signed in as ' + u.email; a.classList.add('in'); }
      else { a.textContent = 'Sign in'; a.href = loginUrl(); }
    });
  }

  /* ---------- mock tests need sign-in ---------- */
  function gateMocks() {
    var st = document.getElementById('mk-start');
    if (!st) return;
    var note = document.createElement('p'); note.className = 'small muted mk-signnote';
    note.innerHTML = 'Full mock tests need a free sign-in with Google, so your scores are saved to your account. <a href="' + loginUrl() + '">Sign in</a>';
    if (!me) st.parentNode.insertBefore(note, st.nextSibling);
    st.addEventListener('click', function (ev) {
      if (me) return;
      ev.stopImmediatePropagation(); ev.preventDefault();
      location.href = loginUrl();
    }, true);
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

  /* ---------- start ---------- */
  var needLib = hasToken() || document.getElementById('login') || /[?&]code=/.test(location.search);
  if (!needLib) { acct(null); gateMocks(); loginPage(); return; }
  user().then(function (u) {
    me = u; acct(u);
    if (u) { document.documentElement.classList.add('a2z-in'); startSync(); }
    gateMocks(); loginPage();
  }).catch(function () { acct(null); gateMocks(); loginPage(); });
})();
