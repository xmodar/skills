#!/usr/bin/env python3
"""يجمع القالب (shell.html + a.css + b.js + c.js) مع الأصول المضمّنة في ملف HTML واحد.

الاستخدام:
  python3 build_deck.py <مجلد المصدر> <ملف الأصول assets.json> <ملف الناتج.html> [--force]

يرفض الكتابة فوق ملف موجود لم تبنه هذه المهارة إلا مع --force، حتى لا يُستبدل
ملف للمستخدم بالاسم نفسه دون قصد.
"""
import json, os, sys

MARK = '<!-- built-by: cinematic-strategy-deck -->'

def main():
    a = [x for x in sys.argv[1:] if x != '--force']
    force = '--force' in sys.argv
    if len(a) != 3:
        sys.exit(__doc__)
    src, assets, out = a
    A = json.load(open(assets, encoding='utf8'))
    r = lambda f: open(os.path.join(src, f), encoding='utf8').read()
    h = r('shell.html')
    for k, v in [('/*FONTCSS*/', A['FONTCSS']), ('/*CSS*/', r('a.css')), ('/*FLAGCSS*/', A['FLAGCSS']),
                 ('/*LOGO*/', A['LOGO']), ('/*LAND*/', A.get('LAND', '[]')),
                 ('/*JSB*/', r('b.js')), ('/*JSC*/', r('c.js'))]:
        h = h.replace(k, v)
    h = h.replace('<head>', '<head>\n' + MARK, 1)
    if os.path.exists(out) and not force:
        head = open(out, encoding='utf8', errors='replace').read(600)
        if MARK not in head:
            sys.exit(f'رفض: {out} موجود ولم تبنه هذه المهارة. اختر اسمًا آخر أو أكّد مع المستخدم ثم استخدم --force.')
    open(out, 'w', encoding='utf8').write(h)
    print(out, f'{len(h.encode())/1024:.0f} KB')

if __name__ == '__main__':
    main()
