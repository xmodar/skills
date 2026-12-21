#!/usr/bin/env python3
"""يجهّز الأصول المضمّنة ويحدّث assets.json (الملف المرفق في assets/ جاهز ولا يحتاج شبكة).

  prepare_assets.py flags  <assets.json> sa sg gb ...      أعلام SVG حقيقية من حزمة flag-icons (تحتاج npm وشبكة)
  prepare_assets.py fonts  <assets.json>                    خط IBM Plex Sans Arabic مضمّنًا (تحتاج شبكة)
  prepare_assets.py logo   <assets.json> <logo.png>         يحوّل نص الشعار الأسود إلى أبيض للخلفية الداكنة (يحتاج Pillow)
  prepare_assets.py land   <assets.json> <land.geojson> [N] نقاط اليابسة للكرة الأرضية (Natural Earth ne_110m_land)
"""
import base64, io, json, math, os, re, subprocess, sys, tempfile, urllib.request

def load(p): return json.load(open(p, encoding='utf8')) if os.path.exists(p) else {}
def save(p, A): json.dump(A, open(p, 'w', encoding='utf8'))

def flags(p, codes):
    A = load(p); d = tempfile.mkdtemp()
    subprocess.run(['npm', 'pack', 'flag-icons@7.2.3', '--silent'], cwd=d, check=True)
    subprocess.run(['tar', 'xzf', 'flag-icons-7.2.3.tgz'], cwd=d, check=True)
    have = set(re.findall(r'\.fl\.([a-z]{2})\{', A.get('FLAGCSS', '')))
    css = A.get('FLAGCSS', '')
    for c in codes:
        if c in have: continue
        b = base64.b64encode(open(f'{d}/package/flags/4x3/{c}.svg', 'rb').read()).decode()
        css += f'.fl.{c}{{background-image:url(data:image/svg+xml;base64,{b})}}\n'
    A['FLAGCSS'] = css; save(p, A); print('flags:', sorted(have | set(codes)))

def fonts(p):
    A = load(p)
    ua = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'}
    get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=ua), timeout=30).read()
    css = get('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@300;400;500;600;700&display=swap').decode()
    out = ''
    for name, b in re.findall(r'/\* ([a-z-]+) \*/\s*(@font-face \{.*?\})', css, flags=re.S):
        if name not in ('arabic', 'latin'): continue
        url = re.search(r'url\((https://[^)]+)\)', b).group(1)
        out += re.sub(r'\s+', ' ', b.replace(url, 'data:font/woff2;base64,' + base64.b64encode(get(url)).decode())) + '\n'
    A['FONTCSS'] = out; save(p, A); print('fonts KB:', len(out) // 1024)

def logo(p, png):
    from PIL import Image
    A = load(p); im = Image.open(png).convert('RGBA'); px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a and max(r, g, b) - min(r, g, b) < 28:      # بكسل محايد: نص أسود أو خلفية بيضاء
                px[x, y] = (238, 243, 250, int(a * (255 - (r + g + b) / 3) / 255))
    bio = io.BytesIO(); im.save(bio, 'PNG', optimize=True)
    A['LOGO'] = 'data:image/png;base64,' + base64.b64encode(bio.getvalue()).decode(); save(p, A); print('logo ok')

def land(p, geo, n=5200):
    A = load(p); g = json.load(open(geo)); polys = []
    for f in g['features']:
        ge = f['geometry']; cs = ge['coordinates'] if ge['type'] == 'MultiPolygon' else [ge['coordinates']]
        for poly in cs:
            r = poly[0]; xs = [q[0] for q in r]; ys = [q[1] for q in r]
            polys.append((min(xs), max(xs), min(ys), max(ys), r))
    def inside(lon, lat):
        for x0, x1, y0, y1, r in polys:
            if lon < x0 or lon > x1 or lat < y0 or lat > y1: continue
            c = False; j = len(r) - 1
            for i in range(len(r)):
                xi, yi, xj, yj = r[i][0], r[i][1], r[j][0], r[j][1]
                if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi) + xi: c = not c
                j = i
            if c: return True
        return False
    out = []
    for i in range(n):                                    # نقاط فيبوناتشي على الكرة، تُبقى الواقعة على اليابسة
        y = 1 - 2 * (i + .5) / n; lat = math.degrees(math.asin(y)); lon = (math.degrees(i * 2.39996323) + 180) % 360 - 180
        if lat > -58 and inside(lon, lat): out += [round(lat, 1), round(lon, 1)]
    A['LAND'] = json.dumps(out, separators=(',', ':')); save(p, A); print('land points:', len(out) // 2)

if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2: sys.exit(__doc__)
    if a[0] == 'flags': flags(a[1], a[2:])
    elif a[0] == 'fonts': fonts(a[1])
    elif a[0] == 'logo': logo(a[1], a[2])
    elif a[0] == 'land': land(a[1], a[2], int(a[3]) if len(a) > 3 else 5200)
    else: sys.exit(__doc__)
