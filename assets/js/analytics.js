/* Clevix Tech: Google Analytics 4, only with the visitor's consent.
 * Nothing from Google loads, and no cookie is set, until the visitor taps "Allow" on the small bar at the bottom.
 * "No thanks" (or ignoring the bar) means no analytics at all. The choice is kept in localStorage ('ct_analytics')
 * and can be changed on /privacy-policy/ (window.ClevixConsent). Google signals and ad personalisation are off;
 * no user id is sent. Withdrawing consent disables GA and deletes its _ga cookies. */
(function () {
  'use strict';
  if (window.__ctAnalytics) return;
  window.__ctAnalytics = true;

  var GA_ID = 'G-VCGB54WHL7', KEY = 'ct_analytics';
  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function put(v) { try { localStorage.setItem(KEY, v); } catch (e) { /* private mode: ask again next time */ } }

  function gaOn() {
    if (window.__ctGA) return;
    window.__ctGA = true;
    window['ga-disable-' + GA_ID] = false;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', GA_ID, { allow_google_signals: false, allow_ad_personalization_signals: false });
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
  }
  function gaOff() {
    window['ga-disable-' + GA_ID] = true;
    var root = '.' + location.hostname.split('.').slice(-2).join('.');
    document.cookie.split(';').forEach(function (c) {
      var n = c.split('=')[0].trim();
      if (/^_ga/.test(n)) ['', location.hostname, root].forEach(function (d) {
        document.cookie = n + '=; Max-Age=0; path=/' + (d ? '; domain=' + d : '');
      });
    });
  }
  function choose(v) {
    put(v);
    var bar = document.getElementById('ct-consent');
    if (bar) bar.remove();
    if (v === 'yes') gaOn(); else gaOff();
  }
  window.ClevixConsent = { get: get, set: choose };

  function showBar() {
    if (get() || document.getElementById('ct-consent')) return;
    var bar = document.createElement('div');
    bar.id = 'ct-consent';
    bar.setAttribute('role', 'dialog');
    bar.setAttribute('aria-label', 'Analytics choice');
    bar.innerHTML =
      '<p>We use Google Analytics to see which pages help visitors, only if you allow it. ' +
      '<a href="/privacy-policy/">Privacy policy</a></p>' +
      '<div><button type="button" data-ct="no">No thanks</button><button type="button" data-ct="yes">Allow</button></div>';
    var css = document.createElement('style');
    css.textContent =
      '#ct-consent{position:fixed;left:16px;right:16px;bottom:16px;z-index:9999;max-width:620px;margin:0 auto;display:flex;flex-wrap:wrap;' +
      'align-items:center;justify-content:space-between;gap:12px;padding:14px 16px;border-radius:14px;background:#141c30;color:#f8fafc;' +
      'border:1px solid #1e2942;box-shadow:0 10px 30px rgba(0,0,0,.35);font:14px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}' +
      '#ct-consent p{margin:0;flex:1 1 260px}#ct-consent a{color:#93b4ff}' +
      '#ct-consent div{display:flex;gap:8px}#ct-consent button{min-height:40px;padding:0 16px;border-radius:10px;font:inherit;font-weight:600;cursor:pointer;' +
      'border:1px solid #334155;background:transparent;color:#f8fafc}#ct-consent button[data-ct=yes]{background:#3b82f6;border-color:#3b82f6}';
    document.head.appendChild(css);
    bar.addEventListener('click', function (e) {
      var b = e.target.closest('[data-ct]');
      if (b) choose(b.getAttribute('data-ct'));
    });
    document.body.appendChild(bar);
  }

  if (get() === 'yes') gaOn();
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', showBar); else showBar();
})();
