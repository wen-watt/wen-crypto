#!/usr/bin/env python3
"""AI-POLICY.md of wen-crypto.com, made from the original on the Wen Almanac.

  python3 tools/meta/policy.py PATH/TO/wen-watt.github.io/AI-POLICY.md     writes AI-POLICY.md
  python3 tools/meta/policy.py --check URL-OR-PATH                          ends with 1 if the copy is behind

The copy says first where the original is; relative links of the original become links to the Almanac.
On December 21, 2026 a copy was put here by hand, and two days later it missed four sections of the original.
"""
import os, re, sys, time, urllib.error, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
ALM = 'https://wen-watt.github.io/'
HEAD = ('> This is a copy for the gateway wen-crypto.com. The original is ' + ALM + 'AI-POLICY.md '
        '(in git: https://github.com/wen-watt/wen-watt.github.io/blob/main/AI-POLICY.md). If the two differ, the original holds.\n\n')


def copy(text):
    text = re.sub(r'\]\((?!https?://|#|mailto:)([^)]+)\)', lambda m: f']({ALM}{m[1].lstrip("./")})', text)
    first, rest = text.split('\n', 1)
    return first + '\n\n' + HEAD + rest.lstrip('\n')


def read(src):
    if src.startswith('http'):
        # a busy server is not a changed policy: try again, and say plainly if the original could not be read
        for wait in (0, 10, 30, 60):
            time.sleep(wait)
            try:
                with urllib.request.urlopen(src, timeout=30) as r:
                    return r.read().decode('utf-8')
            except (urllib.error.URLError, TimeoutError) as e:
                last = e
        print(f'the original could not be read ({last}); nothing was compared')
        sys.exit(2)
    return open(src, encoding='utf-8').read()


if __name__ == '__main__':
    check = '--check' in sys.argv
    src = [a for a in sys.argv[1:] if a != '--check'][0]
    new, out = copy(read(src)), os.path.join(ROOT, 'AI-POLICY.md')
    old = open(out, encoding='utf-8').read() if os.path.exists(out) else ''
    if check:
        print('AI-POLICY.md is the same as the original' if old == new else 'AI-POLICY.md is behind the original: run tools/meta/policy.py')
        sys.exit(0 if old == new else 1)
    if new != old:
        open(out, 'w', encoding='utf-8').write(new)
    print('AI-POLICY.md', 'written' if new != old else 'unchanged')
