"""Tells IndexNow search engines (Bing, and through it DuckDuckGo, Yahoo, Yandex, Seznam, Naver) which pages changed.
Run AFTER the push to main has gone live:
  python tools/indexnow.py          -> URLs whose sitemap <lastmod> is today
  python tools/indexnow.py --all    -> every sitemap URL
The key file <KEY>.txt sits at the site root and proves the site is ours. Only public sitemap URLs are sent."""
import datetime, json, os, re, sys, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = 'clevixtech.com'
KEY = 'df0586ce0d214be491318b76074f0b9a'

sm = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
pairs = re.findall(r'<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>', sm)
today = datetime.date.today().isoformat()
urls = [u.replace('&amp;', '&') for u, d in pairs if '--all' in sys.argv or d.startswith(today)]
if not urls:
    print('indexnow: nothing changed today'); sys.exit(0)
body = json.dumps({'host': HOST, 'key': KEY, 'keyLocation': f'https://{HOST}/{KEY}.txt', 'urlList': urls[:10000]}).encode('utf-8')
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body, headers={'Content-Type': 'application/json; charset=utf-8'})
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print(f'indexnow: sent {len(urls)} URL(s), HTTP {r.status}')
except urllib.error.HTTPError as e:
    print(f'indexnow: HTTP {e.code} {e.reason}', e.read()[:300])
