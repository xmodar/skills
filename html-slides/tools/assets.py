#!/usr/bin/env python3
"""Prepare assets to embed in a single-file HTML deck (fonts, logos, images, flags, pages).

Every command writes its result to OUT. If OUT is a .json file (the strategy deck's
assets.json), the result is stored under the command's key in that file and the rest of
the file is kept; otherwise OUT is a one-line text file for a __PLACEHOLDER__.

  logo-dark  <in.svg> <out> [--from #7b868c --to #e6ecf5]   recolour an SVG wordmark for dark backgrounds (key LOGO)
  logo-png   <in.png> <out>                                  neutral pixels (black text, white box) -> light, colours kept (key LOGO)
  image      <in.png|jpg> <out> [--width 1300] [--upscale] [--quality 88]   WebP data URI; --upscale = 2x FSRCNN for small sources
  embed-html <in.html> <out> [--gzip]                        base64 of a page to show inside the deck (decode gzip with DecompressionStream)
  fa-css     <out>                                           Font Awesome 6.5.2 CSS with inlined fonts, as base64 (needs npm, network)
  flags      <assets.json> sa sg gb ...                      real SVG flags from flag-icons (needs npm, network; key FLAGCSS)
  fonts      <assets.json>                                   IBM Plex Sans Arabic inlined (needs network; key FONTCSS)
  land       <assets.json> <ne_110m_land.geojson> [N]        land points for the particle globe (key LAND)

Run: uv run -q --no-project [--with pillow] python assets.py <command> ...
"""
import argparse, base64, gzip, io, json, math, os, re, subprocess, sys, tarfile, tempfile, urllib.request


def data_uri(mime, raw):
    return f"data:{mime};base64,{base64.b64encode(raw).decode()}"


def write(out, key, value):
    if out.lower().endswith(".json"):
        a = json.load(open(out, encoding="utf8")) if os.path.exists(out) else {}
        a[key] = value
        json.dump(a, open(out, "w", encoding="utf8"))
        print(f"ok {out} [{key}] {len(value) // 1024} KB")
    else:
        open(out, "w", encoding="utf8").write(value)
        print(f"ok {out} {len(value) // 1024} KB")


def logo_dark(a):
    svg = open(a.inp, encoding="utf8").read().replace(a.src, a.dst)
    write(a.out, "LOGO", data_uri("image/svg+xml", svg.encode()))


def logo_png(a):
    from PIL import Image
    im = Image.open(a.inp).convert("RGBA"); px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, al = px[x, y]
            if al and max(r, g, b) - min(r, g, b) < 28:
                px[x, y] = (238, 243, 250, int(al * (255 - (r + g + b) / 3) / 255))
    bio = io.BytesIO(); im.save(bio, "PNG", optimize=True)
    write(a.out, "LOGO", data_uri("image/png", bio.getvalue()))


def image(a):
    from PIL import Image, ImageFilter
    im = Image.open(a.inp).convert("RGBA")
    if a.upscale:
        try:
            import cv2, numpy as np
            model = os.path.join(tempfile.gettempdir(), "FSRCNN_x2.pb")
            if not os.path.exists(model):
                urllib.request.urlretrieve("https://raw.githubusercontent.com/Saafke/FSRCNN_Tensorflow/master/models/FSRCNN_x2.pb", model)
            sr = cv2.dnn_superres.DnnSuperResImpl_create(); sr.readModel(model); sr.setModel("fsrcnn", 2)
            arr = np.array(im)
            up = cv2.cvtColor(sr.upsample(cv2.cvtColor(arr[:, :, :3], cv2.COLOR_RGB2BGR)), cv2.COLOR_BGR2RGB)
            alpha = Image.fromarray(arr[:, :, 3]).resize((up.shape[1], up.shape[0]), Image.LANCZOS)
            im = Image.fromarray(up).convert("RGBA"); im.putalpha(alpha)
            im = im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=50, threshold=2))
        except Exception as e:
            print("upscale skipped:", e, "(add --with opencv-contrib-python-headless)")
    if a.width and im.width > a.width:
        im = im.resize((a.width, round(im.height * a.width / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "WEBP", quality=a.quality, method=6)
    write(a.out, "IMAGE", data_uri("image/webp", b.getvalue()))


def embed_html(a):
    s = open(a.inp, encoding="utf8").read()
    s = re.sub(r"<link[^>]*font-awesome[^>]*>", "<style>/*FA*/</style>", s)
    raw = s.encode("utf8")
    if a.gzip:
        raw = gzip.compress(raw, 9)
    write(a.out, "PAGE", base64.b64encode(raw).decode())


def npm_pack(spec):
    d = tempfile.mkdtemp()
    subprocess.run(["npm", "pack", spec, "--silent"], cwd=d, check=True, capture_output=True, shell=os.name == "nt")
    tgz = next(f for f in os.listdir(d) if f.endswith(".tgz"))
    tarfile.open(os.path.join(d, tgz)).extractall(d)
    return os.path.join(d, "package")


def fa_css(a):
    pkg = npm_pack("@fortawesome/fontawesome-free@6.5.2")
    css = open(os.path.join(pkg, "css/all.min.css"), encoding="utf8").read()
    def rep(m):
        f = m.group(1)
        if not f.endswith(".woff2"):
            return m.group(0)
        return "url(" + data_uri("font/woff2", open(os.path.join(pkg, "webfonts", os.path.basename(f)), "rb").read()) + ")"
    css = re.sub(r"url\(\.\./webfonts/([^)]+)\)", rep, css)
    css = re.sub(r',url\(\.\./webfonts/[^)]+\.ttf\) format\("truetype"\)', "", css)
    css = re.sub(r'@font-face\{font-family:"(Font Awesome 6 Brands|FontAwesome)"[^}]*\}', "", css)
    write(a.out, "FA", base64.b64encode(css.encode()).decode())


def flags(a):
    A = json.load(open(a.out, encoding="utf8")) if os.path.exists(a.out) else {}
    css = A.get("FLAGCSS", ""); have = set(re.findall(r"\.fl\.([a-z]{2})\{", css))
    new = [c for c in a.codes if c not in have]
    if new:
        pkg = npm_pack("flag-icons@7.2.3")
        for c in new:
            b = base64.b64encode(open(f"{pkg}/flags/4x3/{c}.svg", "rb").read()).decode()
            css += f".fl.{c}{{background-image:url(data:image/svg+xml;base64,{b})}}\n"
    write(a.out, "FLAGCSS", css); print("flags:", sorted(have | set(a.codes)))


def fonts(a):
    ua = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"}
    get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=ua), timeout=30).read()
    css = get("https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@300;400;500;600;700&display=swap").decode()
    out = ""
    for name, b in re.findall(r"/\* ([a-z-]+) \*/\s*(@font-face \{.*?\})", css, flags=re.S):
        if name in ("arabic", "latin"):
            url = re.search(r"url\((https://[^)]+)\)", b).group(1)
            out += re.sub(r"\s+", " ", b.replace(url, "data:font/woff2;base64," + base64.b64encode(get(url)).decode())) + "\n"
    write(a.out, "FONTCSS", out)


def land(a):
    g = json.load(open(a.geo, encoding="utf8")); polys = []
    for f in g["features"]:
        ge = f["geometry"]; cs = ge["coordinates"] if ge["type"] == "MultiPolygon" else [ge["coordinates"]]
        for poly in cs:
            r = poly[0]; xs = [q[0] for q in r]; ys = [q[1] for q in r]
            polys.append((min(xs), max(xs), min(ys), max(ys), r))
    def inside(lon, lat):
        for x0, x1, y0, y1, r in polys:
            if x0 <= lon <= x1 and y0 <= lat <= y1:
                c = False; j = len(r) - 1
                for i in range(len(r)):
                    xi, yi, xj, yj = r[i][0], r[i][1], r[j][0], r[j][1]
                    if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi) + xi:
                        c = not c
                    j = i
                if c:
                    return True
        return False
    pts = []
    for i in range(a.n):  # Fibonacci points on the sphere, kept where they fall on land
        y = 1 - 2 * (i + .5) / a.n; lat = math.degrees(math.asin(y)); lon = (math.degrees(i * 2.39996323) + 180) % 360 - 180
        if lat > -58 and inside(lon, lat):
            pts += [round(lat, 1), round(lon, 1)]
    write(a.out, "LAND", json.dumps(pts, separators=(",", ":"))); print("land points:", len(pts) // 2)


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sp = p.add_subparsers(dest="cmd", required=True)
x = sp.add_parser("logo-dark"); x.add_argument("inp"); x.add_argument("out"); x.add_argument("--from", dest="src", default="#7b868c"); x.add_argument("--to", dest="dst", default="#e6ecf5"); x.set_defaults(f=logo_dark)
x = sp.add_parser("logo-png"); x.add_argument("inp"); x.add_argument("out"); x.set_defaults(f=logo_png)
x = sp.add_parser("image"); x.add_argument("inp"); x.add_argument("out"); x.add_argument("--width", type=int, default=1300); x.add_argument("--upscale", action="store_true"); x.add_argument("--quality", type=int, default=88); x.set_defaults(f=image)
x = sp.add_parser("embed-html"); x.add_argument("inp"); x.add_argument("out"); x.add_argument("--gzip", action="store_true"); x.set_defaults(f=embed_html)
x = sp.add_parser("fa-css"); x.add_argument("out"); x.set_defaults(f=fa_css)
x = sp.add_parser("flags"); x.add_argument("out"); x.add_argument("codes", nargs="+"); x.set_defaults(f=flags)
x = sp.add_parser("fonts"); x.add_argument("out"); x.set_defaults(f=fonts)
x = sp.add_parser("land"); x.add_argument("out"); x.add_argument("geo"); x.add_argument("n", type=int, nargs="?", default=5200); x.set_defaults(f=land)
a = p.parse_args(); a.f(a)
