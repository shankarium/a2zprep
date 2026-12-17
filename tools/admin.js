/* A2Z Prep admin page (/admin/). Shows signed-up users and their activity to the site owner only.
   The page holds no data: it asks Supabase for it, and the database functions in tools/admin-setup.sql
   return rows only when the signed-in account is listed in public.admins. Anyone else gets an error. */
(function () {
  'use strict';
  var box = document.getElementById('admin');
  if (!box) return;
  var USERS = [], ACT = [], REQ = null, REQ_ERR = '', view = 'users', filt = 'all', q = '', open = null;

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function J(s) { if (s == null) return null; if (typeof s !== 'string') return s; try { return JSON.parse(s); } catch (e) { return null; } }
  function t(d) { return d ? new Date(d).getTime() : 0; }
  function when(d) { if (!d) return '—'; return new Date(d).toLocaleString('en-IN', { timeZone: 'Asia/Kolkata', day: 'numeric', month: 'short', year: 'numeric', hour: 'numeric', minute: '2-digit' }); }
  function day(d) { if (!d) return '—'; return new Date(d).toLocaleDateString('en-IN', { timeZone: 'Asia/Kolkata', day: 'numeric', month: 'short', year: 'numeric' }); }
  function ago(d) {
    if (!d) return '—'; var s = (Date.now() - t(d)) / 1000;
    if (s < 3600) return Math.max(1, Math.round(s / 60)) + ' min ago';
    if (s < 86400) return Math.round(s / 3600) + ' h ago';
    if (s < 86400 * 60) return Math.round(s / 86400) + ' days ago';
    return day(d);
  }
  function msg(html) { box.innerHTML = '<div class="panel">' + html + '</div>'; }

  /* What a user's saved progress says they used (keys are the site's a2z-* browser keys, values are JSON strings). */
  function summary(p) {
    p = p || {};
    var o = { tests: [], exams: [], answered: 0, daily: null, plan: false, state: null, kids: null };
    Object.keys(p).forEach(function (k) {
      if (k.indexOf('a2z-mock-hist-') === 0) {
        var h = J(p[k]), id = k.slice(14);
        if (Array.isArray(h)) h.forEach(function (x) { if (x && x.t) o.tests.push({ id: id, s: x.s, t: x.t, at: x.at || null, d: x.d || '' }); });
      }
    });
    o.tests.sort(function (a, b) { return (b.at || 0) - (a.at || 0); });
    var my = J(p['a2z-myexams']); if (Array.isArray(my)) o.exams = my.map(function (x) { return String(x).split('|')[0]; });
    var an = J(p['a2z-ans']); if (an && typeof an === 'object') o.answered = Object.keys(an).length;
    var dq = J(p['a2z-daily']); if (dq && typeof dq === 'object') o.daily = { days: Object.keys(dq.hist || {}).length, streak: dq.streak || 0, best: dq.best || 0, last: dq.last || '' };
    o.plan = !!p['a2z-plan'];
    var st = p['a2z-state']; if (st) o.state = String(J(st) || st);
    var k5 = J(p['a2z-k5']); if (k5 && typeof k5 === 'object') o.kids = { rounds: k5.rounds || 0, perfect: k5.perfect || 0 };
    return o;
  }
  function lastActive(u) { return Math.max(t(u.last_sign_in), t(u.progress_updated), t(u.last_event)); }

  function shown() {
    var wk = Date.now() - 7 * 864e5, s = q.toLowerCase();
    return USERS.filter(function (u) {
      if (filt === 'active' && lastActive(u) < wk) return false;
      if (filt === 'new' && t(u.signed_up) < wk) return false;
      if (filt === 'tests' && !u.S.tests.length) return false;
      if (s && ((u.name || '') + ' ' + (u.email || '') + ' ' + (u.phone || '')).toLowerCase().indexOf(s) < 0) return false;
      return true;
    });
  }

  function tiles() {
    var wk = Date.now() - 7 * 864e5, act7 = 0, new7 = 0, prog = 0, tests = 0, ev7 = 0;
    USERS.forEach(function (u) { if (lastActive(u) >= wk) act7++; if (t(u.signed_up) >= wk) new7++; if (u.progress) prog++; tests += u.S.tests.length; });
    ACT.forEach(function (a) { if (t(a.created_at) >= wk) ev7++; });
    function tile(n, l) { return '<div class="adm-tile"><b>' + n + '</b><span>' + l + '</span></div>'; }
    return '<div class="adm-tiles">' + tile(USERS.length, 'signed-up users') + tile(new7, 'new in the last 7 days') + tile(act7, 'active in the last 7 days') +
      tile(prog, 'with saved progress') + tile(tests, 'mock tests taken (saved)') + tile(ev7, 'activity events, last 7 days') + (REQ ? tile(REQ.filter(function (r) { return t(r.created_at) >= wk; }).length, 'requests, last 7 days') : '') + '</div>';
  }

  function usersView() {
    var list = shown();
    var rows = list.map(function (u) {
      var S = u.S;
      return '<tr data-u="' + esc(u.id) + '"' + (open === u.id ? ' class="on"' : '') + '><td><b>' + esc(u.name || '—') + '</b><div class="small muted">' + esc(u.email || '') + (u.phone ? ' · ' + esc(u.phone) : '') + '</div></td>' +
        '<td>' + day(u.signed_up) + '</td><td>' + ago(u.last_sign_in) + '</td><td>' + ago(lastActive(u) ? new Date(lastActive(u)).toISOString() : null) + '</td>' +
        '<td class="r">' + S.tests.length + '</td><td class="r">' + S.answered + '</td><td>' + esc(S.exams.slice(0, 4).join(', ') || '—') + (S.exams.length > 4 ? ' +' + (S.exams.length - 4) : '') + '</td><td class="r">' + (u.events || 0) + '</td></tr>' +
        (open === u.id ? '<tr class="adm-det"><td colspan="8" id="adm-det">' + detail(u) + '</td></tr>' : '');
    }).join('');
    return '<div class="adm-bar"><input type="search" id="adm-q" placeholder="Search name, email or phone" value="' + esc(q) + '">' +
      '<select id="adm-f"><option value="all">All users</option><option value="active">Active in last 7 days</option><option value="new">Signed up in last 7 days</option><option value="tests">Took a mock test</option></select>' +
      '<span class="small muted">' + list.length + ' shown</span></div>' +
      '<div class="tscroll"><table class="adm-t"><thead><tr><th>User</th><th>Signed up</th><th>Last sign-in</th><th>Last active</th><th class="r">Tests</th><th class="r">Practice Qs</th><th>Exams chosen</th><th class="r">Events</th></tr></thead><tbody>' +
      (rows || '<tr><td colspan="8" class="muted">No users match.</td></tr>') + '</tbody></table></div>' +
      '<p class="small muted">Tap a user to see their details. Tests, practice and exams come from the progress each signed-in user saves; people who never sign in are not listed.</p>';
  }

  function detail(u) {
    var S = u.S, h = '<div class="adm-grid"><div><h3>Contact</h3><table class="kvt"><tbody>' +
      '<tr><th>Name</th><td>' + esc(u.name || '—') + '</td></tr>' +
      '<tr><th>Email</th><td>' + (u.email ? '<a href="mailto:' + esc(u.email) + '">' + esc(u.email) + '</a>' : '—') + '</td></tr>' +
      '<tr><th>Phone</th><td>' + esc(u.phone || 'Not collected') + '</td></tr>' +
      '<tr><th>Signs in with</th><td>' + esc(u.provider || '—') + '</td></tr>' +
      '<tr><th>Signed up</th><td>' + when(u.signed_up) + '</td></tr>' +
      '<tr><th>Last sign-in</th><td>' + when(u.last_sign_in) + '</td></tr>' +
      '<tr><th>Progress last saved</th><td>' + when(u.progress_updated) + '</td></tr></tbody></table></div>' +
      '<div><h3>What they use</h3><table class="kvt"><tbody>' +
      '<tr><th>Exams chosen</th><td>' + esc(S.exams.join(', ') || '—') + '</td></tr>' +
      '<tr><th>State</th><td>' + esc(S.state || '—') + '</td></tr>' +
      '<tr><th>Practice questions answered</th><td>' + S.answered + '</td></tr>' +
      '<tr><th>Daily quiz</th><td>' + (S.daily ? S.daily.days + ' days played, best streak ' + S.daily.best + (S.daily.last ? ', last ' + esc(S.daily.last) : '') : '—') + '</td></tr>' +
      '<tr><th>Study plan</th><td>' + (S.plan ? 'Made one' : '—') + '</td></tr>' +
      (S.kids ? '<tr><th>Kids games</th><td>' + S.kids.rounds + ' rounds, ' + S.kids.perfect + ' perfect</td></tr>' : '') +
      '</tbody></table></div></div>';
    h += '<h3>Mock tests (' + S.tests.length + ')</h3>' + (S.tests.length ? '<div class="tscroll"><table><thead><tr><th>Test</th><th class="r">Score</th><th>Taken</th></tr></thead><tbody>' +
      S.tests.slice(0, 30).map(function (x) { return '<tr><td>' + esc(x.id.replace(/-/g, ' ')) + '</td><td class="r">' + esc(x.s) + ' / ' + esc(x.t) + '</td><td>' + (x.at ? when(new Date(x.at).toISOString()) : esc(x.d)) + '</td></tr>'; }).join('') +
      '</tbody></table></div>' : '<p class="small muted">No mock tests saved.</p>');
    h += '<h3>Recent activity</h3><div id="adm-uact"><p class="small muted">Loading…</p></div>';
    return h;
  }

  function what(a) {
    var d = a.detail || {};
    if (a.kind === 'visit') return 'Opened a page';
    if (a.kind === 'mock') return 'Finished a mock test' + (d.title ? ': ' + esc(d.title) : '') + (d.max ? ' (' + esc(d.score) + ' / ' + esc(d.max) + ')' : '');
    if (a.kind === 'daily') return 'Finished the daily quiz (' + esc(d.score) + ' / ' + esc(d.of) + ')';
    return esc(a.kind);
  }
  function actTable(rows, withUser) {
    if (!rows.length) return '<p class="small muted">No activity recorded yet. Activity is logged from the day this tracking goes live, for signed-in users only.</p>';
    return '<div class="tscroll"><table class="adm-t"><thead><tr><th>When</th>' + (withUser ? '<th>User</th>' : '') + '<th>What</th><th>Page</th></tr></thead><tbody>' +
      rows.map(function (a) { return '<tr><td>' + when(a.created_at) + '</td>' + (withUser ? '<td>' + esc(a.email) + '</td>' : '') + '<td>' + what(a) + '</td><td><a href="' + esc(a.path || '/') + '">' + esc(a.path || '') + '</a></td></tr>'; }).join('') + '</tbody></table></div>';
  }

  /* Requests sent from /request/ (tools/request-setup.sql). */
  function reqView() {
    if (!REQ) return '<p class="small muted">' + esc(REQ_ERR || 'Loading requests…') + '</p>';
    if (!REQ.length) return '<p class="small muted">No requests yet. Requests sent from the Request an exam page show here.</p>';
    return '<div class="tscroll"><table class="adm-t"><thead><tr><th>When</th><th>Exam or topic</th><th>Needs</th><th>Note</th><th>Sent from</th></tr></thead><tbody>' +
      REQ.map(function (r) {
        var ex = [r.exam, r.other].filter(Boolean).join(' / ');
        var pg = r.page && /^https:\/\/www\.a2zprep\.in\//.test(r.page) ? r.page.slice(22) : '';
        return '<tr><td>' + when(r.created_at) + '</td><td>' + esc(ex || '—') + '</td><td>' + esc((r.wants || []).join(', ') || '—') + '</td><td>' + esc(r.note || '') + '</td><td>' +
          (pg ? '<a href="' + esc(pg) + '">' + esc(pg) + '</a>' : '') + '</td></tr>';
      }).join('') + '</tbody></table></div>';
  }
  function loadReq() {
    A2Z.sb().then(function (c) { return c.rpc('admin_requests', { p_limit: 1000 }); }).then(function (r) {
      if (r.error) { REQ = null; REQ_ERR = /could not find|does not exist/i.test(r.error.message || '') || r.error.code === 'PGRST202' ? 'Requests are not set up yet. Run tools/request-setup.sql in the Supabase SQL editor, then reload this page.' : 'Could not load requests: ' + (r.error.message || 'unknown error'); }
      else REQ = r.data || [];
      if (USERS.length || view === 'req') render();
    }, function () { REQ_ERR = 'Could not load requests.'; if (view === 'req') render(); });
  }

  function render() {
    box.innerHTML = tiles() +
      '<div class="adm-tabs"><button type="button" class="mk-tab' + (view === 'users' ? ' on' : '') + '" data-v="users">Users</button><button type="button" class="mk-tab' + (view === 'act' ? ' on' : '') + '" data-v="act">Recent activity</button><button type="button" class="mk-tab' + (view === 'req' ? ' on' : '') + '" data-v="req">Requests' + (REQ ? ' (' + REQ.length + ')' : '') + '</button>' +
      '<span class="adm-sp"></span><button type="button" class="btn ghost" id="adm-csv">Download CSV</button><button type="button" class="btn ghost" id="adm-re">Refresh</button></div>' +
      (view === 'users' ? usersView() : view === 'req' ? reqView() : actTable(ACT, true));
    var f = document.getElementById('adm-f'); if (f) f.value = filt;
    var qi = document.getElementById('adm-q');
    if (qi) qi.addEventListener('input', function () { q = qi.value; var pos = qi.selectionStart; render(); var n = document.getElementById('adm-q'); n.focus(); try { n.setSelectionRange(pos, pos); } catch (e) { } });
    if (f) f.addEventListener('change', function () { filt = f.value; render(); });
    if (open && document.getElementById('adm-uact')) loadUserAct(open);
  }

  box.addEventListener('click', function (ev) {
    var tab = ev.target.closest('[data-v]'); if (tab) { view = tab.getAttribute('data-v'); render(); return; }
    if (ev.target.id === 'adm-csv') { csv(); return; }
    if (ev.target.id === 'adm-re') { load(); return; }
    if (ev.target.closest('a') || ev.target.closest('#adm-det')) return;
    var tr = ev.target.closest('tr[data-u]'); if (tr) { var id = tr.getAttribute('data-u'); open = open === id ? null : id; render(); }
  });

  function loadUserAct(id) {
    A2Z.sb().then(function (c) { return c.rpc('admin_activity', { p_user: id, p_limit: 100 }); }).then(function (r) {
      var el = document.getElementById('adm-uact'); if (!el || open !== id) return;
      el.innerHTML = r.error ? '<p class="small muted">Activity log is not set up yet.</p>' : actTable(r.data || [], false);
    });
  }

  function csv() {
    var head = ['name', 'email', 'phone', 'signed_up', 'last_sign_in', 'last_active', 'mock_tests', 'practice_questions', 'exams_chosen', 'daily_quiz_days', 'events'];
    var lines = [head.join(',')].concat(shown().map(function (u) {
      var la = lastActive(u);
      return [u.name, u.email, u.phone, u.signed_up, u.last_sign_in, la ? new Date(la).toISOString() : '', u.S.tests.length, u.S.answered, u.S.exams.join(' '), u.S.daily ? u.S.daily.days : 0, u.events || 0]
        .map(function (v) { v = String(v == null ? '' : v); if (/^[=+\-@]/.test(v)) v = "'" + v; return /[",\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; }).join(',');
    }));
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([lines.join('\n')], { type: 'text/csv' }));
    a.download = 'a2zprep-users-' + new Date().toISOString().slice(0, 10) + '.csv';
    document.body.appendChild(a); a.click(); a.remove();
  }

  function load() {
    msg('<p>Loading users…</p>');
    A2Z.sb().then(function (c) {
      return Promise.all([c.rpc('admin_users'), c.rpc('admin_activity', { p_user: null, p_limit: 500 })]);
    }).then(function (r) {
      var e = r[0].error;
      if (e) {
        if (e.code === '42501' || /not allowed/i.test(e.message || '')) return msg('<h2>Not available</h2><p>This page is only for the A2Z Prep site owner.</p>');
        if (e.code === 'PGRST202' || e.code === '42883' || /could not find|does not exist/i.test(e.message || '')) return msg('<h2>Setup needed</h2><p>The admin database setup has not been run in Supabase yet. Run <code>tools/admin-setup.sql</code> in the Supabase SQL editor, then reload this page.</p>');
        return msg('<h2>Could not load users</h2><p>' + esc(e.message || 'Unknown error') + '</p>');
      }
      USERS = (r[0].data || []).map(function (u) { u.S = summary(u.progress); return u; });
      ACT = r[1].error ? [] : (r[1].data || []);
      render();
      loadReq();
    }).catch(function () { msg('<h2>Could not reach the sign-in service</h2><p>Check your connection and reload the page.</p>'); });
  }

  function start() {
    if (!window.A2Z_AUTH || !window.A2Z) return msg('<h2>Sign-in is not set up</h2><p>This build of the site has no sign-in, so the admin page cannot load.</p>');
    A2Z.user().then(function (u) {
      if (!u) return msg('<h2>Sign in first</h2><p>This page is only for the site owner.</p><p><a class="btn" href="/login/?next=%2Fadmin%2F">Sign in</a></p>');
      load();
    }).catch(function () { msg('<h2>Could not reach the sign-in service</h2><p>Check your connection and reload the page.</p>'); });
  }
  // Deferred scripts run before DOMContentLoaded, and auth.js comes after this file, so wait for it.
  if (document.readyState === 'complete') start(); else document.addEventListener('DOMContentLoaded', start);
})();
