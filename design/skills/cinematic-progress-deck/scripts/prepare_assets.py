#!/usr/bin/env python3
"""
Asset preparation for cinematic decks.

Subcommands:
  logo-dark  <in.svg> <out.b64.txt> [--from #7b868c --to #e6ecf5]
      Recolor the gray wordmark of a logo SVG so it reads on a dark background,
      and write it as a data URI (one line).
  image      <in.png|jpg> <out.b64.txt> [--width 1300] [--upscale] [--quality 88]
      Optional 2x super-resolution (FSRCNN, fast) for small images, keeps alpha,
      exports WebP data URI. Use --upscale only when the source is smaller than
      the display size.
  fa-css     <out.b64.txt>
      Download Font Awesome 6.5.2 from npm, inline the solid+regular woff2 fonts
      as data URIs (the published page cannot load cdnjs stylesheets), and write
      the CSS as base64 for the __FA__ placeholder.
  embed-html <in.html> <out.b64.txt> [--gzip]
      Prepare a page/site HTML for embedding: replaces the Font Awesome <link>
      with <style>/*FA*/</style> (filled at runtime) and base64-encodes it.
      --gzip compresses first (decode in the page with DecompressionStream).
"""
import argparse, base64, gzip, io, os, re, subprocess, sys, tarfile, tempfile, urllib.request

def data_uri(mime, raw): return f"data:{mime};base64,{base64.b64encode(raw).decode()}"

def logo_dark(a):
    svg = open(a.inp, encoding="utf-8").read().replace(a.src, a.dst)
    open(a.out, "w").write(data_uri("image/svg+xml", svg.encode()))
    print("ok", a.out)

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
            arr = np.array(im); rgb = cv2.cvtColor(arr[:, :, :3], cv2.COLOR_RGB2BGR)
            up = cv2.cvtColor(sr.upsample(rgb), cv2.COLOR_BGR2RGB)
            al = Image.fromarray(arr[:, :, 3]).resize((up.shape[1], up.shape[0]), Image.LANCZOS)
            im = Image.fromarray(up).convert("RGBA"); im.putalpha(al)
            im = im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=50, threshold=2))
        except Exception as e:
            print("upscale skipped:", e, "(pip install opencv-contrib-python-headless --break-system-packages)")
    if a.width and im.width > a.width:
        im = im.resize((a.width, round(im.height * a.width / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "WEBP", quality=a.quality, method=6)
    open(a.out, "w").write(data_uri("image/webp", b.getvalue()))
    print("ok", a.out, im.size, len(b.getvalue()) // 1024, "KB")

def fa_css(a):
    tmp = tempfile.mkdtemp()
    subprocess.run(["npm", "pack", "@fortawesome/fontawesome-free@6.5.2"], cwd=tmp, check=True, capture_output=True)
    tgz = [f for f in os.listdir(tmp) if f.endswith(".tgz")][0]
    tarfile.open(os.path.join(tmp, tgz)).extractall(tmp)
    pkg = os.path.join(tmp, "package")
    css = open(os.path.join(pkg, "css/all.min.css")).read()
    def rep(m):
        f = m.group(1)
        if not f.endswith(".woff2"): return m.group(0)
        return "url(" + data_uri("font/woff2", open(os.path.join(pkg, "webfonts", os.path.basename(f)), "rb").read()) + ")"
    css = re.sub(r"url\(\.\./webfonts/([^)]+)\)", rep, css)
    css = re.sub(r',url\(\.\./webfonts/[^)]+\.ttf\) format\("truetype"\)', "", css)
    css = re.sub(r'@font-face\{font-family:"Font Awesome 6 Brands"[^}]*\}', "", css)
    css = re.sub(r'@font-face\{font-family:"FontAwesome"[^}]*\}', "", css)
    open(a.out, "w").write(base64.b64encode(css.encode()).decode()); print("ok", a.out, len(css) // 1024, "KB (written as base64 for the __FA__ placeholder)")

def embed_html(a):
    s = open(a.inp, encoding="utf-8").read()
    s = re.sub(r"<link[^>]*font-awesome[^>]*>", "<style>/*FA*/</style>", s)
    raw = s.encode("utf-8")
    if a.gzip: raw = gzip.compress(raw, 9)
    open(a.out, "w").write(base64.b64encode(raw).decode())
    print("ok", a.out, round(os.path.getsize(a.out) / 1e6, 2), "MB")

p = argparse.ArgumentParser(); sp = p.add_subparsers(dest="cmd", required=True)
x = sp.add_parser("logo-dark"); x.add_argument("inp"); x.add_argument("out"); x.add_argument("--from", dest="src", default="#7b868c"); x.add_argument("--to", dest="dst", default="#e6ecf5"); x.set_defaults(f=logo_dark)
x = sp.add_parser("image"); x.add_argument("inp"); x.add_argument("out"); x.add_argument("--width", type=int, default=1300); x.add_argument("--upscale", action="store_true"); x.add_argument("--quality", type=int, default=88); x.set_defaults(f=image)
x = sp.add_parser("fa-css"); x.add_argument("out"); x.set_defaults(f=fa_css)
x = sp.add_parser("embed-html"); x.add_argument("inp"); x.add_argument("out"); x.add_argument("--gzip", action="store_true"); x.set_defaults(f=embed_html)
a = p.parse_args(); a.f(a)
