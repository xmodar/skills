#!/usr/bin/env node
// يستخرج النص المرئي للعرض من b.js دون متصفح، للمقارنة مع نص المصدر.
//   node deck_text.js <work/b.js> <out.txt>
// يشغّل b.js في سياق معزول (لا يحتاج DOM)، ويجمع قوالب المشاهد، ثم يحذف الوسوم
// مع الإبقاء على مسافة بين العناصر حتى لا تلتصق الأرقام ("39" + "%" لا تصير "39 %").
const fs = require('fs'), vm = require('vm');
const [src, out] = process.argv.slice(2);
if (!src || !out) { console.error('usage: node deck_text.js work/b.js out.txt'); process.exit(1); }
const ctx = { console };
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(src, 'utf8') + '\n;globalThis.__SC = SC;', ctx);
const html = ctx.__SC.join('\n');
const text = html
  .replace(/<svg[\s\S]*?<\/svg>/g, ' ')
  .replace(/<(br|\/div|\/p|\/h\d|\/li|\/section|\/span|\/b|\/small|\/em|\/i)\b[^>]*>/g, m => /section|div|p>|h\d|li/.test(m) ? '\n' : ' ')
  .replace(/<[^>]+>/g, '')
  .replace(/&nbsp;/g, ' ').replace(/[ \t]+/g, ' ').replace(/\n\s*\n+/g, '\n');
fs.writeFileSync(out, text);
console.log(text.length, 'chars ->', out);
