# Builds the QWS short page of wen-crypto.com in English (update block only) and in the 26 gateway languages.
# Strings: tools/i18n/qws/en.json (reference) and tools/i18n/qws/tr.json ({lang: {key: text}}).
# Each language page reuses that language's own header and footer (taken from /<lang>/about/index.html),
# so the menu, the footer and the translation note stay in the language. Run: python3 tools/i18n/qws_i18n.py
import json, re, os, html
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
Q = os.path.join(os.path.dirname(__file__), 'qws')
EN = json.load(open(f'{Q}/en.json', encoding='utf-8'))
TR = json.load(open(f'{Q}/tr.json', encoding='utf-8'))
LANGS = [('zh','简体中文','zh-Hans'),('zh-hant','繁體中文','zh-Hant'),('hi','हिन्दी','hi'),('es','Español','es'),('ar','العربية','ar'),('fr','Français','fr'),('bn','বাংলা','bn'),('pt','Português','pt'),('id','Bahasa Indonesia','id'),('de','Deutsch','de'),('ja','日本語','ja'),('mr','मराठी','mr'),('vi','Tiếng Việt','vi'),('te','తెలుగు','te'),('ha','Hausa','ha'),('tr','Türkçe','tr'),('pa','ਪੰਜਾਬੀ','pa'),('sw','Kiswahili','sw'),('tl','Tagalog','tl'),('ta','தமிழ்','ta'),('ko','한국어','ko'),('th','ไทย','th'),('jv','Basa Jawa','jv'),('it','Italiano','it'),('gu','ગુજરાતી','gu'),('pl','Polski','pl')]
MINT = 'WENWENvqqNya429ubCdR81ZmD69brwQaaBYY6p3LCpk'
IMG = 'https://wen-watt.github.io/wen-media-f/qws/verified/01-deployed-from-the-verifiable-build.jpg'
U = {'live': 'https://wen-watt.github.io/qws/', 'repo': 'https://wen-watt.github.io/sources.html#qws-repo',
     'full': 'https://wen-watt.github.io/lab/qws.html#qws-verified', 'no18': 'https://wen-watt.github.io/sources.html#pub-18-devto',
     'key': 'https://wen-watt.github.io/qws/key/', 'proof': 'https://wen-watt.github.io/lab/live/qws-proof-live.html', 'src': 'https://wen-watt.github.io/sources.html#sa-pq6-verified'}
# version 2 and the articles No. 20: the same words in every language
MORE = ''.join(f' <a class="btn" href="https://wen-watt.github.io/sources.html#{a}">{t}</a>' for a, t in (('sa-v2-program', 'Hbbwe9sV… · v2'), ('pub-20-devto', 'No. 20 · dev.to'), ('pub-20-hashnode', 'No. 20 · Hashnode')))
e = html.escape
def update_block(S):
    items = ''.join(f'<li>{e(S[f"I{i}"])}</li>' for i in range(1, 9)) + ''.join(f'<li>{e(S[k])}</li>' for k in ('E2', 'E3', 'E5'))
    return (f'<section class="qr-up" id="qws-dec21" aria-labelledby="qws-dec21-t" style="border-top:1px solid var(--line);padding:22px 0">'
            f'<p class="small" style="color:#14f195">{e(S["K"])}</p><h2 id="qws-dec21-t">{e(S["T"])}</h2><p class="small" id="qws-v1-note"><strong>{e(S["V1"])}</strong></p>'
            f'<img src="{IMG}" alt="{e(S["ALT"])}" width="1600" height="900" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px;display:block;margin:10px 0">'
            f'<p>{e(S["L"])}</p><ol>{items}</ol><p>{e(S["N"])}</p><p class="small">{e(S["B"])}</p>'
            f'<p class="qr-links"><a class="btn primary" href="{U["key"]}">QWS/1 · K1–K14</a> <a class="btn" href="{U["live"]}">{e(S["A1"])}</a> <a class="btn" href="{U["proof"]}">64 / 64</a> <a class="btn" href="{U["repo"]}">{e(S["A2"])}</a> '
            f'<a class="btn" href="{U["no18"]}">{e(S["A4"])}</a> <a class="btn" href="{U["full"]}">{e(S["A3"])}</a></p></section>')
def rights_block(S):
    """The protocol of QWS in seven lines: open rights, one duty. The full page is on the main site."""
    items = ''.join(f'<li>{e(S[f"R{i}"])}</li>' for i in ('O', 1, 2, 3, 4, 6, 5))   # O: where WEN comes from, first
    return (f'<section class="qr-rights" id="qws-rights" aria-labelledby="qws-rights-t" style="border:2px solid #14f195;border-radius:14px;padding:18px 20px;margin:22px 0;scroll-margin-top:110px">'
            f'<h2 id="qws-rights-t">{e(S["RT"])}</h2><p><strong>{e(S["R0"])}</strong></p><ul>{items}</ul>'
            f'<p class="qr-links"><a class="btn primary" href="https://wen-watt.github.io/qws/start/" title="{e(S["RB0"])} · WEN · QWS">{e(S["RB0"])}</a> <a class="btn" href="https://wen-watt.github.io/qws/protocol/" title="{e(S["RF"])} · {e(S["RB1"])} · QWS · WEN"><strong>{e(S["RF"])}</strong> · {e(S["RB1"])}</a> <a class="btn" href="https://wen-watt.github.io/lab/graphs.html" title="{e(S["RB2"])} · WEN · QWS">{e(S["RB2"])}</a></p></section>')
def lang_main(S):
    return (f'<main id="main"><section class="qr" aria-labelledby="qr-title" style="max-width:980px;margin:0 auto;padding:clamp(32px,5vw,64px) var(--gut)">'
            f'<p class="small">{e(S["GK"])}</p><h1 id="qr-title" style="font:400 clamp(1.8rem,4vw,2.8rem)/1.1 var(--display);margin:0 0 .6rem">{e(S["GH"])}</h1>'
            f'<p>{e(S["GI"])}</p><p class="small">{e(S["B"])} {e(S["GO"])} <code>{MINT}</code></p>'
            + update_block(S) + rights_block(S) +
            f'<section aria-labelledby="qr-src" style="border-top:1px solid var(--line);padding-top:22px"><h2 id="qr-src">{e(S["GS"])}</h2>'
            f'<p class="qr-src"><a class="btn" href="{U["src"]}">6nit2t… · 1d9f6df9…</a> <a class="btn" href="{U["repo"]}">wen-watt/qws</a> <a class="btn" href="{U["no18"]}">No. 18</a>{MORE}</p>'
            f'<p class="small">{e(S["GC"])}</p></section></section></main>')
def url(lang=None): return 'https://wen-crypto.com/' + (lang + '/' if lang else '') + 'qws/'
def hreflang():
    out = [f'<link rel="alternate" hreflang="en" href="{url()}">'] + [f'<link rel="alternate" hreflang="{l[2]}" href="{url(l[0])}">' for l in LANGS]
    out.append(f'<link rel="alternate" hreflang="x-default" href="{url()}">')
    return '\n'.join(out)
def switcher(cur):
    items = [('en', 'English', url())] + [(l[0], l[1], url(l[0])) for l in LANGS]
    s = ''.join(f'<a href="{u}" hreflang="{c}" lang="{c}"' + (' aria-current="true"' if c == cur else '') + f'>{n}</a> ' for c, n, u in items)
    s += '<a href="https://wen-crypto.com/meow/" class="meow-link">=^.^= Meow</a> <a href="https://wen-crypto.com/ai/" class="loop-link">{ } Machine</a>'
    return f'<nav class="langs" aria-label="Languages">{s}</nav>'
def fix_switch(doc, cur):
    return re.sub(r'<nav[^>]*class="langs"[^>]*>.*?</nav>', lambda m: switcher(cur), doc, count=1, flags=re.S)
def build_lang(code, name, hl):
    S = TR[code]
    base = open(f'{ROOT}/{code}/about/index.html', encoding='utf-8').read()
    head_end = base.find('</head>')
    head = base[:head_end]
    head = re.sub(r'<title>.*?</title>', f'<title>{e(S["GT"])}</title>', head, flags=re.S)
    head = re.sub(r'(<meta content=")[^"]*(" name="description"/?>)', lambda m: m.group(1) + e(S['GD']) + m.group(2), head)
    head = re.sub(r'(<meta content=")[^"]*(" name="description">)', lambda m: m.group(1) + e(S['GD']) + m.group(2), head)
    head = re.sub(r'(<meta content=")[^"]*(" property="og:title"/?>)', lambda m: m.group(1) + e(S['GT']) + m.group(2), head)
    head = re.sub(r'(<meta content=")[^"]*(" property="og:description"/?>)', lambda m: m.group(1) + e(S['GD']) + m.group(2), head)
    head = re.sub(r'(<meta content=")[^"]*(" property="og:url"/?>)', lambda m: m.group(1) + url(code) + m.group(2), head)
    head = re.sub(r'(<meta content=")[^"]*(" property="og:image"/?>)', lambda m: m.group(1) + IMG + m.group(2), head)
    head = re.sub(r'(<meta content=")[^"]*(" property="og:image:alt"/?>)', lambda m: m.group(1) + e(S['ALT']) + m.group(2), head)
    head = re.sub(r'<link href="[^"]*" rel="canonical"/?>', f'<link href="{url(code)}" rel="canonical"/>', head)
    head = re.sub(r'\n?<link href="[^"]*" hreflang="[^"]*" rel="alternate"/?>', '', head)
    head = re.sub(r'\n?<link href="[^"]*" rel="alternate" title="Wen Loop[^"]*" type="application/json"/?>', '', head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": S['GT'], "description": S['GD'], "url": url(code), "inLanguage": hl,
          "isPartOf": {"@type": "WebSite", "name": "Wen gateway", "url": "https://wen-crypto.com/"}, "about": {"@type": "Thing", "name": "Quantum Wen Save"}}
    head = head.replace(f'<link href="{url(code)}" rel="canonical"/>', f'<link href="{url(code)}" rel="canonical"/>\n' + hreflang()) + \
        f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    body = base[head_end:]
    hdr = re.search(r'<header class="top">.*?</header>', body, re.S).group(0)
    hdr = hdr.replace(' aria-current="page"', '')
    if 'qws/' not in hdr:
        hdr = re.sub(r'(<a href="\.\./about-wen-token-wen-coin-crypto/">[^<]*</a></li>)', r'\1<li><a href="../qws/">QWS</a></li>', hdr, count=1)
    hdr = hdr.replace('<a href="../qws/">QWS</a>', '<a aria-current="page" href="../qws/">QWS</a>')
    foot = re.search(r'<footer.*?</footer>', body, re.S).group(0)
    foot = fix_switch(foot, code)
    pre = body[:body.find('<header class="top">')]
    post = body[body.find('</footer>') + len('</footer>'):]
    out = head + pre + hdr + '\n' + lang_main(S) + '\n' + foot + post
    os.makedirs(f'{ROOT}/{code}/qws', exist_ok=True)
    open(f'{ROOT}/{code}/qws/index.html', 'w', encoding='utf-8').write(out)
def build_en():
    p = f'{ROOT}/qws/index.html'
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'<section class="qr-up" id="qws-dec21".*?</section>', '', s, flags=re.S)
    anchor = '<article class="qr-card">'
    s = re.sub(r'<section class="qr-rights" id="qws-rights".*?</section>', '', s, flags=re.S)
    s = s.replace(anchor, update_block(EN) + rights_block(EN) + anchor, 1)
    s = re.sub(r'\n<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', s)
    s = s.replace('<link rel="canonical" href="https://wen-crypto.com/qws/">', '<link rel="canonical" href="https://wen-crypto.com/qws/">\n' + hreflang(), 1)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(EN["GD"])}">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{e(EN["GD"])}">', s, count=1)
    s = fix_switch(s, 'en')
    open(p, 'w', encoding='utf-8').write(s)
def menus():
    n = 0
    for l in LANGS:
        for dp, _, fs in os.walk(f'{ROOT}/{l[0]}'):
            for f in fs:
                if not f.endswith('.html') or dp.endswith('/qws'): continue
                fp = os.path.join(dp, f); s = open(fp, encoding='utf-8').read()
                m = re.search(r'<nav[^>]*id="nav"[^>]*>.*?</nav>', s, re.S)
                if not m or 'qws/' in m.group(0): continue
                nav = m.group(0)
                nav2 = re.sub(r'(<a href="((?:\.\./)*)about-wen-token-wen-coin-crypto/"[^>]*>[^<]*</a></li>)', lambda k: k.group(1) + f'<li><a href="{k.group(2)}qws/">QWS</a></li>', nav, count=1)
                if nav2 != nav:
                    s = s.replace(nav, nav2); open(fp, 'w', encoding='utf-8').write(s); n += 1
    return n
def seo():
    sm = open(f'{ROOT}/sitemap.xml', encoding='utf-8').read()
    import re as _re
    sm = _re.sub(r'<url><loc>https://wen-crypto.com/[a-z-]+/qws/</loc>.*?</url>\n?', '', sm)
    add = ''.join(f'<url><loc>{url(l[0])}</loc><lastmod>2026-12-23</lastmod></url>\n' for l in LANGS)
    # The place is found by the address, never by a date: on December 23, 2026 a fixed date here dropped 26 pages from the map.
    sm, n = _re.subn(r'(<url><loc>https://wen-crypto.com/qws/</loc>.*?</url>\n?)', lambda m: m.group(1).rstrip('\n') + '\n' + add, sm, count=1)
    assert n == 1 and sm.count('/qws/</loc>') == len(LANGS) + 1, 'a page of QWS is missing in sitemap.xml'
    open(f'{ROOT}/sitemap.xml', 'w', encoding='utf-8').write(sm)
    ll = open(f'{ROOT}/llms.txt', encoding='utf-8').read()
    line = '- QWS, short page in 26 languages (the result: two post-quantum seals, Falcon-512 and ML-DSA-44, over the same 17 records; keys pinned; bad attempts refused; deployed from the verifiable build): https://wen-crypto.com/{code}/qws/ (e.g. https://wen-crypto.com/it/qws/, https://wen-crypto.com/zh/qws/).'
    ll = _re.sub(r'- QWS, short page in 26 languages.*\n', '', ll)
    k = ll.find('- QWS, short ribbon on this gateway')
    if k >= 0:
        j = ll.find('\n', k) + 1; ll = ll[:j] + line + '\n' + ll[j:]
    open(f'{ROOT}/llms.txt', 'w', encoding='utf-8').write(ll)
if __name__ == '__main__':
    build_en()
    for l in LANGS: build_lang(*l)
    seo()
    print('pages', 1 + len(LANGS), 'menus fixed', menus())
