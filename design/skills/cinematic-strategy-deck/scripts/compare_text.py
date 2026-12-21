#!/usr/bin/env python3
"""يقارن كل كلمة ورقم بين ملفين نصيين (مصدر ↔ عرض، أو نسخة عربية ↔ نسخة أخرى).

  compare_text.py <a> <b>

يطبع ما في (a) وليس في (b) والعكس. استخدمه بعد البناء للتأكد أنك لم تضف ولم تحذف شيئًا،
وقبل أي "توحيد" بين نسختين لترى الاختلاف الحقيقي بدل التخمين.
الأرقام هي الأهم: اختلاف رقم واحد قد يغيّر استنتاج العرض كله.
"""
import re, sys
tok = lambda s: set(re.findall(r'[؀-ۿ]+|[A-Za-z]{2,}[\w-]*|[#~≥≈]?\d[\d,.]*\d[%+×]?|\d[%+×]?', re.sub(r'<[^>]+>', ' ', s)))
if len(sys.argv) != 3: sys.exit(__doc__)
A, B = (tok(open(p, encoding='utf8', errors='replace').read()) for p in sys.argv[1:])
num = lambda t: bool(re.match(r'[#~≥≈]?\d', t))
for title, d in (('في الأول وليس في الثاني', A - B), ('في الثاني وليس في الأول', B - A)):
    print(f'\n== {title} ==')
    print('أرقام:', sorted(t for t in d if num(t)))
    print('كلمات:', sorted(t for t in d if not num(t)))
