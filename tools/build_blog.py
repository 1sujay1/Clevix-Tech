"""Builds /blog/ and /blog/<slug>/ from tools/blog/*.md, plus the sitemap entries and the home page list.
Run from anywhere:  python tools/build_blog.py"""
import os, re, html, json, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://clevixtech.com'
DATE, DATE_H = '2026-12-17', '17 December 2026'
E = html.escape

def inline(t):
    codes = []
    def keep(m): codes.append(f'<code>{E(m[1])}</code>'); return f'\x00{len(codes)-1}\x00'
    t = re.sub(r'`([^`]+)`', keep, t)
    t = E(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    def link(m):
        ext = m[2].startswith('http')
        return f'<a href="{m[2]}"' + (' target="_blank" rel="noopener noreferrer"' if ext else '') + f'>{m[1]}</a>'
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, t)
    return re.sub('\x00(\\d+)\x00', lambda m: codes[int(m[1])], t)

def md(src):
    out, lines, i = [], src.strip().split('\n'), 0
    while i < len(lines):
        l = lines[i]
        if not l.strip(): i += 1; continue
        if l.startswith('## '): out.append(f'<h2>{inline(l[3:])}</h2>'); i += 1; continue
        if l.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')]) if not re.match(r'^\|[\s|:-]+\|$', lines[i]) or not set(lines[i]) <= set('|-: ') or '-' not in lines[i] else None
                i += 1
            out.append('<div class="blog-table"><table><thead><tr>' + ''.join(f'<th scope="col">{inline(c)}</th>' for c in rows[0]) + '</tr></thead><tbody>'
                       + ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows[1:]) + '</tbody></table></div>'); continue
        for pat, tag in ((r'^- ', 'ul'), (r'^\d+\. ', 'ol')):
            if re.match(pat, l):
                start = int(re.match(r'\d+', l)[0]) if tag == 'ol' else 1; items = []
                while i < len(lines) and re.match(pat, lines[i]): items.append(f'<li>{inline(re.sub(pat, "", lines[i]))}</li>'); i += 1
                out.append(f'<{tag}' + (f' start="{start}"' if start > 1 else '') + '>' + ''.join(items) + f'</{tag}>'); break
        else:
            if l.startswith('> '):
                q = []
                while i < len(lines) and lines[i].startswith('> '): q.append(inline(lines[i][2:])); i += 1
                out.append('<blockquote><p>' + '<br>'.join(q) + '</p></blockquote>'); continue
            p = []
            while i < len(lines) and lines[i].strip() and not re.match(r'^(## |\||- |\d+\. |> )', lines[i]): p.append(lines[i]); i += 1
            if not p: p, i = [l], i + 1
            out.append(f'<p>{inline(" ".join(p))}</p>')
    return '\n          '.join(out)

def load():
    arts = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'tools', 'blog', '*.md'))):
        for part in re.split(r'^=== ', open(f, encoding='utf-8').read(), flags=re.M)[1:]:
            slug, title, desc, cat, body = part.split('\n', 4)
            arts.append({'slug': slug.strip(), 'title': title[7:].strip(), 'desc': desc[6:].strip(), 'cat': cat[5:].strip(), 'body': body})
    return arts

def page(title, desc, url, crumbs, hero, main, ld):
    items = [{'@type': 'ListItem', 'position': n + 1, 'name': c[0], 'item': SITE + c[1]} for n, c in enumerate(crumbs)]
    data = json.dumps({'@context': 'https://schema.org', '@graph': [{'@type': 'BreadcrumbList', 'itemListElement': items}] + ld}, ensure_ascii=False)
    nav = '\n          <span class="breadcrumb-sep">/</span>\n          '.join(
        f'<a href="{u}">{E(n)}</a>' if k < len(crumbs) - 1 else f'<span aria-current="page">{E(n)}</span>' for k, (n, u) in enumerate(crumbs))
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{E(title, quote=False)}</title>
  <meta name="description" content="{E(desc)}" />
  <meta name="robots" content="index, follow, max-image-preview:large" />
  <link rel="canonical" href="{url}" />
  <link rel="icon" type="image/x-icon" href="/favicon.ico" />
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/img/favicon-32x32.png" />
  <link rel="apple-touch-icon" sizes="180x180" href="/assets/img/apple-touch-icon.png" />
  <meta property="og:title" content="{E(title)}" />
  <meta property="og:description" content="{E(desc)}" />
  <meta property="og:type" content="{'article' if len(crumbs) > 2 else 'website'}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{SITE}/assets/img/logo-full.png" />
  <meta property="og:site_name" content="Clevix Tech" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="stylesheet" href="/assets/css/style.css" />
  <link rel="stylesheet" href="/assets/css/components.css" />
  <link rel="stylesheet" href="/assets/css/pages.css" />
  <link rel="stylesheet" href="/assets/css/blog.css" />
  <script type="application/ld+json">{data.replace('</', '<' + chr(92) + '/')}</script>
  <script src="/assets/js/analytics.js" defer></script>
  <meta name="copyright" content="Clevix Tech">
  <script src="/assets/js/protect.js"></script>
</head>
<body>
  <div id="shared-header"></div>

  <main>
    <section class="page-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          {nav}
        </nav>
        {hero}
      </div>
    </section>

    <section class="section">
      <div class="container">
        {main}
      </div>
    </section>
  </main>

  <div id="shared-footer"></div>
  <script src="/assets/js/config.js"></script>
  <script src="/assets/js/components.js"></script>
  <script src="/assets/js/cards-3d.js"></script>
  <script src="/assets/js/popup.js"></script>
  <script src="/assets/js/main.js"></script>
</body>
</html>
'''

def card(a): return (f'<a class="blog-card" href="/blog/{a["slug"]}/"><span class="blog-cat">{E(a["cat"])}</span><strong>{E(a["title"], quote=False)}</strong><span>{E(a["desc"], quote=False)}</span></a>')
def write(rel, s):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8', newline='\n').write(s)

def main():
    arts = load(); assert len({a['slug'] for a in arts}) == len(arts)
    org = {'@type': 'Organization', 'name': 'Clevix Tech', 'url': SITE + '/', 'logo': {'@type': 'ImageObject', 'url': SITE + '/assets/img/logo-full.png'}}
    for k, a in enumerate(arts):
        url = f'{SITE}/blog/{a["slug"]}/'; mins = max(2, round(len(a['body'].split()) / 200))
        rel = [b for b in arts if b is not a and b['cat'] == a['cat']][:3]; rel += [arts[(k + n) % len(arts)] for n in range(1, 6) if arts[(k + n) % len(arts)] not in rel][:3 - len(rel)]
        hero = f'<span class="eyebrow">{E(a["cat"])}</span>\n        <h1>{E(a["title"], quote=False)}</h1>\n        <p class="hero-subtitle">By the Clevix Tech team · {DATE_H} · {mins} min read</p>'
        body = (f'<article class="legal-content blog-body">\n          {md(a["body"])}\n        </article>\n        <div class="blog-more"><h2>Read next</h2><div class="blog-grid">' + ''.join(card(b) for b in rel)
                + '</div><p><a href="/blog/">All articles</a> · <a href="/contact/">Ask us a question</a></p></div>')
        write(f'blog/{a["slug"]}/index.html', page(a['title'] if len(a['title']) > 47 else a['title'] + ' | Clevix Tech', a['desc'], url, [('Home', '/'), ('Blog', '/blog/'), (a['title'], f'/blog/{a["slug"]}/')], hero, body,
              [{'@type': 'BlogPosting', 'headline': a['title'], 'description': a['desc'], 'datePublished': DATE, 'dateModified': DATE, 'inLanguage': 'en-IN', 'mainEntityOfPage': url, 'image': SITE + '/assets/img/logo-full.png', 'author': org, 'publisher': org}]))
    hero = '<span class="eyebrow">Clevix Tech Blog</span>\n        <h1>Plain Guides to Websites, Apps and Getting Found Online</h1>\n        <p class="hero-subtitle">Short, practical articles for small businesses in India. No jargon, and no promises we cannot keep.</p>'
    cats = []; [cats.append(a['cat']) for a in arts if a['cat'] not in cats]
    body = ''.join(f'<div class="blog-sec"><h2>{E(c)}</h2><div class="blog-grid">' + ''.join(card(a) for a in arts if a['cat'] == c) + '</div></div>' for c in cats)
    body += ('<div class="legal-content blog-about"><h2>How we write these articles</h2><p>We draft articles with the help of AI tools and check rules, prices and limits against official pages, which we link at the end. '
             'Examples with invented businesses are only examples. If you find a mistake, write to <a href="mailto:info@clevixtech.com">info@clevixtech.com</a> and we will correct it.</p>'
             '<p>Studying for an exam or helping a student? Our free learning website, <a href="https://edu.clevixtech.com/">Clevix Ed</a>, has labs, practice questions and courses.</p></div>')
    write('blog/index.html', page('Clevix Tech Blog: Website, App and SEO Guides for Small Business', 'Practical guides for small businesses in India: website costs, mobile apps, Google search, local listings, ads and online security, in plain English.',
          SITE + '/blog/', [('Home', '/'), ('Blog', '/blog/')], hero, body, [{'@type': 'Blog', 'name': 'Clevix Tech Blog', 'url': SITE + '/blog/', 'publisher': org, 'blogPost': [{'@type': 'BlogPosting', 'headline': a['title'], 'url': f'{SITE}/blog/{a["slug"]}/'} for a in arts]}]))
    # sitemap
    p = os.path.join(ROOT, 'sitemap.xml'); s = open(p, encoding='utf-8', newline='').read()
    s = re.sub(r'\s*<url>\s*<loc>https://clevixtech\.com/blog/[^<]*</loc>.*?</url>', '', s, flags=re.S)
    add = ''.join(f'\n  <url>\n    <loc>{SITE}/blog/{x}</loc>\n    <lastmod>{DATE}</lastmod>\n  </url>' for x in [''] + [a['slug'] + '/' for a in arts])
    open(p, 'w', encoding='utf-8', newline='').write(s.rstrip().replace('</urlset>', '').rstrip() + add + '\n</urlset>\n')
    # home page list
    p = os.path.join(ROOT, 'index.html'); s = open(p, encoding='utf-8', newline='').read()
    pick = [a for a in arts if a['slug'] in ('what-does-a-1999-website-include', 'google-business-profile-checklist', 'publish-first-android-app-google-play', 'how-to-write-a-website-brief', 'google-ads-or-meta-ads-small-budget', 'protect-business-website-and-accounts')]
    sec = ('<!-- BLOG-START -->\n    <section class="section section-alt" id="guides" aria-labelledby="guidesTitle">\n      <div class="container">\n        <div class="section-header">\n          <span class="eyebrow">From Our Blog</span>\n          <h2 id="guidesTitle" class="section-title">Helpful Guides For Small Businesses</h2>\n        </div>\n        <div class="blog-grid">'
           + ''.join(card(a) for a in pick) + '</div>\n        <p class="blog-all"><a href="/blog/" class="btn btn-outline btn-sm">Read all articles</a></p>\n      </div>\n    </section>\n    <!-- BLOG-END -->')
    if '<!-- BLOG-START -->' in s: s = re.sub(r'<!-- BLOG-START -->.*?<!-- BLOG-END -->', lambda m: sec, s, flags=re.S)
    else:
        m = '    <!-- TESTIMONIALS & CLIENT EXPERIENCES (AUTO CAROUSEL) -->'; assert s.count(m) == 1; s = s.replace(m, '    ' + sec + '\n\n' + m)
        s = s.replace('<link rel="stylesheet" href="/assets/css/pages.css" />', '<link rel="stylesheet" href="/assets/css/pages.css" />\n  <link rel="stylesheet" href="/assets/css/blog.css" />', 1)
    open(p, 'w', encoding='utf-8', newline='').write(s)
    print(len(arts), 'articles')

main()
