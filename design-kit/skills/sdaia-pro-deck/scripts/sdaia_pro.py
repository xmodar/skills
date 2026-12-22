"""
sdaia_pro.py - professional components on top of sdaia_deck.py: icons, images, KPI cards,
status columns, Gantt, timeline, progress bars, comparison panels and image slides.

    import sys; sys.path.insert(0, "<skill-dir>/scripts")
    from sdaia_pro import *            # re-exports Deck, P, R, colours, CONTENT ...

    d = Deck()
    d.cover("العنوان", date="أكتوبر 2026م")
    agenda_icons(d, [("القسم الأول", "rocket"), ("القسم الثاني", "analytics_cloud")])
    s = d.content("عنوان الشريحة جملة كاملة")
    kpi_icons(s, [("graduation", "62", "دورة مضافة"), ...])
    d.closing(); d.save("deck.pptx")

All geometry in inches on the 13.333 x 7.5 in slide; flows run right to left.
Icon names: references/icons.md. Image names: references/images.md (or any file path).
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image
from pptx.oxml import parse_xml
from pptx.util import Emu

from sdaia_deck import (  # noqa: F401  (re-exported)
    BG, CONTENT, Deck, FAINT, GREEN, LAYOUT_AGENDA, LINE, MUTED, NAVY, NAVY_DEEP, NSDECL, ON_DARK,
    P, R, BR, SLIDE_H, SLIDE_W, TEAL, TEXT, TITLE_NAVY, WHITE, Slide, emu, line_height, measure,
    render, wrap,
)

SKILL_DIR = Path(__file__).resolve().parent.parent
ICONS = SKILL_DIR / "assets" / "icons"
IMAGES = SKILL_DIR / "assets" / "images"

GOLD = "F5A623"
LAV = "94A0DA"
RED = "C0392B"
LABEL = "37373A"
TRACK = "E6E8F0"
BORDER = "D0D0D0"

L, RT, TOP, BOTTOM = CONTENT["left"], CONTENT["right"], CONTENT["top"], CONTENT["bottom"]
W = RT - L


# ------------------------------------------------------------------ assets
def icon_path(name: str, variant: str = "") -> Path:
    """variant: '' (navy + green), 'white' (for navy backgrounds), 'faint' (grey, inactive)."""
    p = ICONS / (f"{name}__{variant}.png" if variant else f"{name}.png")
    if not p.exists():
        raise FileNotFoundError(f"أيقونة غير موجودة: {name} — راجع references/icons.md")
    return p


def image_path(name) -> Path:
    p = Path(name)
    if p.exists():
        return p
    p = IMAGES / f"{name}.jpg"
    if not p.exists():
        raise FileNotFoundError(f"صورة غير موجودة: {name} — راجع references/images.md")
    return p


# ------------------------------------------------------------------ primitives
def icon(s: Slide, name, x, y, size=0.8, variant=""):
    """Icon fitted (aspect kept) and centred in a size x size square at (x, y)."""
    p = icon_path(name, variant)
    iw, ih = Image.open(p).size
    k = min(size / iw, size / ih)
    w, h = iw * k, ih * k
    return s.picture(p, x + (size - w) / 2, y + (size - h) / 2, w, h)


def icon_tile(s: Slide, name, x, y, size=0.9, faint=False, fill=WHITE, border="D9D9D9"):
    """White rounded tile with a soft shadow and the icon inside (as in the agenda of the samples)."""
    s.box(x, y, size, size, fill=fill, line=border, line_w=0.75, radius=0.12, shadow=not faint,
          name=f"Tile {name}")
    pad = size * 0.17
    icon(s, name, x + pad, y + pad, size - 2 * pad, "faint" if faint else "")


def icon_circle(s: Slide, name, x, y, d=0.9, fill=WHITE, line=NAVY, variant="", line_w=1.75):
    s.box(x, y, d, d, fill=fill, line=line, line_w=line_w, geom="ellipse", name=f"Circle {name}")
    pad = d * 0.2
    icon(s, name, x + pad, y + pad, d - 2 * pad, variant)


def offset_card(s: Slide, x, y, w, h, off=0.09, radius=0.1, back=NAVY, name="Card"):
    """White card with a navy block offset behind it (signature card of the samples)."""
    s.box(x + off, y + off, w, h, fill=back, radius=radius, name=f"{name} back")
    return s.box(x, y, w, h, fill=WHITE, line=BORDER, line_w=0.75, radius=radius, name=name)


def image(s: Slide, name, x, y, w, h, radius=0.0):
    """Picture cropped to fill the box exactly (no distortion); optional rounded corners."""
    p = image_path(name)
    iw, ih = Image.open(p).size
    pic = s.slide.shapes.add_picture(str(p), Emu(emu(x)), Emu(emu(y)), Emu(emu(w)), Emu(emu(h)))
    box_r, img_r = w / h, iw / ih
    if img_r > box_r:            # image wider: crop sides
        c = (1 - box_r / img_r) / 2
        pic.crop_left = pic.crop_right = c
    else:                        # image taller: crop top/bottom
        c = (1 - img_r / box_r) / 2
        pic.crop_top = pic.crop_bottom = c
    if radius:
        geom = pic._element.spPr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}prstGeom")
        geom.set("prst", "roundRect")
        geom.append(parse_xml(f'<a:avLst {NSDECL}><a:gd name="adj" fmla="val '
                              f'{int(min(50000, radius / min(w, h) * 100000))}"/></a:avLst>'))
        old = geom.findall("{http://schemas.openxmlformats.org/drawingml/2006/main}avLst")
        if len(old) > 1:
            geom.remove(old[0])
    return pic


def overlay(s: Slide, x, y, w, h, color=NAVY_DEEP, alpha=0.6, name="Overlay"):
    """Semi-transparent colour block (to put text over a photo)."""
    return s._add(
        f'<p:sp {NSDECL}><p:nvSpPr><p:cNvPr id="{s._nid()}" name="{name}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
        f'<p:spPr><a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>'
        f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:solidFill><a:srgbClr val="{color}">'
        f'<a:alpha val="{int(alpha * 100000)}"/></a:srgbClr></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr></p:sp>')


def pill(s: Slide, x, y, w, label, value, h=0.55):
    """Small framed label + green value, e.g. 'تاريخ الإطلاق المتوقع: 06 سبتمبر 2026م'."""
    s.box(x, y, w, h, fill=WHITE, line=NAVY, line_w=1, radius=0.12,
          paras=P([R(label + " ", 15, NAVY, "medium"), R(value, 16, TEAL, "bold")], align="ctr"),
          anchor="ctr", inset=0.05, name="Pill")


def block_arrow(s: Slide, x, y, w=0.45, h=0.5, color=NAVY):
    """Solid arrow pointing left (flow direction in RTL)."""
    return s.box(x, y, w, h, fill=color, geom="leftArrow", name="Arrow")


# ------------------------------------------------------------------ deck-level slides
def agenda_icons(d: Deck, items, highlight=None, title="محتويات العرض"):
    """Agenda / section divider like the samples: icon tiles on a dotted line, text to their left.
    items: [(text, icon_name), ...]. highlight=i greys out the others."""
    slide = d.prs.slides.add_slide(d._layouts[LAYOUT_AGENDA])
    from sdaia_deck import _set_text
    _set_text(slide.shapes.title, P(title, size=44, color=None, weight="semibold"))
    s = Slide(d, slide)
    n = len(items)
    s.line(8.05, 0.01, 8.05, 7.5, color="A5A5A5", width=1.5, dash="sysDot", name="Agenda line")
    step = {1: 2.07, 2: 2.07, 3: 2.07, 4: 1.6, 5: 1.3}.get(n, 6.3 / n)
    frame = 0.93 if n <= 4 else 0.82
    size = 28 if n <= 4 else 24
    y0 = (SLIDE_H - ((n - 1) * step + frame)) / 2
    for i, (text, ic) in enumerate(items):
        on = highlight is None or highlight == i
        y = y0 + i * step
        icon_tile(s, ic, 8.05 - frame / 2, y, frame, faint=not on, border="595959" if on and highlight is not None else "D9D9D9")
        s.text(0.52, y, 8.05 - frame / 2 - 0.2 - 0.52, frame,
               P(text, size=size, color="002060" if on else FAINT, weight="semibold"), anchor="ctr")
    d._added.append(slide)
    return s


def hero(d: Deck, title, img, eyebrow=None, subtitle=None, alpha=0.8):
    """Full-bleed photo with a navy veil and a big white title: section opener or key message."""
    s = d.custom(48)
    image(s, img, 0, 0, SLIDE_W, SLIDE_H)
    overlay(s, 0, 0, SLIDE_W, SLIDE_H, NAVY_DEEP, alpha)
    overlay(s, SLIDE_W - 0.18, 0, 0.18, SLIDE_H, GREEN, 1.0, "Accent bar")
    y = 2.7
    if eyebrow:
        s.text(1.2, y - 0.6, 10.9, 0.5, P(eyebrow, 24, GREEN, "medium"), anchor="b")
    n = len(wrap(title, 48, 10.9, "semibold"))
    s.text(1.2, y, 10.9, line_height(48) * n + 0.1, P(title, 48, WHITE, "semibold"))
    if subtitle:
        s.text(1.2, y + line_height(48) * n + 0.25, 10.9, 1.2, P(subtitle, 22, ON_DARK))
    return s


def image_split(d: Deck, title, img, img_w=4.6):
    """Content slide with a rounded photo on the left; returns (slide, right, left) bounds for content."""
    s = d.content(title)
    image(s, img, L, TOP, img_w, BOTTOM - TOP, radius=0.15)
    return s, RT, L + img_w + 0.4


def statement(d: Deck, text, icon_name=None):
    """One key sentence on the template's 'Big statement green' layout (navy gradient)."""
    s = d.custom(44, title=None)
    from sdaia_deck import _set_text
    _set_text(s.slide.shapes.title, P(text, size=44, color=WHITE, weight="semibold"))
    if icon_name:
        icon(s, icon_name, 10.85, 2.75, 1.25, "white")
    return s


# ------------------------------------------------------------------ content components
def kpi_icons(s: Slide, items, top=None, h=1.45, gap=0.35, cols=None, left=L, right=RT):
    """KPI cards (samples' style): navy offset card, icon on the right, label + big value.
    items: [(icon, value, label), ...]; value may be 'رقم' or ('رقم', 'وحدة'). Rows wrap after `cols`."""
    cols = cols or min(len(items), 4)
    w = (right - left - gap * (cols - 1)) / cols
    top = TOP + 0.15 if top is None else top
    for i, (ic, value, label) in enumerate(items):
        r, c = divmod(i, cols)
        x = right - (c + 1) * w - c * gap
        y = top + r * (h + gap)
        offset_card(s, x, y, w, h, name=f"KPI {i+1}")
        isz = min(0.8, h * 0.55)
        icon(s, ic, x + w - isz - 0.2, y + (h - isz) / 2, isz)
        tw = w - isz - 0.5
        num, unit = (value if isinstance(value, tuple) else (value, ""))
        runs = [R(num, 32, TEAL, "bold")] + ([R(" " + unit, 20, NAVY, "semibold")] if unit else [])
        nl = max(1, len(wrap(label, 16, tw - 0.1, "medium")))
        lh = line_height(16) * nl
        s.text(x + 0.2, y + 0.12, tw, lh + 0.05, P(label, 16, LABEL, "medium"))
        s.text(x + 0.2, y + 0.12 + lh + 0.02, tw, max(0.5, h - lh - 0.2), P(runs), anchor="t")
    rows = (len(items) + cols - 1) // cols
    return top + rows * h + (rows - 1) * gap


def icon_cards(s: Slide, items, top=None, h=None, gap=0.35, left=L, right=RT, text_size=16):
    """Cards with an icon circle on top, title and text. items: [(icon, title, text), ...]."""
    n = len(items)
    w = (right - left - gap * (n - 1)) / n
    inner = w - 0.4
    lines = max(len(wrap(t, text_size, inner)) for _, _, t in items)
    tl = max(len(wrap(t, 22, inner, "semibold")) for _, t, _ in items)
    need = 0.25 + 1.0 + 0.2 + line_height(22) * tl + 0.15 + line_height(text_size) * lines + 0.3
    h = max(h or 0, need)
    top = TOP + 0.15 if top is None else top
    for i, (ic, title, text) in enumerate(items):
        x = right - (i + 1) * w - i * gap
        offset_card(s, x, top, w, h, name=f"Card {i+1}")
        icon_circle(s, ic, x + (w - 1.0) / 2, top + 0.25, 1.0)
        y = top + 1.45
        s.text(x + 0.2, y, inner, line_height(22) * tl + 0.05, P(title, 22, NAVY, "semibold", align="ctr"))
        y += line_height(22) * tl + 0.15
        s.text(x + 0.2, y, inner, line_height(text_size) * lines + 0.1, P(text, text_size, TEXT, align="ctr"))
    return top + h


def icon_rows(s: Slide, items, top=None, gap=0.22, left=L, right=RT, tile=0.75, title_size=22, text_size=17):
    """Stacked points with an icon tile on the right. items: [(icon, title, text), ...]."""
    y = TOP + 0.1 if top is None else top
    tw = right - left - tile - 0.3
    for i, (ic, title, text) in enumerate(items):
        bl = len(wrap(text, text_size, tw)) if text else 0
        bh = max(tile, line_height(title_size) + (line_height(text_size) * bl + 0.05 if bl else 0))
        icon_tile(s, ic, right - tile, y + (bh - tile) / 2, tile)
        paras = [P(title, title_size, NAVY, "semibold")]
        if text:
            paras.append(P(text, text_size, TEXT, space_before=1))
        s.text(left, y, tw, bh, paras, anchor="ctr")
        y += bh + gap
    return y - gap


def status3(s: Slide, columns, launch=None, top=None, h=None, left=L, right=RT, text_size=15):
    """Samples' 'ما تم إنجازه ← الوضع الراهن ← الخطوات القادمة'. columns: [(title, icon, [lines]), x3]
    (right to left). launch: ('تاريخ الإطلاق المتوقع:', '06 سبتمبر 2026م') pill under the last card."""
    n = len(columns)
    arrow_w = 0.5
    gap = arrow_w + 0.3
    w = (right - left - gap * (n - 1)) / n
    inner = w - 0.45
    lines = max(sum(len(wrap(l, text_size, inner - 0.2)) for l in ls) for _, _, ls in columns)
    need = 0.25 + line_height(20) + 0.15 + 1.0 + 0.3 + line_height(text_size) * lines * 1.08 + 0.35
    top = TOP + 0.05 if top is None else top
    h = max(h or 0, need)
    if launch:
        h = min(h, BOTTOM - top - 0.25)
    for i, (title, ic, ls) in enumerate(columns):
        x = right - (i + 1) * w - i * gap
        offset_card(s, x, top, w, h, off=0.12, radius=0.14, name=f"Status {i+1}")
        s.text(x + 0.2, top + 0.2, w - 0.4, line_height(20) + 0.05, P(title, 20, NAVY, "semibold", align="ctr"))
        cy = top + 0.25 + line_height(20) + 0.15
        icon_circle(s, ic, x + (w - 1.0) / 2, cy, 1.0, line_w=2)
        ly = cy + 1.0 + 0.18
        s.line(x + 0.6, ly, x + w - 0.6, ly, color=NAVY, width=1)
        s.circle(x + 0.55, ly - 0.05, 0.1, fill=NAVY, line=NAVY, line_w=0.5)
        s.circle(x + w - 0.65, ly - 0.05, 0.1, fill=NAVY, line=NAVY, line_w=0.5)
        paras = [P([R("● ", text_size - 3, GREEN, "bold"), R(l, text_size, TEXT)], space_after=4) for l in ls]
        s.text(x + 0.22, ly + 0.15, inner, h - (ly + 0.15 - top) - 0.2, paras)
        if i < n - 1:
            block_arrow(s, x - gap + 0.15, top + h / 2 - 0.25, arrow_w, 0.5)
    if launch:
        x_last = right - n * w - (n - 1) * gap
        pill(s, x_last + 0.3, top + h - 0.1, w - 0.6, launch[0], launch[1])
    return top + h


def progress_bars(s: Slide, items, top=None, row_h=1.12, left=L, right=RT, name_w=3.6):
    """Progress rows. items: [(name, pct, status, note, icon_or_None), ...]."""
    top = TOP + 0.1 if top is None else top
    pct_w = 1.1
    bar_l, bar_r = left + pct_w + 0.25, right - name_w - 0.35
    for i, it in enumerate(items):
        name, pct, status, note = it[:4]
        ic = it[4] if len(it) > 4 else None
        y = top + i * row_h
        offset_card(s, left, y, right - left, row_h - 0.18, off=0.06, radius=0.08, name=f"Progress {i+1}")
        nw = name_w - (0.8 if ic else 0)
        nx = right - (0.9 if ic else 0.1) - nw
        if ic:
            icon(s, ic, right - 0.78, y + 0.14, 0.62)
        s.text(nx, y + 0.08, nw, 0.45, P(name, 21, NAVY, "semibold"))
        s.text(nx, y + 0.5, nw + 0.2, 0.36, P(note, 15, MUTED))
        s.text(bar_l, y + 0.06, bar_r - bar_l, 0.4, P(status, 15, TEXT))
        s.box(bar_l, y + 0.55, bar_r - bar_l, 0.2, fill=TRACK, radius=0.5)
        fw = (bar_r - bar_l) * pct / 100
        if fw > 0:
            s.box(bar_r - fw, y + 0.55, fw, 0.2, fill=GREEN if pct >= 70 else (GOLD if pct >= 45 else LAV),
                  radius=0.5)
        s.text(left + 0.1, y + 0.1, pct_w, 0.65, P(f"%{pct:g}", 28, TEAL, "bold", align="ctr"), anchor="ctr")
    return top + len(items) * row_h


def gantt(s: Slide, periods, tasks, today=None, top=None, left=L, right=RT, name_w=2.9, row_h=0.42,
          legend=True, size=14):
    """RTL Gantt like the samples. periods: column labels (first on the right).
    tasks: [(name, start, end, status)], start/end in period units (0 = right edge, may be fractional).
    status: 'done' (navy) | 'active' (green) | 'planned' (grey) | 'late' (red). today: period position."""
    colors = {"done": NAVY, "active": "00B050", "planned": "A6A6A6", "late": RED}
    top = TOP + 0.05 if top is None else top
    n = len(periods)
    grid_r = right - name_w - 0.1
    pw = (grid_r - left) / n
    # header
    s.box(grid_r + 0.1, top, name_w, row_h, fill=NAVY, paras=P("المهام", size, WHITE, "semibold"),
          anchor="ctr", inset=(0.1, 0, 0.12, 0))
    for j, p in enumerate(periods):
        x = grid_r - (j + 1) * pw
        s.box(x + 0.02, top, pw - 0.04, row_h, fill=NAVY, paras=P(p, size, WHITE, "semibold", align="ctr"),
              anchor="ctr", inset=0)
    y = top + row_h + 0.05
    for i, (name, a, b, st) in enumerate(tasks):
        band = WHITE if i % 2 == 0 else "F7F7F7"
        s.box(left, y, right - left, row_h, fill=band, name=f"Band {i+1}")
        s.text(grid_r + 0.1, y, name_w, row_h, P(name, size, TEXT), anchor="ctr", inset=(0.05, 0, 0.12, 0))
        x1, x2 = grid_r - b * pw, grid_r - a * pw
        s.box(x1, y + row_h * 0.22, max(0.12, x2 - x1), row_h * 0.56, fill=colors.get(st, NAVY), radius=0.04)
        y += row_h
    for j in range(1, n):
        x = grid_r - j * pw
        s.line(x, top + row_h, x, y, color="D9D9D9", width=0.75)
    if today is not None:
        tx = grid_r - today * pw
        s.line(tx, top + row_h, tx, y + 0.1, color=GOLD, width=1.5, dash="dash")
        s.text(tx - 0.5, y + 0.1, 1.0, 0.35, P("اليوم", 13, GOLD, "semibold", align="ctr"))
    if legend:
        lx = right - 0.2
        ly = y + 0.5
        for key, lab in (("done", "تمت"), ("active", "جارٍ العمل"), ("planned", "لم تبدأ"), ("late", "متأخرة")):
            lx -= 0.25
            s.circle(lx, ly + 0.07, 0.2, fill=colors[key], line=colors[key], line_w=0.5)
            s.text(lx - 1.25, ly, 1.2, 0.35, P(lab, 14, TEXT), anchor="ctr")
            lx -= 1.35
        y = ly + 0.35
    return y


def timeline(s: Slide, milestones, top=None, left=L, right=RT, d=0.85, highlight_last=True):
    """Horizontal milestones (right to left): icon circle, date above, title + text below.
    milestones: [(date, title, text, icon), ...]."""
    top = TOP + 0.55 if top is None else top
    n = len(milestones)
    colw = (right - left) / n
    cy = top + 0.45 + d / 2
    s.line(right - colw / 2, cy, left + colw / 2, cy, color=NAVY, width=2)
    for i, (date, title, text, ic) in enumerate(milestones):
        cx = right - colw * (i + 0.5)
        last = i == n - 1 and highlight_last
        s.text(cx - colw / 2, top, colw, 0.4, P(date, 18, TEAL, "bold", align="ctr"), anchor="b")
        icon_circle(s, ic, cx - d / 2, cy - d / 2, d, fill=GREEN if last else WHITE,
                    line=GREEN if last else NAVY, variant="white" if last else "")
        s.text(cx - colw / 2 + 0.08, cy + d / 2 + 0.15, colw - 0.16, 0.45, P(title, 20, NAVY, "semibold", align="ctr"))
        if text:
            s.text(cx - colw / 2 + 0.08, cy + d / 2 + 0.6, colw - 0.16, 1.4, P(text, 15, TEXT, align="ctr"))
    return cy + d / 2 + 2.0


def compare(s: Slide, right_panel, left_panel, top=None, h=None, left=L, right=RT, size=16):
    """Two panels (samples' challenges vs opportunities). panel = (title, kind, [lines]);
    kind: 'risk' (red) | 'good' (green) | 'info' (navy)."""
    styles = {"risk": ("FDECEC", RED, "risk"), "good": ("E8F7F0", "1E9E62", "approval"),
              "info": ("EEF0F8", NAVY, "idea")}
    top = TOP + 0.1 if top is None else top
    gap = 0.35
    w = (right - left - gap) / 2
    if h is None:
        nl = max(sum(len(wrap(l, size, w - 0.8)) for l in p[2]) for p in (right_panel, left_panel))
        h = min(BOTTOM - top, 0.6 + 0.3 + nl * line_height(size) * 1.25 + 0.3)
    for k, (title, kind, lines) in enumerate((right_panel, left_panel)):
        bg, col, ic = styles[kind]
        x = right - w if k == 0 else left
        s.box(x, top, w, h, fill=bg, radius=0.1, name=f"Panel {k+1}")
        s.box(x, top, w, 0.6, fill=col, radius=0.1, paras=P(title, 20, WHITE, "semibold"),
              anchor="ctr", inset=(0.2, 0, 0.75, 0))
        icon(s, ic, x + w - 0.62, top + 0.08, 0.45, "white")
        paras = [P([R("● ", size - 2, col, "bold"), R(l, size, TEXT)], space_after=6) for l in lines]
        s.text(x + 0.25, top + 0.8, w - 0.5, h - 1.0, paras)
    return top + h


# ------------------------------------------------------------------ side-by-side option tables
# Proposals layout: when a slide compares two or three
# proposals/options, each option is its own table (never merged rows), first option on the right.
# Navy header with the option name, an optional gold badge (who recommends it), then rows with a
# coloured chip on the right (phase + date) and the option's text carried verbatim from the source.
OPT_ROW_FILL = "E3F2EE"

def _opt_bullet(text, col, size, color=TEXT, ind=0.15, after=2):
    p = P(text, size, color, space_after=after)
    e = int(ind * 914400)
    p = p.replace('<a:pPr algn="r" rtl="1">', f'<a:pPr marL="{e}" indent="-{e}" algn="r" rtl="1">', 1)
    return p.replace('</a:pPr>', f'<a:buClr><a:srgbClr val="{col}"/></a:buClr><a:buSzPct val="80000"/>'
                     f'<a:buFont typeface="Arial"/><a:buChar char="\u25cf"/></a:pPr>', 1)


def _opt_items(items, tw, bs, fudge):
    """items: ("head", lead, text) | ("label", text, color) | ("bullet", text) | ("rbullet", text)
    | ("thead", text) | ("kv", key, value). Returns (paras, estimated height)."""
    ts, cs, m = bs + 1, bs - 0.5, tw * fudge
    paras, h = [], 0.0
    for it in items:
        k = it[0]
        if k == "head":
            paras.append(P([R(it[1], ts, NAVY, "bold"), R(it[2], bs, TEXT)], space_after=2))
            h += len(wrap(it[1] + it[2], bs, m)) * line_height(bs) + 2 / 72
        elif k == "thead":
            paras.append(P(it[1], ts, TEAL, "bold", space_after=3)); h += line_height(ts) + 3 / 72
        elif k == "kv":
            paras.append(P([R(it[1], bs, TEAL, "bold"), R(it[2], bs, TEXT)], space_after=2))
            h += len(wrap(it[1] + it[2], bs, m)) * line_height(bs) + 2 / 72
        elif k == "label":
            col = it[2] if len(it) > 2 else NAVY
            paras.append(P(it[1], ts if col == NAVY else cs, col, "bold", space_after=1))
            h += line_height(ts) + 1 / 72
        else:
            red = k == "rbullet"
            sz = cs if red else bs
            paras.append(_opt_bullet(it[1], RED if red else NAVY, sz, RED if red else TEXT))
            h += len(wrap(it[1], sz, m - 0.15)) * line_height(sz) + 2 / 72
    return paras, h


def option_tables(s: Slide, options, top=1.28, bottom=7.15, gap=0.25, chip=0.78, size=12,
                  min_size=10.5, split=None, fudge=0.95, left=L, right=RT):
    """Two (or three) separate proposal tables side by side, first option on the RIGHT.

    options: [{"name": "المقترح الأول", "badge": "المقترح المرشح من …" or None,
               "rows": [{"chip": "التهيئة", "sub": "الأسبوع 1", "color": NAVY,
                         "items": [("head", "لقاء تعريفي: ", "النص كما هو"), ...],
                         "highlight": False}, ...]}, ...]
    A row with highlight=True (e.g. your own entity's addition inside another entity's plan) gets a
    light teal band and a teal chip; give it a ("thead", "… مقدّمة من قطاع …") first line.
    The text size starts at `size` and drops in 0.5 steps (not below min_size) until every table fits;
    widths are split automatically so the longer option gets more room (or pass split=[...]).
    Tables run down to y=7.15: the bottom-left logo sits outside them, so use that space."""
    n = len(options)
    tot = (right - left) - gap * (n - 1)
    avail = bottom - top - 0.38 - 0.06 - 0.06

    def fit(bs, fr):
        res = []
        for o, f in zip(options, fr):
            tw = tot * f - chip - 0.12 - 0.28
            built = [_opt_items(r["items"], tw, bs, fudge) for r in o["rows"]]
            need = sum(h for _, h in built) + 0.05 * len(built)
            res.append((built, need))
        return res

    cands = [split] if split else (
        [[a, 1 - a] for a in (0.5, 0.48, 0.52, 0.46, 0.54, 0.455, 0.545, 0.44, 0.56)] if n == 2 else [[1 / n] * n])
    bs, best = size, None
    while bs >= min_size and best is None:
        scored = []
        for fr in cands:
            res = fit(bs, fr)
            worst = max(need / avail for _, need in res)
            scored.append((worst, fr, res))
        scored.sort(key=lambda t: t[0])
        if scored[0][0] <= 1.0:
            best = (bs,) + scored[0][1:]
        else:
            bs -= 0.5
    if best is None:
        bs = min_size
        best = (bs,) + sorted(((max(nd / avail for _, nd in fit(bs, fr)), fr, fit(bs, fr)) for fr in cands),
                              key=lambda t: t[0])[0][1:]
        print(f"option_tables: text does not fit even at {min_size}pt; shorten it or add a slide")
    bs, fr, res = best
    x_right = right
    for o, f, (built, need) in zip(options, fr, res):
        pw = tot * f
        x = x_right - pw
        x_right = x - gap
        name = o["name"]
        s.box(x + 0.06, top + 0.06, pw, bottom - top, fill=NAVY, radius=0.07, name=f"{name} back")
        s.box(x, top, pw, bottom - top, fill=WHITE, line=BORDER, line_w=0.75, radius=0.07, name=name)
        s.box(x, top, pw, 0.38, fill=NAVY, radius=0.07, anchor="ctr", inset=(0.25, 0, 0.25, 0),
              name=f"{name} head", paras=[P(name, 18, WHITE, "semibold")])
        if o.get("badge"):
            bw = min(pw - 2.2, 0.07 * len(o["badge"]) + 0.4)
            s.box(x + 0.1, top + 0.05, bw, 0.28, fill=GOLD, radius=0.14, anchor="ctr", name="Badge",
                  paras=[P(o["badge"], 13, NAVY, "bold", align="ctr")])
        tw = pw - chip - 0.12 - 0.28
        pad = max(0.02, (avail - need) / max(1, len(built)))
        y = top + 0.38 + 0.06
        rows = o["rows"]
        for i, (r, (paras, h)) in enumerate(zip(rows, built)):
            rh = h + pad
            hl = r.get("highlight")
            if hl:
                s.box(x + 0.08, y - 0.02, pw - 0.16, rh + 0.04, fill=OPT_ROW_FILL, line=TEAL, line_w=1.0,
                      radius=0.05, name="Highlight row")
            col = TEAL if hl else r.get("color", NAVY)
            chip_p = [P(r["chip"] if isinstance(r["chip"], str) else r["chip"], 13, WHITE, "bold", align="ctr",
                        space_after=1)]
            if r.get("sub"):
                chip_p.append(P(r["sub"], 10.5, WHITE if col == GREEN else GREEN, "medium", align="ctr"))
            s.box(x + pw - 0.08 - chip, y, chip, rh, fill=col, radius=0.05, anchor="ctr",
                  inset=(0.03, 0, 0.03, 0), name=f"{name} {i + 1}", paras=chip_p)
            s.text(x + 0.14, y, tw, rh, paras, anchor="ctr")
            nxt = rows[i + 1] if i + 1 < len(rows) else None
            if nxt is not None and not hl and not nxt.get("highlight"):
                s.box(x + 0.14, y + rh + 0.025, tw, 0.01, fill=BORDER, name="Sep")
            y += rh + 0.05
    return bs


# ------------------------------------------------------------------ QA on macOS (PowerPoint)
def render_mac(pptx_path, out_dir=None, dpi=60):
    """Export the deck to PDF with Microsoft PowerPoint (macOS) and save one PNG per slide.
    Works inside PowerPoint's sandbox folder so no permission dialog blocks the export.
    Returns (pdf_path, [png paths]). Falls back to sdaia_deck.render() (LibreOffice) elsewhere."""
    import shutil
    import subprocess
    import sys
    if sys.platform != "darwin":
        return None, render(pptx_path, out_dir or Path(pptx_path).with_suffix(""))
    box = Path.home() / "Library/Containers/com.microsoft.Powerpoint/Data/qa"
    box.mkdir(parents=True, exist_ok=True)
    src, pdf = box / "qa.pptx", box / "qa.pdf"
    shutil.copy(pptx_path, src)
    pdf.unlink(missing_ok=True)
    script = (f'with timeout of 300 seconds\ntell application "Microsoft PowerPoint"\n'
              f'open POSIX file "{src}"\nset p to active presentation\n'
              f'save p in POSIX file "{pdf}" as save as PDF\nclose p saving no\nend tell\nend timeout')
    subprocess.run(["osascript", "-e", script], capture_output=True, timeout=330)
    out = Path(out_dir or Path(pptx_path).with_suffix(""))
    out.mkdir(parents=True, exist_ok=True)
    final_pdf = Path(pptx_path).with_suffix(".pdf")
    shutil.copy(pdf, final_pdf)
    import fitz
    pngs = []
    for i, page in enumerate(fitz.open(str(final_pdf))):
        f = out / f"slide-{i + 1:02d}.png"
        page.get_pixmap(dpi=dpi).save(str(f))
        pngs.append(str(f))
    # The file's preview (Finder / Quick Look) shows this deck's own cover, not the template's.
    import io
    from PIL import Image as _Img
    doc = fitz.open(str(final_pdf))
    pix = doc[0].get_pixmap(dpi=72)
    im = _Img.frombytes("RGB", (pix.width, pix.height), pix.samples)
    im.thumbnail((512, 512))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=85)
    from sdaia_deck import set_thumbnail
    set_thumbnail(pptx_path, buf.getvalue())
    return str(final_pdf), pngs
