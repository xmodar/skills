# -*- coding: utf-8 -*-
"""Proposals deck example: cover (title + date only), one slide with the options as separate
tables side by side, closing. No speaker notes. All content is fictional; replace it with the
user's source text verbatim. Your own entity's addition is a highlighted row inside every option.
Run: python3 example_proposals_deck.py out.pptx"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from sdaia_pro import *  # noqa

PREP = {"chip": "التهيئة", "sub": "الأسبوع 1", "color": NAVY, "items": [
    ("head", "لقاء تعريفي مع الجهات المشاركة: ", "يعقد عن بعد بحضور ممثلي الجهات المشاركة، للتعريف بأهداف البرنامج التجريبي ومحتواه ومدته، والاتفاق على آلية ترشيح المتدربين وقنوات التواصل.")]}
SUST = {"chip": "المتابعة", "sub": "من الأسبوع 6", "color": NAVY, "items": [
    ("label", "قياس الأثر وتوسيع البرنامج", NAVY),
    ("bullet", "جمع آراء المتدربين ومشرفيهم بعد شهر من انتهاء البرنامج، وقياس تطبيق ما تعلّموه في أعمالهم اليومية."),
    ("bullet", "رفع تقرير بالنتائج والتوصيات، ليُبنى عليه قرار تعميم البرنامج على بقية الجهات.")]}
OURS = {"chip": ["إضافة", "الجهة"], "highlight": True, "items": [
    ("thead", "جلسة تطبيقية مقدّمة من [اسم الجهة]"),
    ("kv", "المكان: ", "قاعة التدريب الرئيسية"),
    ("kv", "المستهدفون: ", "المتدربون المرشحون من الجهات المشاركة"),
    ("kv", "الهدف: ", "تطبيق ما تعلّمه المتدربون على حالة عملية من بيئة عملهم")]}
L1 = {"chip": "الإطلاق", "sub": "الأسبوع 2", "color": GREEN, "items": [
    ("head", "إطلاق رقمي: ", "فتح التسجيل على منصة التعلم الإلكتروني، مع رسالة تعريفية تُرسل إلى الجهات المشاركة، وتصاميم قصيرة تشرح مسارات البرنامج وطريقة التسجيل.")]}
L2 = {"chip": "الإطلاق", "sub": "الأسبوع 2", "color": GREEN, "items": [
    ("head", "لقاء إطلاق حضوري: ", "انطلاق البرنامج بلقاء في مقر الجهة المنظمة بحضور ممثلي الجهات المشاركة، يُعرض فيه مسار البرنامج ويبدأ بعده التسجيل."),
    ("label", "التحديات:", RED),
    ("rbullet", "يتطلب تنسيق مواعيد ممثلي الجهات المشاركة في يوم واحد."),
    ("rbullet", "تكلفة أعلى من الإطلاق الرقمي بسبب القاعة والتجهيزات."),
    ("rbullet", "قد يتأخر فتح التسجيل إن تأجل موعد اللقاء.")]}

d = Deck()
d.cover("مقترحات إطلاق برنامج تدريبي تجريبي", date="يناير 2027م")
s = d.content("مقترحان لإطلاق البرنامج التدريبي التجريبي")
size = option_tables(s, [
    {"name": "المقترح الأول", "badge": None, "rows": [PREP, L1, SUST, OURS]},
    {"name": "المقترح الثاني", "badge": "المقترح المرشح من [اسم الجهة]", "rows": [PREP, L2, SUST, OURS]},
])
print("text size", size)
d.closing()
d.save(sys.argv[1] if len(sys.argv) > 1 else "proposals.pptx", validate=False)
