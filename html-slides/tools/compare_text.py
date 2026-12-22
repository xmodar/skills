#!/usr/bin/env python3
"""Compare every word and number between two text files (source vs deck, or two versions).

  uv run -q --no-project python compare_text.py <a.txt> <b.txt>

Prints what is in A but not in B and the reverse, numbers first. Run it after a build to show
that nothing was added or dropped, and before "aligning" two versions to see the real difference.
One changed number can change a deck's conclusion.
"""
import re, sys
tok = lambda s: set(re.findall(r'[؀-ۿ]+|[A-Za-z]{2,}[\w-]*|[#~≥≈]?\d[\d,.]*\d[%+×]?|\d[%+×]?', re.sub(r'<[^>]+>', ' ', s)))
if len(sys.argv) != 3: sys.exit(__doc__)
A, B = (tok(open(p, encoding='utf8', errors='replace').read()) for p in sys.argv[1:])
num = lambda t: bool(re.match(r'[#~≥≈]?\d', t))
for title, d in (('in A, not in B', A - B), ('in B, not in A', B - A)):
    print(f'\n== {title} ==')
    print('numbers:', sorted(t for t in d if num(t)))
    print('words:', sorted(t for t in d if not num(t)))
