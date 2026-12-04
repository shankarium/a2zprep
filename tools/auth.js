/* A2Z Prep sign-in (Supabase): Google or one-time email code.
   Study books are in a private storage bucket; signed-in users get a short-lived link. */
(function () {
  var C = window.A2Z_AUTH;
  if (!C || !C.url || !C.key) return;
  var LIB = 'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js';
  var ref = C.url.replace(/^https:\/\//, '').split('.')[0];
  var TOKEN = 'sb-' + ref + '-auth-token';
  var client = null, loading = null;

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
  function loginUrl(book) { return '/login/?next=' + encodeURIComponent(location.pathname) + (book ? '&book=' + encodeURIComponent(book) : ''); }

  function download(book, btn) {
    if (btn) { btn.setAttribute('aria-busy', 'true'); }
    return sb().then(function (c) {
      return c.storage.from(C.bucket || 'books').createSignedUrl(book, 120, { download: true });
    }).then(function (r) {
      if (btn) btn.removeAttribute('aria-busy');
      if (r.error) { alertBox('Download failed: ' + r.error.message + '. Please try again.'); return; }
      location.href = r.data.signedUrl;
    });
  }
  function alertBox(msg) {
    var d = document.getElementById('auth-msg');
    if (!d) { d = document.createElement('p'); d.id = 'auth-msg'; d.className = 'auth-msg'; d.setAttribute('role', 'status'); (document.querySelector('main') || document.body).prepend(d); }
    d.textContent = msg;
  }

  // header account link
  function header(u) {
    var a = document.querySelector('[data-acct]');
    if (!a) return;
    if (u) { a.textContent = 'Account'; a.href = '/login/'; a.title = u.email || ''; }
    else { a.textContent = 'Sign in'; a.href = loginUrl(); }
  }

  // gated download links
  var books = document.querySelectorAll('a[data-book]');
  books.forEach(function (a) {
    a.addEventListener('click', function (ev) {
      ev.preventDefault();
      var b = a.getAttribute('data-book');
      user().then(function (u) { if (u) download(b, a); else location.href = loginUrl(b); });
    });
  });

  var onLogin = !!document.getElementById('login');
  var locked = document.querySelector('[data-locked]');
  document.querySelectorAll('[data-signin]').forEach(function (a) { a.href = '/login/?next=' + encodeURIComponent(location.pathname + location.search); });
  function gate(u) { document.documentElement.classList.toggle('a2z-in', !!u); }
  if (onLogin || books.length || locked || hasToken()) user().then(function (u) { header(u); gate(u); }).catch(function () { gate(null); }); else { header(null); gate(null); }
  if (!onLogin) return;

  // ---------------- login page
  var box = document.getElementById('login');
  var signed = document.getElementById('l-signed'), form = document.getElementById('l-form');
  var next = qs('next') || '/study-material/', book = qs('book');
  function show(u) {
    if (u) {
      form.hidden = true; signed.hidden = false;
      document.getElementById('l-email').textContent = u.email || '';
      if (book) { document.getElementById('l-status').textContent = 'Starting your download…'; download(book).then(function () {}); }
      else if (qs('next')) { document.getElementById('l-status').textContent = 'Taking you back…'; location.replace(next); }
    } else { form.hidden = false; signed.hidden = true; }
  }
  sb().then(function (c) {
    c.auth.onAuthStateChange(function (_e, s) { show(s ? s.user : null); header(s ? s.user : null); });
    return c.auth.getSession();
  }).then(function (r) { show(r.data.session ? r.data.session.user : null); });

  document.getElementById('l-google').addEventListener('click', function () {
    var back = location.origin + '/login/?next=' + encodeURIComponent(next) + (book ? '&book=' + encodeURIComponent(book) : '');
    sb().then(function (c) { return c.auth.signInWithOAuth({ provider: 'google', options: { redirectTo: back } }); });
  });
  var step1 = document.getElementById('l-step1'), step2 = document.getElementById('l-step2'), msg = document.getElementById('l-msg');
  var email = '';
  step1.addEventListener('submit', function (ev) {
    ev.preventDefault();
    email = document.getElementById('l-mail').value.trim();
    msg.textContent = 'Sending code…';
    sb().then(function (c) { var back = location.origin + '/login/?next=' + encodeURIComponent(next) + (book ? '&book=' + encodeURIComponent(book) : ''); return c.auth.signInWithOtp({ email: email, options: { shouldCreateUser: true, emailRedirectTo: back } }); }).then(function (r) {
      if (r.error) { msg.textContent = r.error.message; return; }
      msg.textContent = 'Check your email (' + email + '). Tap the sign-in link in it on this device, or type the 6-digit code if the email shows one. It may take a minute; check spam too.';
      step1.hidden = true; step2.hidden = false; document.getElementById('l-code').focus();
    });
  });
  step2.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var code = document.getElementById('l-code').value.trim();
    msg.textContent = 'Checking…';
    sb().then(function (c) { return c.auth.verifyOtp({ email: email, token: code, type: 'email' }); }).then(function (r) {
      if (r.error) { msg.textContent = 'That code did not work: ' + r.error.message; return; }
      msg.textContent = '';
    });
  });
  document.getElementById('l-back').addEventListener('click', function () { step2.hidden = true; step1.hidden = false; msg.textContent = ''; });
  document.getElementById('l-out').addEventListener('click', function () { sb().then(function (c) { return c.auth.signOut(); }).then(function () { show(null); header(null); }); });
  document.getElementById('l-continue').addEventListener('click', function () { location.href = next; });
})();
