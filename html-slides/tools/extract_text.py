#!/usr/bin/env python3
"""Extract the readable text of a source deck (HTML or PDF) scene by scene, without embedded images.

  uv run -q --no-project python -I extract_text.py <source.html> <out.txt>
  uv run -q --no-project --with pypdf python extract_text.py <source.pdf> <out.txt>

Large HTML decks are mostly base64 images; this shows only the content. Use it to read a
source completely before building, and as input to compare_text.py.
"""
import html, re, sys

def from_html(p):
    s = open(p, encoding='utf8', errors='replace').read()
    s = re.sub(r'data:[a-z/+;0-9-]+base64,[A-Za-z0-9+/=]+', 'DATAURI', s)
    b = s[s.index('<body'):] if '<body' in s else s
    b = re.sub(r'<script[^>]*>.*?</script>|<style[^>]*>.*?</style>', '', b, flags=re.S)
    b = re.sub(r'<svg.*?</svg>', '[SVG]', b, flags=re.S)
    b = re.sub(r'<section', '\n\n=====<section', b)
    b = re.sub(r'</(tr|div|p|h1|h2|h3|li|section|dt|dd)>', '\n', b)
    b = re.sub(r'</(td|th|span|b)>', ' | ', b)
    b = re.sub(r'<(?!section)[^>]+>', '', b)
    return html.unescape(re.sub(r'\n\s*\n+', '\n', b))

def from_pdf(p):
    from pypdf import PdfReader
    return ''.join(f'\n\n##### PAGE {i+1}\n' + (pg.extract_text() or '') for i, pg in enumerate(PdfReader(p).pages))

if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    t = from_pdf(sys.argv[1]) if sys.argv[1].lower().endswith('.pdf') else from_html(sys.argv[1])
    open(sys.argv[2], 'w', encoding='utf8').write(t); print(len(t), 'chars ->', sys.argv[2])
