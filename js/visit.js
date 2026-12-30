// Counts visits and Play Store taps per day by where people came from. No cookie, no IP address and no visitor id is stored by
// this site: the server only adds 1 to a daily counter. "?s=<code>" names the source of a link (e.g. ?s=ig-bio).
(function () {
  'use strict';
  var URL_ = 'https://klafrhlcxyyxdbrdenwk.supabase.co/rest/v1/rpc/web_hit';
  var KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImtsYWZyaGxjeHl5eGRicmRlbndrIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODQ1NDAzNTMsImV4cCI6MjEwMDExNjM1M30.EaNjyS4dmDuzWh04hXm1HCRDw6XXq93tqxgz3Za70us'; // the public anon key, the same one the app ships
  var STORE = 'artosku-visit';
  var path = location.pathname;
  var lang = document.documentElement.lang === 'en' ? 'en' : 'id';
  var page = /tutorial/.test(path) ? 'tutorial' : /early-access/.test(path) ? 'early-access' : /privacy/.test(path) ? 'privacy' : /terms/.test(path) ? 'terms' : 'home';
  var ua = navigator.userAgent || '';
  var robot = navigator.webdriver || /bot|crawl|spider|slurp|headless|lighthouse|facebookexternalhit|preview/i.test(ua);

  function clean(v) {
    return String(v || '').toLowerCase().replace(/[^a-z0-9-]+/g, '-').replace(/^-+/, '').slice(0, 40).replace(/-+$/, '');
  }
  var NAMES = { instagram: 'ig', facebook: 'fb', whatsapp: 'wa', twitter: 'x', youtube: 'yt' };
  function fromHost() {
    var host;
    try { host = new URL(document.referrer).hostname.toLowerCase().replace(/^www\./, ''); } catch (e) { return ''; }
    if (!host || host === location.hostname.replace(/^www\./, '')) return '';
    var known = [[/(^|\.)instagram\.com$/, 'ig'], [/(^|\.)tiktok\.com$/, 'tiktok'], [/(^|\.)threads\.(net|com)$/, 'threads'],
      [/(^|\.)(facebook\.com|fb\.com|fb\.me)$/, 'fb'], [/(^|\.)(whatsapp\.com|wa\.me)$/, 'wa'], [/^(t\.co|twitter\.com|x\.com)$/, 'x'],
      [/(^|\.)(youtube\.com|youtu\.be)$/, 'yt'], [/(^|\.)google\.[a-z.]+$/, 'google'], [/(^|\.)bing\.com$/, 'bing']];
    for (var i = 0; i < known.length; i++) if (known[i][0].test(host)) return known[i][1];
    return clean('web-' + host); // "web-" so a host can never read as one of the social names
  }
  function fromApp() {
    if (/Barcelona/.test(ua)) return 'threads';
    if (/Instagram/.test(ua)) return 'ig';
    if (/TikTok|musical_ly|BytedanceWebview/i.test(ua)) return 'tiktok';
    if (/FBAN|FBAV|FB_IAB/.test(ua)) return 'fb';
    return '';
  }
  function detect() {
    var q = new URLSearchParams(location.search);
    var utm = clean(q.get('utm_source'));
    return clean(q.get('s')) || NAMES[utm] || utm || fromHost() || fromApp() || 'langsung';
  }

  function hit(kind, source) {
    if (robot) return Promise.resolve();
    try {
      return fetch(URL_, {
        method: 'POST', keepalive: true,
        headers: { apikey: KEY, Authorization: 'Bearer ' + KEY, 'Content-Type': 'application/json' },
        body: JSON.stringify({ p_source: source, p_page: page, p_lang: lang, p_kind: kind })
      }).catch(function () {});
    } catch (e) { return Promise.resolve(); }
  }

  // one visit per browser session; the source is remembered until the Play button is tapped
  var source = '', seen = false;
  try { source = sessionStorage.getItem(STORE) || ''; seen = !!source; } catch (e) { /* private window */ }
  // another of our links opened in the same tab is a new visit of that source; reloading the same address is not
  var named = clean(new URLSearchParams(location.search).get('s'));
  if (!source || (named && named !== source)) {
    seen = false;
    source = detect();
    try { sessionStorage.setItem(STORE, source); } catch (e) { /* private window */ }
  }
  var counted = seen ? Promise.resolve() : hit('visit', source);

  var PLAY = 'a[href*="play.google.com/store/apps/details"]';
  function withReferrer(href) {
    return /[?&]referrer=/.test(href) ? href : href + '&referrer=utm_source%3D' + encodeURIComponent(source) + '%26utm_medium%3Dweb';
  }
  function decorate() {
    var links = document.querySelectorAll(PLAY);
    for (var i = 0; i < links.length; i++) links[i].href = withReferrer(links[i].href);
  }
  function tapped(ev) {
    var a = ev.target.closest && ev.target.closest(PLAY);
    if (!a || (ev.type === 'auxclick' && ev.button !== 1)) return;
    a.href = withReferrer(a.href);
    hit('play', source);
  }
  document.addEventListener('click', tapped, true);
  document.addEventListener('auxclick', tapped, true);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', decorate);
  else decorate();

  // the early-access page sends people on to the store: that is a visit and a Play tap; count, but wait at most 300 ms
  var to = document.body && document.body.getAttribute('data-redirect');
  if (to) {
    var gone = false;
    var go = function () { if (!gone) { gone = true; location.replace(withReferrer(to)); } };
    counted.then(function () { return hit('play', source); }).then(go);
    setTimeout(go, 300);
  }
})();
