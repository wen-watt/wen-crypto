# Static translations of wen-crypto.com

`units_ph.json`: English units (links as <aN> placeholders, restored from `ph_attrs.json`). `tr/<lang>.txt`: one `key|translation` per line. `python3 build.py` (paths at top) rebuilds `/<lang>/` pages, hreflang and the language switcher. Translated by the Wen community with AI help; English is the reference.

## SEO files

After `build.py`, run `seo.py`: it regenerates `sitemap.xml` (every section URL with xhtml:link hreflang alternates for all languages and x-default), `llms.txt` (sections and languages map) and `robots.txt`.

## Wen Loop (machine language)

Run order: `build.py` → `machine.py` → `seo.py`. `build.py` reads its translation units from a working folder of the session of November 2026 (`/home/claude/work/wc-i18n`), which is gone: run it only with that folder back. `seo.py` keeps the section of `llms.txt` "AI policy and the QWS result" and the AI policy line of `robots.txt` (since December 24, 2026); its sitemap must keep the 26 pages of `/xx/qws/`, which `qws_i18n.py` adds, so run `qws_i18n.py` after it. `machine.py` writes `/ai/` (index.html, index.json and six section records linked in a ring, each with its own sha256).

## QWS short page (26 languages)

`qws_i18n.py` builds `/qws/` (adds the dated update block to the English page) and `/<lang>/qws/` from `qws/en.json` and `qws/tr.json`, reusing each language's header and footer, adds the QWS item to the menus of the translated pages, and adds the pages to `sitemap.xml` and `llms.txt`. Run it after `build.py` and `seo.py`. Change a string in `en.json`, then the same key in every language of `tr.json`.

`keywords.py` runs last: it writes the keywords of every page by the rule book of the main site and names the target in the links of the English pages. A second run changes nothing. It also puts the link to the rights of QWS (`RF` in the strings) into the footer of every page, in the language of the page.
