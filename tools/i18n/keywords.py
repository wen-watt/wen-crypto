#!/usr/bin/env python3
"""Keywords of every page by the rule book of the main site (tools/meta/README.md there):
the common words first, then the words of the section, then the words of the page. No prices, no repeats.
Run last, after build.py and qws_i18n.py. A second run changes nothing."""
import html, os, re, subprocess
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
    if t != s: open(f, 'w', encoding='utf8').write(t); n += 1
print(n, 'pages')
