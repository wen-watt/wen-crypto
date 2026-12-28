#!/usr/bin/env python3
"""Keywords of every page by the rule book of the main site (tools/meta/README.md there):
the common words first, then the words of the section, then the words of the page. No prices, no repeats.
Run last, after build.py and qws_i18n.py. A second run changes nothing."""
import html, json, os, re, subprocess
CORE = ['WEN', 'Wen coin', 'crypto', 'Solana']
SECTION = {'qws/': ['quantum computing', 'post-quantum cryptography', 'Falcon-512', 'ML-DSA-44', 'Quantum Wen Save'], 'token-2022-wns-solana-wen': ['Token-2022', 'SPL Token', 'WNS standard', 'crypto coins'],
           'about-wen-token': ['Wen token', 'crypto coins', 'Jupiter'], 'about/': ['crypto history', 'Jupiter', 'timeline'], 'wen-coin-video': ['Wen pictures', 'Wen video', 'meme'], 'links-wen-cat': ['sources', 'crypto safety']}
BAD = re.compile(r'price|forecast|prediction|encryption|100x', re.I)
RX = (re.compile(r'(<meta name="keywords" content=")([^"]*)(")'), re.compile(r'(<meta content=")([^"]*)(" name="keywords")'))
MAIN, HOME, TITLES = 'https://wen-watt.github.io/', '../wen-watt.github.io', {}
if os.path.isdir(HOME):  # titles of the main site, when its repository lies next to this one
    for f in subprocess.check_output(['git', '-C', HOME, 'ls-files', '*.html'], text=True).split():
        if os.path.exists(f'{HOME}/{f}'):
            m = re.search(r'<title>([^<]*)</title>', open(f'{HOME}/{f}', encoding='utf8', errors='replace').read(20000))
            if m: TITLES[f] = html.unescape(m[1])
# the footer of every page leads to the rights of QWS, in the language of the page
QT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'qws'); LANG = {**{k: v['RF'] for k, v in json.load(open(f'{QT}/tr.json', encoding='utf8')).items()}, 'en': json.load(open(f'{QT}/en.json', encoding='utf8'))['RF']}
def rights(t, f):
    m = re.match(r'([a-z]{2}(?:-hant)?)/', f); lang = m[1] if m and m[1] in LANG else 'en'; i = t.find('<footer class="foot"')
    if i < 0: return t
    foot = re.sub(r'<a class="rights-one"[^>]*>.*?</a> ', '', t[i:], flags=re.S)
    link = f'<a class="rights-one" href="https://wen-crypto.com/{"" if lang == "en" else lang + "/"}qws/#qws-rights" title="{html.escape(LANG[lang])} · Quantum Wen Save (QWS) · WEN">&#9878; {html.escape(LANG[lang])} · QWS</a> '
    return t[:i] + re.sub(r'(<a href="[^"]*privacy[^"]*")', lambda k: link + k[1], foot, count=1)
n = 0
for f in subprocess.check_output(['git', '-c', 'core.quotepath=off', 'ls-files', '*.html'], text=True).split('\n'):
    if not f: continue
    s = t = open(f, encoding='utf8').read()
    path = re.sub(r'^[a-z]{2}(-hant)?/', '', f)
    sec = next((v for k, v in SECTION.items() if path.startswith(k)), ['cat memecoin', 'Wen Almanac'])
    for rx in RX:
        def r(m):
            out, seen = [], set()
            # the translated QWS pages reuse the head of another section, so their own words come from the section alone
            old = ['QWS', 'post-quantum Solana', 'devnet', 'nothing to trust, everything to check'.replace(',', '')] if path.startswith('qws/') else [i.strip() for i in html.unescape(m[2]).split(',')]
            for x in CORE + sec + old:
                if x and x.lower() not in seen and not BAD.search(x): seen.add(x.lower()); out.append(x)
            return m[1] + html.escape(', '.join(out[:14])) + m[3]
        t = rx.sub(r, t, count=1)
    if TITLES and re.search(r'<html[^>]*lang="en"', t):  # the links of the English pages name the place they lead to
        def a(m):
            if ' title=' in m[0]: return m[0]
            u = html.unescape(m[2]); u = u[len(MAIN):] if u.startswith(MAIN) else None
            if u is None: return m[0]
            u = re.sub(r'[?#].*', '', u); u += 'index.html' if u in ('',) or u.endswith('/') else ''
            return m[0][:-1] + f' title="Open in the Wen Almanac: {html.escape(TITLES[u])}">' if u in TITLES else m[0]
        t = re.sub(r'(<a\b[^>]*?href=")([^"]*)("[^>]*>)', a, t)
    t = rights(t, f)
    if not re.search(r'<meta name="robots"', t) and 'http-equiv="refresh"' not in t:  # the pictures of a page may be shown large in search
        t = t.replace('</title>', '</title>\n<meta name="robots" content="max-image-preview:large">', 1)
    if t != s: open(f, 'w', encoding='utf8').write(t); n += 1
print(n, 'pages')
