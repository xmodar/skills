"""
sdaia_deck.py - build Arabic PowerPoint decks on the SDAIA unified report template.

Typical use (see references/example_status_deck.py for a full, tested example):

    import sys; sys.path.insert(0, "<skill-dir>/scripts")
    from sdaia_deck import Deck, P, R, render

    d = Deck()                                            # opens assets/starter.pptx
    d.cover("الذكاء الاصطناعي", eyebrow="من البيانات إلى القرار",
            subtitle=["السطر الأول من التعريف،", "والسطر الثاني"])
    s = d.content("عنوان الشريحة جملة تعبّر عن فكرتها")
    s.process([("البيانات", "وصف قصير"), ("التعلّم", "وصف قصير"), ...])
    s.takeaway("الخلاصة في جملة واحدة")
    s.notes(["سطر من سكربت المتحدث", "سطر آخر"])
    d.closing()                                           # optional "شكراً لكم"
    d.save("/mnt/user-data/outputs/deck.pptx")
    render("/mnt/user-data/outputs/deck.pptx", "/home/claude/qa")   # QA images

All geometry is in inches on the 13.333 x 7.5 in slide. Text is right-aligned and
right-to-left by default. Fonts are always set explicitly (the theme font of the
template is DIN Next LT Arabic, which is NOT what the template's slides use).
"""
from __future__ import annotations

import math
import os
import re
import shutil
import subprocess
from pathlib import Path
from xml.sax.saxutils import escape

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import PP_PLACEHOLDER
from pptx.oxml import parse_xml
from pptx.util import Emu

SKILL_DIR = Path(__file__).resolve().parent.parent
STARTER = SKILL_DIR / "assets" / "starter.pptx"
FONT_DIR = SKILL_DIR / "assets" / "fonts"

# ---------------------------------------------------------------- brand
NAVY = "202B5D"        # main text / shapes on light backgrounds
NAVY_DEEP = "131938"   # darkest navy (theme accent1)
TITLE_NAVY = "273370"  # theme tx2, used by title placeholders
GREEN = "29BA74"       # highlight: fills, or text on navy only (fails contrast on light gray)
TEAL = "067E6E"        # big numbers on white / light backgrounds
TEXT = "404040"        # body text on light backgrounds
MUTED = "595959"
FAINT = "A6A6A6"       # de-emphasised (agenda items that are not current)
LINE = "BFBFBF"
WHITE = "FFFFFF"
ON_DARK = "DCE0F0"     # soft body text on navy backgrounds
BG = "F2F2F2"          # content-slide background (comes from the layout)

WEIGHTS = {  # weight -> (typeface as the template names it, bold flag)
    "regular": ("Markazi Text", False),
    "bold": ("Markazi Text", True),
    "medium": ("Markazi Text Medium", False),
    "semibold": ("Markazi Text SemiBold", False),
}
WEIGHT_TTF = {"regular": "MarkaziText-Regular.ttf", "bold": "MarkaziText-Bold.ttf",
              "medium": "MarkaziText-Medium.ttf", "semibold": "MarkaziText-SemiBold.ttf"}

SLIDE_W, SLIDE_H = 13.333, 7.5
# Decks on the sector template carry NO credit. Deck(signature="...") adds a small bottom-right text
# only if the user asks for it; scripts/remove_signature.py strips it from a finished file.
SIGNATURE = None
SIGNATURE_NAME = "Signature"
# Safe area on content slides: below the title, clear of the footer emblem (bottom-left).
CONTENT = dict(left=0.80, right=12.10, top=1.85, bottom=6.45)

LAYOUT_CONTENT = "/ppt/slideLayouts/slideLayout26.xml"   # "Title Only", gray background
LAYOUT_AGENDA = "/ppt/slideLayouts/slideLayout33.xml"    # navy right third, gray left

NSDECL = ('xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
          'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
          'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"')
_AR = re.compile(r"[\u0600-\u06FF]")


def emu(inches: float) -> int:
    return int(round(inches * 914400))


# ---------------------------------------------------------------- measuring
_HB = {}


def measure(text: str, size: float, weight: str = "regular") -> float:
    """Rendered width in inches of one line of text at `size` pt (shaped with HarfBuzz
    when uharfbuzz is installed; otherwise a Markazi-calibrated estimate)."""
    try:
        import uharfbuzz as hb
        if weight not in _HB:
            blob = hb.Blob.from_file_path(str(FONT_DIR / WEIGHT_TTF[weight]))
            face = hb.Face(blob)
            _HB[weight] = (hb.Font(face), face.upem)
        font, upem = _HB[weight]
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(font, buf, {})
        return sum(p.x_advance for p in buf.glyph_positions) / upem * size / 72
    except ImportError:
        per_char = 0.35 if weight in ("regular", "medium") else 0.37
        return len(text) * per_char * size / 72


def wrap(text: str, size: float, width: float, weight: str = "regular") -> list[str]:
    """Greedy word wrap the way PowerPoint does it; returns the lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if measure(trial, size, weight) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def line_height(size: float, spacing: float = 1.0) -> float:
    """Height in inches of one line of Markazi at `size` pt (PowerPoint uses ~1.3 em)."""
    return size * 1.3 * spacing / 72


# ---------------------------------------------------------------- text XML
def R(text: str, size: float | None = None, color: str | None = None,
      weight: str = "regular", lang: str | None = None) -> str:
    """One run. Arabic runs get lang ar-SA; both latin and cs faces are set."""
    face, bold = WEIGHTS[weight]
    lang = lang or ("ar-SA" if _AR.search(text) else "en-US")
    attrs = f' lang="{lang}"' + (f' sz="{int(round(size * 100))}"' if size else "") + (' b="1"' if bold else "")
    fill = f'<a:solidFill><a:srgbClr val="{color}"/></a:solidFill>' if color else ""
    fonts = (f'<a:latin typeface="{face}" pitchFamily="2" charset="-78"/>'
             f'<a:cs typeface="{face}" pitchFamily="2" charset="-78"/>')
    return f'<a:r><a:rPr{attrs} dirty="0">{fill}{fonts}</a:rPr><a:t>{escape(text)}</a:t></a:r>'


def BR(size: float | None = None, weight: str = "regular") -> str:
    """Line break inside a paragraph (keeps the run formatting of the line after it)."""
    face, _ = WEIGHTS[weight]
    sz = f' sz="{int(round(size * 100))}"' if size else ""
    return (f'<a:br><a:rPr lang="ar-SA"{sz} dirty="0"><a:latin typeface="{face}" pitchFamily="2" charset="-78"/>'
            f'<a:cs typeface="{face}" pitchFamily="2" charset="-78"/></a:rPr></a:br>')


def P(content, size: float = 18, color: str = TEXT, weight: str = "regular", align: str = "r",
      rtl: bool | None = None, space_before: float | None = None, space_after: float | None = None,
      spacing: float | None = None) -> str:
    """A paragraph. `content` is a string, a list of strings / R() / BR() pieces, or a list of
    lines (strings) to join with line breaks when `content` is a list of plain strings.
    align: r | l | ctr | just.  spacing: line spacing multiple (1.0 = single).
    space_before / space_after in points."""
    if isinstance(content, str):
        pieces = [R(content, size, color, weight)]
    else:
        plain = all(isinstance(c, str) and not c.startswith("<a:") for c in content)
        pieces = []
        for i, c in enumerate(content):
            if plain and i:
                pieces.append(BR(size, weight))
            pieces.append(c if c.startswith("<a:") else R(c, size, color, weight))
    text_only = re.sub(r"<[^>]+>", "", "".join(pieces))
    if rtl is None:
        rtl = bool(_AR.search(text_only))
    ppr = ""
    if spacing:
        ppr += f'<a:lnSpc><a:spcPct val="{int(spacing * 100000)}"/></a:lnSpc>'
    if space_before is not None:
        ppr += f'<a:spcBef><a:spcPts val="{int(space_before * 100)}"/></a:spcBef>'
    if space_after is not None:
        ppr += f'<a:spcAft><a:spcPts val="{int(space_after * 100)}"/></a:spcAft>'
    return f'<a:p><a:pPr algn="{align}" rtl="{1 if rtl else 0}">{ppr}</a:pPr>{"".join(pieces)}</a:p>'


def _paras(paras) -> str:
    if isinstance(paras, str):
        return paras if paras.startswith("<a:p>") else P(paras)
    return "".join(p if p.startswith("<a:p>") else P(p) for p in paras)


def _set_text(shape, paras, body_pr: str | None = None):
    """Replace all paragraphs of a shape's text body (keeps bodyPr/lstStyle unless body_pr given)."""
    txBody = shape._element.txBody
    for p in txBody.findall("{http://schemas.openxmlformats.org/drawingml/2006/main}p"):
        txBody.remove(p)
    if body_pr is not None:
        old = txBody.find("{http://schemas.openxmlformats.org/drawingml/2006/main}bodyPr")
        new = parse_xml(body_pr.replace("<a:bodyPr", f"<a:bodyPr {NSDECL}", 1))
        txBody.replace(old, new)
    for p in parse_xml(f"<a:txBody {NSDECL}>{_paras(paras)}</a:txBody>").findall(
            "{http://schemas.openxmlformats.org/drawingml/2006/main}p"):
        txBody.append(p)


def _body_pr(anchor="t", inset=0.0, wrap_text=True) -> str:
    l, t, r, b = (inset,) * 4 if isinstance(inset, (int, float)) else inset
    return (f'<a:bodyPr wrap="{"square" if wrap_text else "none"}" lIns="{emu(l)}" tIns="{emu(t)}" '
            f'rIns="{emu(r)}" bIns="{emu(b)}" anchor="{anchor}"><a:noAutofit/></a:bodyPr>')


# ---------------------------------------------------------------- slides
class Slide:
    """Wrapper around a python-pptx slide with brand-aware drawing helpers."""

    def __init__(self, deck: "Deck", slide):
        self.deck, self.slide = deck, slide

    # -- low level ---------------------------------------------------------
    def _add(self, xml: str):
        el = parse_xml(xml)
        self.slide.shapes._spTree.append(el)
        return el

    def _nid(self) -> int:
        return self.slide.shapes._next_shape_id

    def text(self, x, y, w, h, paras, anchor="t", inset=0.0, name="Text"):
        """Plain text box. paras: P(...) strings, plain strings, or a list of them."""
        return self._add(
            f'<p:sp {NSDECL}><p:nvSpPr><p:cNvPr id="{self._nid()}" name="{escape(name)}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr>'
            f'<p:txBody>{_body_pr(anchor, inset)}<a:lstStyle/>{_paras(paras)}</p:txBody></p:sp>')

    def box(self, x, y, w, h, fill=WHITE, line=None, line_w=0.75, radius=0.0, paras=None,
            anchor="ctr", inset=0.15, geom=None, shadow=False, name="Box"):
        """Rectangle / rounded rectangle / ellipse with optional text.
        radius in inches (rounded corners); geom='ellipse' for circles."""
        if geom is None:
            geom = "roundRect" if radius else "rect"
        av = ""
        if geom == "roundRect":
            av = f'<a:gd name="adj" fmla="val {int(min(50000, radius / min(w, h) * 100000))}"/>'
        fill_xml = f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>' if fill else "<a:noFill/>"
        ln = (f'<a:ln w="{int(line_w * 12700)}"><a:solidFill><a:srgbClr val="{line}"/></a:solidFill></a:ln>'
              if line else "<a:ln><a:noFill/></a:ln>")
        fx = ('<a:effectLst><a:outerShdw blurRad="76200" dist="19050" dir="5400000" algn="t" rotWithShape="0">'
              '<a:srgbClr val="000000"><a:alpha val="12000"/></a:srgbClr></a:outerShdw></a:effectLst>') if shadow else ""
        body = (f'<p:txBody>{_body_pr(anchor, inset)}<a:lstStyle/>{_paras(paras)}</p:txBody>' if paras
                else f'<p:txBody>{_body_pr(anchor, inset)}<a:lstStyle/><a:p><a:endParaRPr lang="ar-SA"/></a:p></p:txBody>')
        return self._add(
            f'<p:sp {NSDECL}><p:nvSpPr><p:cNvPr id="{self._nid()}" name="{escape(name)}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="{geom}"><a:avLst>{av}</a:avLst></a:prstGeom>{fill_xml}{ln}{fx}</p:spPr>{body}</p:sp>')

    def circle(self, x, y, d, label=None, fill=WHITE, line=NAVY, color=NAVY, size=22,
               weight="semibold", line_w=2, name="Badge"):
        paras = P(label, size=size, color=color, weight=weight, align="ctr", rtl=False) if label else None
        return self.box(x, y, d, d, fill=fill, line=line, line_w=line_w, geom="ellipse",
                        paras=paras, anchor="ctr", inset=0, name=name)

    def line(self, x1, y1, x2, y2, color=NAVY, width=1.75, dash=None, arrow=None, name="Line"):
        """Straight line from (x1,y1) to (x2,y2). arrow: 'end' (head at x2,y2), 'start', 'both'.
        dash: None | 'dash' | 'sysDot' ..."""
        flip = (' flipH="1"' if x2 < x1 else "") + (' flipV="1"' if y2 < y1 else "")
        head = '<a:headEnd type="triangle" w="med" len="med"/>' if arrow in ("start", "both") else ""
        tail = '<a:tailEnd type="triangle" w="med" len="med"/>' if arrow in ("end", "both") else ""
        dash_xml = f'<a:prstDash val="{dash}"/>' if dash else ""
        return self._add(
            f'<p:cxnSp {NSDECL}><p:nvCxnSpPr><p:cNvPr id="{self._nid()}" name="{escape(name)}"/><p:cNvCxnSpPr/><p:nvPr/></p:nvCxnSpPr>'
            f'<p:spPr><a:xfrm{flip}><a:off x="{emu(min(x1, x2))}" y="{emu(min(y1, y2))}"/>'
            f'<a:ext cx="{emu(abs(x2 - x1))}" cy="{emu(abs(y2 - y1))}"/></a:xfrm>'
            f'<a:prstGeom prst="line"><a:avLst/></a:prstGeom>'
            f'<a:ln w="{int(width * 12700)}" cap="rnd"><a:solidFill><a:srgbClr val="{color}"/></a:solidFill>'
            f'{dash_xml}{head}{tail}</a:ln></p:spPr></p:cxnSp>')

    def picture(self, path, x, y, w=None, h=None):
        return self.slide.shapes.add_picture(str(path), Emu(emu(x)), Emu(emu(y)),
                                             Emu(emu(w)) if w else None, Emu(emu(h)) if h else None)

    def table(self, x, y, w, rows, col_widths=None, size=16, header=True, row_h=0.42,
              header_fill=NAVY, band="FFFFFF", band_alt="F7F7F7", align="r"):
        """Right-to-left table. rows: list of lists of strings, first row = header if header=True.
        col_widths: inches per column in reading order (right to left); defaults to equal."""
        ncols = len(rows[0])
        col_widths = col_widths or [w / ncols] * ncols
        gf = self.slide.shapes.add_table(len(rows), ncols, Emu(emu(x)), Emu(emu(y)),
                                         Emu(emu(w)), Emu(emu(row_h * len(rows))))
        tbl = gf.table
        tblPr = tbl._tbl.tblPr
        tblPr.set("rtl", "1")
        tblPr.set("firstRow", "1" if header else "0")
        tblPr.set("bandRow", "0")
        style = tblPr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}tableStyleId")
        if style is not None:
            tblPr.remove(style)
        for i, cw in enumerate(col_widths):
            tbl.columns[i].width = Emu(emu(cw))
        for r, row in enumerate(rows):
            tbl.rows[r].height = Emu(emu(row_h))
            is_head = header and r == 0
            fill = header_fill if is_head else (band if r % 2 else band_alt)
            for c, val in enumerate(row):
                cell = tbl.cell(r, c)
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor.from_string(fill)
                tcPr = cell._tc.get_or_add_tcPr()
                for i, tag in enumerate(("lnL", "lnR", "lnT", "lnB")):
                    tcPr.insert(i, parse_xml(
                        f'<a:{tag} {NSDECL} w="9525"><a:solidFill><a:srgbClr val="D9D9D9"/></a:solidFill></a:{tag}>'))
                cell.margin_left = cell.margin_right = Emu(emu(0.1))
                cell.margin_top = cell.margin_bottom = Emu(emu(0.04))
                tf = cell.text_frame
                for p in list(tf._txBody.findall("{http://schemas.openxmlformats.org/drawingml/2006/main}p")):
                    tf._txBody.remove(p)
                para = P(str(val), size=size, color=WHITE if is_head else TEXT,
                         weight="semibold" if is_head else "regular", align=align)
                tf._txBody.append(parse_xml(para.replace("<a:p>", f"<a:p {NSDECL}>", 1)))
        return gf

    # -- template components ------------------------------------------------
    def process(self, steps, top=None, d=0.75, name_size=24, text_size=18, highlight_last=True,
                left=None, right=None, valign="top"):
        """Numbered steps flowing right to left: circles joined by arrows, a name and a short
        description under each. steps: [(name, description), ...] (3-5 work best).
        Returns the y (inches) where the block ends."""
        left = CONTENT["left"] if left is None else left
        right = CONTENT["right"] if right is None else right
        n = len(steps)
        colw = (right - left) / n
        text_w = colw - 0.10
        max_lines = max(len(wrap(desc, text_size, text_w)) for _, desc in steps)
        top = _top(top, d + 0.30 + line_height(name_size) + line_height(text_size) * max_lines + 0.1, valign)
        for i, (name, desc) in enumerate(steps):
            r = right - i * colw
            last = i == n - 1
            hl = last and highlight_last
            self.circle(r - d, top, d, str(i + 1), fill=GREEN if hl else WHITE, line=GREEN if hl else NAVY,
                        color=NAVY, name=f"Step {i + 1}")
            if not last:  # arrow towards the next step (to the left)
                self.line(r - d - 0.08, top + d / 2, r - colw + 0.08, top + d / 2, color=NAVY, arrow="end",
                          name=f"Step {i + 1} arrow")
            self.text(r - colw + 0.10, top + d + 0.20, text_w, line_height(name_size) + 0.05,
                      P(name, size=name_size, color=NAVY, weight="semibold"), anchor="b", name=f"Step {i + 1} name")
            self.text(r - colw + 0.10, top + d + 0.25 + line_height(name_size) + 0.05, text_w,
                      line_height(text_size) * max_lines + 0.1,
                      P(desc, size=text_size, color=TEXT), name=f"Step {i + 1} text")
        return top + d + 0.30 + line_height(name_size) + line_height(text_size) * max_lines + 0.1

    def takeaway(self, text, label="الخلاصة", y=4.95, h=1.25, left=None, right=None, size=24):
        """Navy rounded band with a green label and one white statement (the slide's 'so what')."""
        left = CONTENT["left"] if left is None else left
        right = CONTENT["right"] if right is None else right
        paras = []
        if label:
            paras.append(P(label, size=18, color=GREEN, weight="semibold", space_after=3))
        paras.append(P(text, size=size, color=WHITE, weight="medium"))
        return self.box(left, y, right - left, h, fill=NAVY, radius=0.15, paras=paras,
                        anchor="ctr", inset=(0.45, 0.1, 0.45, 0.1), name="Takeaway")

    def cards(self, items, top=None, h=None, gap=0.3, numbered=False, left=None, right=None,
              title_size=24, text_size=18, valign="top"):
        """White rounded cards in a row, first item on the right. items: [(title, text), ...].
        Card height grows to the longest text unless h is given. Returns the bottom y."""
        left = CONTENT["left"] if left is None else left
        right = CONTENT["right"] if right is None else right
        n = len(items)
        w = (right - left - gap * (n - 1)) / n
        inner = w - 0.5
        lines = max(len(wrap(t, text_size, inner)) for _, t in items) if any(t for _, t in items) else 0
        tlines = max(len(wrap(t, title_size, inner, "semibold")) for t, _ in items)
        badge = 0.6 if numbered else 0
        need = 0.3 + badge + (0.15 if numbered else 0) + line_height(title_size) * tlines + 0.1 + line_height(text_size) * lines + 0.3
        h = max(h or 0, need)
        top = _top(top, h, valign)
        for i, (title, txt) in enumerate(items):
            x = right - (i + 1) * w - i * gap
            self.box(x, top, w, h, fill=WHITE, line=LINE, line_w=0.75, radius=0.12, name=f"Card {i + 1}")
            y = top + 0.3
            if numbered:
                self.circle(x + w - 0.25 - badge, y, badge, str(i + 1), fill=NAVY, line=NAVY, color=WHITE,
                            size=20, name=f"Card {i + 1} badge")
                y += badge + 0.15
            self.text(x + 0.25, y, inner, line_height(title_size) * tlines + 0.05,
                      P(title, size=title_size, color=NAVY, weight="semibold"), name=f"Card {i + 1} title")
            y += line_height(title_size) * tlines + 0.1
            if txt:
                self.text(x + 0.25, y, inner, line_height(text_size) * lines + 0.1,
                          P(txt, size=text_size, color=TEXT), name=f"Card {i + 1} text")
        return top + h

    def rows(self, items, top=None, gap=0.35, numbered=True, left=None, right=None,
             title_size=24, text_size=18, badge=0.6, valign="top"):
        """Stacked key points, badge on the right: items = [(title, text), ...] or [title, ...].
        Prefer this to bullet lists. Returns the bottom y."""
        left = CONTENT["left"] if left is None else left
        right = CONTENT["right"] if right is None else right
        items = [(it, "") if isinstance(it, str) else it for it in items]
        text_x = left
        text_w = right - left - (badge + 0.3 if numbered else 0)
        blocks = []
        for title, txt in items:
            tl = len(wrap(title, title_size, text_w, "semibold"))
            bl = len(wrap(txt, text_size, text_w)) if txt else 0
            blocks.append(max(badge, line_height(title_size) * tl + (line_height(text_size) * bl + 0.05 if bl else 0)))
        total = sum(blocks) + gap * (len(items) - 1)
        y = _top(top, total, valign)
        for i, ((title, txt), bh) in enumerate(zip(items, blocks)):
            if numbered:
                self.circle(right - badge, y, badge, str(i + 1), fill=NAVY, line=NAVY, color=WHITE, size=20,
                            name=f"Row {i + 1} badge")
            paras = [P(title, size=title_size, color=NAVY, weight="semibold")]
            if txt:
                paras.append(P(txt, size=text_size, color=TEXT, space_before=2))
            self.text(text_x, y, text_w, bh, paras, anchor="ctr" if not txt else "t", name=f"Row {i + 1}")
            y += bh + gap
        return y - gap

    def stats(self, items, top=None, h=1.5, gap=0.3, left=None, right=None, valign="top"):
        """Big-number cards, first on the right. items: [(value, label), ...] e.g. ("94%", "نسبة الحضور").
        Only use figures the user supplied."""
        left = CONTENT["left"] if left is None else left
        right = CONTENT["right"] if right is None else right
        top = _top(top, h, valign)
        n = len(items)
        w = (right - left - gap * (n - 1)) / n
        for i, (value, label) in enumerate(items):
            x = right - (i + 1) * w - i * gap
            self.box(x, top, w, h, fill=WHITE, line=LINE, line_w=0.75, radius=0.12,
                     paras=[P(value, size=40, color=TEAL, weight="bold", align="ctr", rtl=False),
                            P(label, size=18, color=NAVY, weight="semibold", align="ctr")],
                     anchor="ctr", inset=0.15, name=f"Stat {i + 1}")
        return top + h

    def notes(self, lines):
        """Speaker notes, one paragraph per line, right-to-left."""
        ns = self.slide.notes_slide
        if ns.notes_placeholder is None:
            # The template's notes master has no placeholders, so new notes pages come out empty.
            # Add the same slide-image + body placeholders the template's own notes pages use.
            tree = ns.shapes._spTree
            tree.append(parse_xml(_NOTES_IMG.replace("<p:sp>", f"<p:sp {NSDECL}>", 1)))
            tree.append(parse_xml(_NOTES_BODY.replace("<p:sp>", f"<p:sp {NSDECL}>", 1)))
        tf = ns.notes_text_frame
        _set_text_frame(tf, [P(l, size=None, color=None) if not str(l).startswith("<a:p>") else l for l in lines])


_NOTES_IMG = ('<p:sp><p:nvSpPr><p:cNvPr id="2" name="Slide Image Placeholder 1"/><p:cNvSpPr><a:spLocks noGrp="1" noRot="1" '
              'noChangeAspect="1"/></p:cNvSpPr><p:nvPr><p:ph type="sldImg"/></p:nvPr></p:nvSpPr><p:spPr><a:xfrm>'
              '<a:off x="-228600" y="1524000"/><a:ext cx="7315200" cy="4114800"/></a:xfrm><a:prstGeom prst="rect">'
              '<a:avLst/></a:prstGeom><a:noFill/><a:ln w="12700"><a:solidFill><a:prstClr val="black"/></a:solidFill>'
              '</a:ln></p:spPr></p:sp>')
_NOTES_BODY = ('<p:sp><p:nvSpPr><p:cNvPr id="3" name="Notes Placeholder 2"/><p:cNvSpPr><a:spLocks noGrp="1"/>'
               '</p:cNvSpPr><p:nvPr><p:ph type="body" idx="1"/></p:nvPr></p:nvSpPr><p:spPr><a:xfrm>'
               '<a:off x="685800" y="5867400"/><a:ext cx="5486400" cy="4800600"/></a:xfrm><a:prstGeom prst="rect">'
               '<a:avLst/></a:prstGeom></p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="ar-SA"/>'
               '</a:p></p:txBody></p:sp>')


def _top(top, h, valign):
    """Top edge for a block of height h: explicit `top`, else 2.0 in, or centred in the content area."""
    if top is not None:
        return top
    if valign == "center":
        return CONTENT["top"] + max(0.0, (CONTENT["bottom"] - CONTENT["top"] - h) / 2)
    return 2.0


def _set_text_frame(tf, paras):
    txBody = tf._txBody
    for p in list(txBody.findall("{http://schemas.openxmlformats.org/drawingml/2006/main}p")):
        txBody.remove(p)
    for p in parse_xml(f"<a:txBody {NSDECL}>{''.join(paras)}</a:txBody>").findall(
            "{http://schemas.openxmlformats.org/drawingml/2006/main}p"):
        txBody.append(p)


def set_thumbnail(pptx_path, jpeg: bytes | None):
    """Replace the thumbnail embedded in the .pptx (docProps/thumbnail.jpeg, shown by Finder,
    Quick Look and file previews before the deck is opened). jpeg=None removes it."""
    import zipfile
    pptx_path = Path(pptx_path)
    tmp = pptx_path.with_suffix(".thumb.tmp")
    rel_re = re.compile(r'<Relationship [^>]*Target="/?docProps/thumbnail\.jpeg"[^>]*/>')
    with zipfile.ZipFile(pptx_path) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        names = zin.namelist()
        for n in names:
            if n == "docProps/thumbnail.jpeg":
                continue
            data = zin.read(n)
            if n == "_rels/.rels":
                x = rel_re.sub("", data.decode("utf-8"))
                if jpeg is not None:
                    x = x.replace("</Relationships>",
                                  '<Relationship Id="rIdThumb" Type="http://schemas.openxmlformats.org/'
                                  'package/2006/relationships/metadata/thumbnail" '
                                  'Target="docProps/thumbnail.jpeg"/></Relationships>')
                data = x.encode("utf-8")
            elif n == "[Content_Types].xml" and jpeg is not None:
                x = data.decode("utf-8")
                if 'Extension="jpeg"' not in x:
                    x = x.replace("<Default ", '<Default Extension="jpeg" ContentType="image/jpeg"/><Default ', 1)
                data = x.encode("utf-8")
            zout.writestr(zin.getinfo(n), data)
        if jpeg is not None:
            zout.writestr("docProps/thumbnail.jpeg", jpeg)
    tmp.replace(pptx_path)


class Deck:
    """A deck opened from the template starter (cover + closing + all template layouts,
    Markazi embedded, footer date automatic)."""

    def __init__(self, starter: str | Path = STARTER, signature: str | None = SIGNATURE):
        self.prs = Presentation(str(starter))
        self.signature = signature
        self._cover = self.prs.slides[0]
        self._closing = self.prs.slides[len(self.prs.slides) - 1]
        self._keep_closing = False
        self._added: list = []
        self._title = None
        self._subtitle = None
        self._layouts = {str(l.part.partname): l for m in self.prs.slide_masters for l in m.slide_layouts}

    # -- cover -----------------------------------------------------------
    def cover(self, title: str, subtitle=None, eyebrow: str | None = None, date: str | None = None,
              title_size: float | None = None):
        """Fill the cover. subtitle: str or list of lines (explicit line breaks).
        Layout: optional green eyebrow, white title, then subtitle and/or date, right-aligned."""
        s = self._cover
        self._title = title
        self._subtitle = " ".join(subtitle) if isinstance(subtitle, (list, tuple)) else subtitle
        title_ph = next(sh for sh in s.placeholders
                        if sh.placeholder_format.type in (PP_PLACEHOLDER.CENTER_TITLE, PP_PLACEHOLDER.TITLE))
        body_ph = next(sh for sh in s.placeholders if sh.placeholder_format.idx == 11)
        right, title_w = 12.57, 10.67
        size = title_size or (60 if measure(title, 60, "medium") <= title_w and len(title) <= 24 else 48)
        n_lines = len(wrap(title, size, title_w, "medium"))
        title_h = line_height(size) * n_lines
        title_bottom = 3.75
        title_ph.left, title_ph.width = Emu(emu(right - title_w)), Emu(emu(title_w))
        title_ph.top, title_ph.height = Emu(emu(title_bottom - title_h)), Emu(emu(title_h))
        _set_text(title_ph, P(title, size=size, color=None, weight="medium"),
                  body_pr='<a:bodyPr vert="horz" lIns="0" tIns="0" rIns="0" bIns="0" anchor="b"><a:noAutofit/></a:bodyPr>')
        if eyebrow:
            Slide(self, s).text(right - title_w, title_bottom - title_h - 0.50, title_w, 0.45,
                                P(eyebrow, size=24, color=GREEN, weight="medium"), anchor="b", name="Eyebrow")
        paras = []
        if subtitle:
            lines = [subtitle] if isinstance(subtitle, str) else list(subtitle)
            paras.append(P(lines, size=24, color=ON_DARK, weight="regular"))
        if date:
            paras.append(P(date, size=20 if subtitle else 24, color=WHITE, weight="medium",
                           space_before=8 if subtitle else None))
        if paras:
            sub_w = 7.4
            n_sub = sum(max(1, len(wrap(l, 24, sub_w))) for l in
                        ([subtitle] if isinstance(subtitle, str) else list(subtitle or []))) + (1 if date else 0)
            body_ph.left, body_ph.width = Emu(emu(right - sub_w)), Emu(emu(sub_w))
            body_ph.top, body_ph.height = Emu(emu(title_bottom + 0.11)), Emu(emu(line_height(24) * n_sub + 0.1))
            _set_text(body_ph, paras,
                      body_pr='<a:bodyPr lIns="0" tIns="0" rIns="0" bIns="0" anchor="t"><a:noAutofit/></a:bodyPr>')
        else:
            body_ph._element.getparent().remove(body_ph._element)
        return Slide(self, s)

    # -- content -----------------------------------------------------------
    def content(self, title: str) -> Slide:
        """New content slide on the template's 'Title Only' layout (gray background, title with
        the double-triangle marker, footer emblem). Title: one sentence, 34pt SemiBold, ≤ ~11 in."""
        slide = self.prs.slides.add_slide(self._layouts[LAYOUT_CONTENT])
        ph = slide.shapes.title
        _set_text(ph, P(title, size=None, color=None, weight="semibold"))
        self._added.append(slide)
        return Slide(self, slide)

    def custom(self, layout: int, title: str | None = None) -> Slide:
        """New slide on any template layout by number (see references/template-map.md).
        Untested layouts: render before relying on them."""
        slide = self.prs.slides.add_slide(self._layouts[f"/ppt/slideLayouts/slideLayout{layout}.xml"])
        if title and slide.shapes.title is not None:
            _set_text(slide.shapes.title, P(title, size=None, color=None, weight="semibold"))
        self._added.append(slide)
        return Slide(self, slide)

    # -- agenda / section divider ---------------------------------------------
    def agenda(self, items, highlight: int | None = None, title: str = "محتويات العرض") -> Slide:
        """Agenda on the navy-third layout: numbered frames sitting on a dotted line.
        highlight=i (0-based) greys out the other items, which turns the agenda into a
        section divider."""
        slide = self.prs.slides.add_slide(self._layouts[LAYOUT_AGENDA])
        _set_text(slide.shapes.title, P(title, size=44, color=None, weight="semibold"))
        s = Slide(self, slide)
        n = len(items)
        s.line(8.05, 0.01, 8.05, 7.5, color="A5A5A5", width=1.5, dash="sysDot", name="Agenda line")
        step = {1: 2.07, 2: 2.07, 3: 2.07, 4: 1.6, 5: 1.3}.get(n, 6.3 / n)
        frame = 0.93 if n <= 4 else 0.8
        size = 28 if n <= 4 else 24
        span = (n - 1) * step + frame
        y0 = (SLIDE_H - span) / 2
        for i, item in enumerate(items):
            on = highlight is None or highlight == i
            y = y0 + i * step
            s.box(8.05 - frame / 2, y, frame, frame, fill=WHITE, line="595959" if on else "D9D9D9",
                  line_w=0.75, radius=0.12,
                  paras=P(str(i + 1), size=32, color=NAVY if on else FAINT, weight="semibold", align="ctr", rtl=False),
                  anchor="ctr", inset=0, name=f"Agenda {i + 1} frame")
            s.text(0.52, y, 8.05 - frame / 2 - 0.15 - 0.52, frame,
                   P(item, size=size, color="002060" if on else FAINT, weight="semibold"),
                   anchor="ctr", name=f"Agenda {i + 1} text")
        self._added.append(slide)
        return s

    # -- closing -------------------------------------------------------------
    def closing(self, text: str | None = None) -> Slide:
        """Keep the template's closing slide ('شكراً لكم'), optionally with other text."""
        self._keep_closing = True
        if text:
            ph = self._closing.shapes.title
            _set_text(ph, P(text, size=None, color=None, weight="semibold"))
        return Slide(self, self._closing)

    # -- save ------------------------------------------------------------------
    def save(self, path: str | Path, validate: bool = True, notes: bool = False) -> Path:
        """Save the deck. The file's own title (what Finder, Quick Look and SharePoint show) is set
        from the cover title, the template's author fields are cleared, and the template's stale
        thumbnail (another deck's cover) is removed; render_mac() then embeds this deck's own cover
        as the thumbnail. Decks carry no speaker notes: every notes page is removed unless notes=True."""
        import datetime as _dt
        cp = self.prs.core_properties
        cp.title = self._title or ""
        cp.subject = self._subtitle or ""
        cp.author = ""
        cp.last_modified_by = ""
        cp.keywords = ""
        cp.revision = 1
        cp.created = cp.modified = _dt.datetime.now(_dt.timezone.utc).replace(tzinfo=None)
        if not notes:
            from pptx.opc.constants import RELATIONSHIP_TYPE as _RT
            for sl in self.prs.slides:
                for rId, rel in list(sl.part.rels.items()):
                    if rel.reltype == _RT.NOTES_SLIDE:
                        sl.part.drop_rel(rId)
        sldIdLst = self.prs.slides._sldIdLst
        by_part = {id(self.prs.part.related_part(s.rId)): s for s in sldIdLst}
        cover_id = by_part[id(self._cover.part)]
        closing_id = by_part[id(self._closing.part)]
        ordered = [cover_id] + [by_part[id(s.part)] for s in self._added]
        if self._keep_closing:
            ordered.append(closing_id)
        else:
            rId = closing_id.rId
            sldIdLst.remove(closing_id)
            self.prs.part.drop_rel(rId)
        for el in list(sldIdLst):
            sldIdLst.remove(el)
        for el in ordered:
            sldIdLst.append(el)
        if self.signature:
            for sl in self.prs.slides:
                if not any(sh.name == SIGNATURE_NAME for sh in sl.shapes):
                    Slide(self, sl).text(SLIDE_W - 0.35 - 2.2, SLIDE_H - 0.52, 2.2, 0.26,
                                         P(self.signature, size=10, color=FAINT, align="r"),
                                         anchor="ctr", name=SIGNATURE_NAME)
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        self.prs.save(str(path))
        set_thumbnail(path, None)
        if validate:
            v = Path("/mnt/skills/public/pptx/scripts/office/validate.py")
            if v.exists():
                r = subprocess.run(["python3", str(v), str(path), "--original", str(STARTER)],
                                   capture_output=True, text=True)
                print((r.stdout + r.stderr).strip().splitlines()[-1] if (r.stdout + r.stderr).strip() else "validated")
        return path


# ---------------------------------------------------------------- QA render
def install_fonts():
    """Make the four Markazi faces visible to LibreOffice (QA preview only)."""
    targets = [Path.home() / ".fonts"]
    if os.access("/usr/local/share/fonts", os.W_OK):
        targets.append(Path("/usr/local/share/fonts/sdaia-markazi"))
    for t in targets:
        t.mkdir(parents=True, exist_ok=True)
        for f in FONT_DIR.glob("*.ttf"):
            shutil.copy(f, t / f.name)
    subprocess.run(["fc-cache", "-f"], capture_output=True)


def render(pptx_path: str | Path, outdir: str | Path, dpi: int = 110) -> list[str]:
    """Convert the deck to JPEG slide images for visual QA (fonts installed first)."""
    install_fonts()
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    src = outdir / "qa.pptx"
    shutil.copy(pptx_path, src)
    wrapper = Path("/mnt/skills/public/pptx/scripts/office/soffice.py")
    cmd = (["python3", str(wrapper)] if wrapper.exists() else ["soffice"]) + [
        "--headless", "--convert-to", "pdf", "--outdir", str(outdir), str(src)]
    subprocess.run(cmd, capture_output=True, timeout=240)
    for old in outdir.glob("slide-*.jpg"):
        old.unlink()
    subprocess.run(["pdftoppm", "-jpeg", "-r", str(dpi), str(outdir / "qa.pdf"), str(outdir / "slide")],
                   capture_output=True)
    return sorted(str(p) for p in outdir.glob("slide-*.jpg"))
