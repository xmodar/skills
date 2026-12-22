# -*- coding: utf-8 -*-
"""يعيد توليد references/icons.md و icons_catalog.png و images.md من مجلد الأصول."""
import glob
import os
from pathlib import Path

from PIL import Image, ImageDraw

K = Path(__file__).resolve().parent.parent
os.chdir(K)

AR = {'cloud_transfer': 'نقل سحابي', 'handshake': 'شراكة/تعاون', 'network_computers': 'شبكة أجهزة',
      'roadmap': 'مسار/خارطة طريق', 'send': 'إرسال/إطلاق', 'hierarchy': 'هيكل/توزيع', 'video': 'فيديو',
      'user_exchange': 'تسليم/تبادل بين مستخدمين', 'search': 'بحث/تدقيق', 'email_chat': 'مراسلات',
      'approval': 'اعتماد/إنجاز', 'announcement': 'إعلان/توعية/إعلام', 'book': 'كتاب/دليل', 'id_card': 'بطاقة هوية',
      'web_click': 'موقع إلكتروني', 'wrench': 'صيانة', 'eye': 'متابعة/رقابة', 'global_chat': 'تواصل دولي',
      'location': 'موقع', 'email': 'بريد', 'signpost': 'قرار/اتجاه', 'checklist_cloud': 'قائمة مهام',
      'dashboard': 'لوحة مؤشرات/أداء', 'process_structure': 'منهجية/هيكل عمليات', 'key_access': 'صلاحيات وصول',
      'apps': 'تطبيقات/منصات', 'care_shield': 'حماية/امتثال', 'chip_security': 'أمن تقني',
      'ai_brain_gear': 'ذكاء اصطناعي تطبيقي', 'access_governance': 'حوكمة الصلاحيات', 'review_bug': 'مراجعة/فحص الجودة',
      'secure_folder': 'حماية الملفات والبيانات', 'personal_data': 'البيانات الشخصية', 'shield_touch': 'حماية',
      'tools': 'أدوات', 'alert_laptop': 'تنبيه/مشكلة تقنية', 'laptop_settings': 'إعدادات النظام',
      'cloud_shield': 'أمن سحابي', 'global_shield': 'أمن سيبراني', 'idea': 'فكرة/ابتكار', 'ai_brain': 'ذكاء اصطناعي',
      'vision': 'رؤية/تزييف عميق', 'firewall': 'جدار حماية', 'bell': 'تنبيه', 'microphone': 'بودكاست/صوت',
      'globe': 'عالمي/محتوى', 'video_camera': 'تصوير', 'lock': 'قفل/سرية', 'rocket': 'إطلاق/انطلاقة',
      'folder': 'ملفات', 'briefcase': 'أعمال/وظيفة', 'calculator': 'ميزانية/حساب', 'settings': 'إعدادات/تشغيل',
      'support_call': 'دعم هاتفي', 'search_chat': 'استفسارات', 'elearning_video': 'تعلم ذاتي/فيديو تعليمي',
      'cloud_database': 'قاعدة بيانات', 'download': 'تنزيل', 'skills_head': 'مهارات/كفاءات',
      'server_lock': 'خوادم آمنة', 'development': 'تطوير', 'network': 'شبكة', 'cloud_server': 'خوادم سحابية',
      'cloud_search': 'بحث سحابي', 'analytics_cloud': 'تحليلات', 'upload': 'رفع/إضافة على المنصة',
      'support_agent': 'دعم فني', 'growth_network': 'نمو/مؤشرات', 'workflow': 'سير عمل', 'achievement': 'إنجاز/نمو',
      'timeline': 'جدول زمني/خطة', 'graduation': 'تعليم/تخرج', 'code': 'برمجة', 'add_user': 'تسجيل/مستخدم جديد',
      'kanban': 'مشاريع/لوحة مهام', 'page_layout': 'تصميم صفحة/قالب', 'goal_mindset': 'هدف/توجه',
      'calendar': 'تقويم/موعد', 'servers': 'خوادم', 'stopwatch': 'وقت/مهلة', 'pin': 'تثبيت', 'strategy': 'استراتيجية',
      'laptop_ai': 'منصة رقمية', 'update': 'تحديث', 'expertise': 'خبرة', 'controls': 'ضبط/تحكم',
      'documents': 'وثائق/تصنيف', 'automation': 'أتمتة', 'modules': 'وحدات/مكونات', 'ai_circuit': 'تقنيات متقدمة/حوسبة',
      'global_refresh': 'تحديث عالمي', 'share': 'مشاركة', 'integration_network': 'شبكة تكامل', 'satisfaction': 'رضا',
      'target': 'هدف/مستهدف', 'chat': 'حوار', 'integration': 'تكامل/دمج', 'global_network': 'شبكة عالمية',
      'profile': 'ملف شخصي', 'risk': 'مخاطر/عائق', 'history': 'سجل/تاريخ', 'growth': 'استثمار/نمو',
      'nodes': 'ترابط', 'elearning': 'تعليم إلكتروني'}

IMGS = {'tech_data_security': 'أمن البيانات (رسم تقني كحلي)', 'tech_learning_journey': 'رحلة التعلم والمحتوى الرقمي',
        'tech_process_flow': 'تدفق العمليات والحوكمة', 'tech_laptop_ai': 'منصة رقمية وذكاء اصطناعي',
        'tech_circuit': 'دوائر إلكترونية على أسود', 'platform_isometric': 'منصة ثلاثية الأبعاد على أسود',
        'people_ai_tablets': 'موظفان بأجهزة لوحية (خلفية بيضاء)', 'training_room': 'قاعة تدريب حضوري',
        'training_session': 'جلسة تدريبية', 'conference_stage': 'منصة مؤتمر',
        'conference_audience': 'جمهور مؤتمر', 'exhibition_hall': 'معرض وزوار', 'audience_dark': 'قاعة مظلمة بجمهور'}

names = sorted(os.path.basename(f)[:-4] for f in glob.glob('assets/icons/*.png') if '__' not in f)
md = ['# مكتبة الأيقونات', '',
      f'{len(names)} أيقونة من مكتبة القالب الموحد (الشريحة 67)، بالكحلي والأخضر. لكل أيقونة ثلاث نسخ:',
      '`name` للخلفيات الفاتحة، و`name__white` للكحلي، و`name__faint` الرمادية للعناصر غير النشطة.',
      'لرؤيتها افتح `icons_catalog.png`.', '', '| الاسم | المعنى |', '|---|---|']
md += [f'| `{n}` | {AR.get(n, "")} |' for n in names]
Path('references/icons.md').write_text('\n'.join(md), encoding='utf-8')

cols, cw, ch = 10, 150, 130
sheet = Image.new('RGB', (cols * cw, ((len(names) + cols - 1) // cols) * ch), (242, 242, 242))
d = ImageDraw.Draw(sheet)
for i, n in enumerate(names):
    ic = Image.open(f'assets/icons/{n}.png').convert('RGBA')
    ic.thumbnail((80, 80))
    x, y = (i % cols) * cw, (i // cols) * ch
    sheet.paste(ic, (x + 35, y + 8), ic)
    d.text((x + 6, y + 100), n[:22], fill=(32, 43, 93))
sheet.save('references/icons_catalog.png')

md = ['# مكتبة الصور', '', 'صور مرفقة مع المهارة. استخدمها بالاسم في `image()` و`hero()` و`image_split()`،',
      'أو مرّر مسار أي صورة يعطيها المستخدم.', '', '| الاسم | المحتوى |', '|---|---|']
md += [f'| `{k}` | {v} |' for k, v in IMGS.items()]
Path('references/images.md').write_text('\n'.join(md), encoding='utf-8')
print(len(names), [n for n in names if n not in AR])
