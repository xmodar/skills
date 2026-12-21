#!/usr/bin/env python3
"""يستخرج نص المصدر (HTML أو PDF) إلى ملف نصي مقروء، مع حذف الصور المضمّنة.

  extract_text.py <source.html|source.pdf> <out.txt>

الملفات الكبيرة (مئات الكيلوبايت) معظمها صور base64؛ هذا السكربت يُظهر المحتوى الفعلي فقط.
PDF يحتاج pypdf (pip install pypdf)، ويُشغَّل بلا -I ليجد الحزمة. لملفات HTML استخدم python3 -I.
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
