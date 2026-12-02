/* Clevix Tech: content protection (same as Clevix Ed).
 * Makes casual copying hard: no text selection, no copy/cut, no right-click menu, no image dragging, no "Save page"
 * or "View source" shortcuts, and a copyright watermark when printing. It cannot stop screenshots or someone who
 * switches JavaScript off, so the copyright notice and the robots.txt rules are the other half of the protection.
 * Stays out of the way of learning: typing, selecting and copying still work inside inputs, text boxes, code editors
 * and anything marked class="allow-copy" (or data-allow-copy), and the site's own Copy/Share buttons (which use the
 * Clipboard API) keep working. Search engines and screen readers read the page as before. */
(function () {
  'use strict';
  if (window.__ceProtect) return;
  window.__ceProtect = true;

  var SITE = 'https://clevixtech.com';
  var OK = 'input, textarea, select, [contenteditable=""], [contenteditable="true"], .allow-copy, [data-allow-copy], a[href^="mailto:"], a[href^="tel:"]';
  function allowed(node) {
    var el = node && (node.nodeType === 1 ? node : node.parentElement);
    return !!(el && el.closest && el.closest(OK));
  }
  function selectionAllowed() {
    var a = document.activeElement;
    if (a && allowed(a) && (a.tagName === 'INPUT' || a.tagName === 'TEXTAREA' || a.isContentEditable)) return true;
    var s = window.getSelection && window.getSelection();
    return !!(s && s.rangeCount && allowed(s.anchorNode) && allowed(s.focusNode));
  }

  var css = document.createElement('style');
  css.textContent =
    'html,body{-webkit-user-select:none;-moz-user-select:none;user-select:none;-webkit-touch-callout:none}' +
    'input,textarea,select,[contenteditable=""],[contenteditable="true"],.allow-copy,[data-allow-copy],a[href^="mailto:"],a[href^="tel:"]{-webkit-user-select:text;-moz-user-select:text;user-select:text;-webkit-touch-callout:default}' +
    'img,svg,canvas,video{-webkit-user-drag:none;user-drag:none}' +
    '@media print{body::before{content:"\\00A9  Clevix Tech \\00B7  clevixtech.com";display:block;' +
    'text-align:center;font:600 11pt system-ui,sans-serif;color:#555;padding:6pt 0;border-bottom:1px solid #999;margin-bottom:8pt}' +
    'body::after{content:"\\00A9  Clevix Tech. Copying or republishing this content is not allowed.";position:fixed;bottom:0;left:0;right:0;' +
    'text-align:center;font:9pt system-ui,sans-serif;color:#777}}';
  (document.head || document.documentElement).appendChild(css);

  function notice(e) {
    if (selectionAllowed()) return;
    e.preventDefault();
    try {
      if (e.clipboardData) e.clipboardData.setData('text/plain', '© Clevix Tech. Read it at ' + SITE + location.pathname);
    } catch (err) { /* clipboard not available */ }
  }
  document.addEventListener('copy', notice, true);
  document.addEventListener('cut', notice, true);
  document.addEventListener('contextmenu', function (e) { if (!allowed(e.target)) e.preventDefault(); }, true);
  document.addEventListener('dragstart', function (e) { if (!allowed(e.target)) e.preventDefault(); }, true);
  document.addEventListener('selectstart', function (e) { if (!allowed(e.target)) e.preventDefault(); }, true);

  document.addEventListener('keydown', function (e) {
    var k = (e.key || '').toLowerCase(), mod = e.ctrlKey || e.metaKey;
    var blocked =
      e.key === 'F12' ||
      (mod && (k === 's' || k === 'u')) ||                                   // save page, view source
      (mod && e.shiftKey && (k === 'i' || k === 'j' || k === 'c')) ||         // developer tools
      (mod && e.altKey && (k === 'i' || k === 'j' || k === 'c')) ||           // developer tools (Mac)
      (mod && k === 'a' && !allowed(e.target)) ||                             // select all, outside text boxes
      (mod && (k === 'c' || k === 'x') && !selectionAllowed());               // copy / cut outside text boxes
    if (blocked) { e.preventDefault(); e.stopPropagation(); }
  }, true);
})();
