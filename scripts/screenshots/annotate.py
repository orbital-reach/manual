"""Rings, arrows and labels on a screenshot, in the manual's look.

Amber (the numbered badges' #FFB300) with a near-black edge, so a mark
shows on the station's dark windows and on TurboWarp's white one alike.

    pic = Picture('raw/ops-welcome.png')           # and raw/ops-welcome.json
    pic.crop((0, 0, 1270, 330))
    pic.ring('block_code')
    pic.label('Press BLOCK CODE', near='block_code', side='below')
    pic.save('docs/operate/images/block-code-button.png')

A target is a box name from the json beside the raw picture (the capture
scripts write where each widget was), or (x0, y0, x1, y1), or a point
(x, y), all in the raw picture's pixels.

Sizes (text, lines, gaps) are in the pixels a reader sees: the manual
shows a picture about `display` (700) pixels wide whatever its own size,
so a 1600-pixel picture gets its marks drawn 1600/700 times bigger. A
picture the page shows smaller (`width="372"` in its link) is made with
display=372.
"""

import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

AMBER = (255, 179, 0, 255)
INK = (20, 19, 19, 255)
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
SUPER = 3                      # marks are drawn this many times larger, then shrunk
MAX_WIDTH = 1600               # HOW-TO-EDIT section 9: about 1500 px is plenty
DISPLAY = 700                  # about how wide the manual shows a full-width picture


class Picture:
    def __init__(self, png, boxes=None, display=DISPLAY, max_width=MAX_WIDTH):
        self.base = Image.open(png).convert('RGB')
        path = Path(boxes) if boxes else Path(png).with_suffix('.json')
        self.boxes = json.loads(path.read_text()) if path.exists() else {}
        self.ox = 0                 # raw x of the current picture's left edge
        self.oy = 0
        self.marks = []             # drawn on save, once the size is final
        self.display = display
        self.max_width = max_width

    def box(self, target, pad=0.0):
        """A target as (x0, y0, x1, y1) in the current picture's pixels."""
        if isinstance(target, str):
            if target not in self.boxes:
                raise KeyError(f'no box {target!r}; there are {sorted(self.boxes)}')
            x0, y0, x1, y1 = self.boxes[target]
        elif len(target) == 2:
            x0, y0 = x1, y1 = target
        else:
            x0, y0, x1, y1 = target
        return (x0 - self.ox - pad, y0 - self.oy - pad, x1 - self.ox + pad, y1 - self.oy + pad)

    def crop(self, target, margin=0):
        """Keep only `target`'s box and `margin` raw pixels round it."""
        assert not self.marks, 'crop before marking'
        x0, y0, x1, y1 = self.box(target)
        w, h = self.base.size
        box = (max(0, round(x0 - margin)), max(0, round(y0 - margin)),
               min(w, round(x1 + margin)), min(h, round(y1 + margin)))
        self.base = self.base.crop(box)
        self.ox += box[0]
        self.oy += box[1]

    # --- marks -----------------------------------------------------------------

    def ring(self, target, pad=5, width=2.5, radius=7):
        """A rounded box round `target`, `pad` display pixels out."""
        self.marks.append(('ring', target, pad, width, radius))

    def label(self, text, near=None, side='below', gap=24, at=None, to=None,
              size=14, ring=False):
        """Text in an amber box: centred on `at` (a raw point), or `gap`
        display pixels to the `side` of `near`'s box. An arrow goes to each
        of `to` (a target, or a list of them; default `near`), and with
        ring=True each of those is ringed too."""
        targets = to if to is not None else near
        if targets is None:
            targets = []
        elif isinstance(targets, str) or (isinstance(targets, tuple) and
                                          isinstance(targets[0], (int, float))):
            targets = [targets]
        self.marks.append(('label', text, near, side, gap, at, list(targets), size))
        if ring:
            for target in targets:
                self.ring(target)

    # --- drawing ---------------------------------------------------------------

    def save(self, path):
        w, h = self.base.size
        k = min(1.0, self.max_width / w)                 # raw -> saved
        out = (round(w * k), round(h * k))
        s = k * SUPER                                    # raw -> layer
        u = out[0] / self.display * SUPER                # display -> layer
        layer = Image.new('RGBA', (out[0] * SUPER, out[1] * SUPER), (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer)
        rings = [m for m in self.marks if m[0] == 'ring']
        labels = [m for m in self.marks if m[0] == 'label']

        # Rings, then arrows, then the labels on top: text is never crossed.
        for _, target, pad, width, radius in rings:
            x0, y0, x1, y1 = self._layer_box(target, s, pad * u)
            draw.rounded_rectangle((x0, y0, x1, y1), radius=radius * u, outline=INK,
                                   width=round((width + 2) * u))
            draw.rounded_rectangle((x0 + u, y0 + u, x1 - u, y1 - u), radius=radius * u,
                                   outline=AMBER, width=round(width * u))
        placed = []
        for _, text, near, side, gap, at, targets, size in labels:
            font = ImageFont.truetype(FONT, round(size * u))
            spacing = round(3 * u)
            tb = draw.multiline_textbbox((0, 0), text, font=font, spacing=spacing,
                                         align='center')
            pw, ph = (tb[2] - tb[0]) + 2 * 8 * u, (tb[3] - tb[1]) + 2 * 5 * u
            if at is not None:
                cx, cy = self._layer_box(at, s, 0)[:2]
            else:
                nb = self._layer_box(near, s, 0)
                cx, cy = (nb[0] + nb[2]) / 2, (nb[1] + nb[3]) / 2
                g = gap * u
                if side == 'right':
                    cx = nb[2] + g + pw / 2
                elif side == 'left':
                    cx = nb[0] - g - pw / 2
                elif side == 'above':
                    cy = nb[1] - g - ph / 2
                elif side == 'below':
                    cy = nb[3] + g + ph / 2
                else:
                    raise ValueError(side)
            margin = 4 * u
            cx = min(max(cx, pw / 2 + margin), layer.size[0] - pw / 2 - margin)
            cy = min(max(cy, ph / 2 + margin), layer.size[1] - ph / 2 - margin)
            rect = (cx - pw / 2, cy - ph / 2, cx + pw / 2, cy + ph / 2)
            placed.append((rect, text, font, tb, spacing))
            for target in targets:
                tbox = self._layer_box(target, s, 9 * u)
                end = _toward_box((cx, cy), tbox)
                begin = _toward_box(end, rect)
                _arrow(draw, begin, end, 2.5 * u)
        for rect, text, font, tb, spacing in placed:
            draw.rounded_rectangle(rect, radius=6 * u, fill=AMBER, outline=INK,
                                   width=round(1.6 * u))
            draw.multiline_text((rect[0] + 8 * u - tb[0], rect[1] + 5 * u - tb[1]), text,
                                font=font, fill=INK, spacing=spacing, align='center')
        layer = layer.resize(out, Image.LANCZOS)
        picture = self.base.resize(out, Image.LANCZOS) if out != self.base.size else self.base
        picture = picture.convert('RGBA')
        picture.alpha_composite(layer)
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        # 256 colours, about a quarter of the size (nine pictures, 2.3 MB to
        # 556 KB, 2026-12-05): every picture goes into the
        # repo and the station's offline copy. Octree, measured 2026-12-05 on
        # three captures: mean error 1.2-2.8 of 255 a channel. MEDIANCUT
        # turned SHUT DOWN's red tan (11.3 on that button, octree 2.3), and
        # LIBIMAGEQUANT, in this Pillow, saved an empty picture.
        picture = picture.convert('RGB').quantize(256, method=Image.Quantize.FASTOCTREE,
                                                  dither=Image.Dither.NONE)
        picture.save(path, optimize=True)
        print('saved', path, out)
        return out

    def _layer_box(self, target, s, pad_layer):
        x0, y0, x1, y1 = self.box(target)
        return (x0 * s - pad_layer, y0 * s - pad_layer, x1 * s + pad_layer, y1 * s + pad_layer)


def _toward_box(point, box):
    """Where the line from `point` to `box`'s centre crosses `box`'s edge."""
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = point[0] - cx, point[1] - cy
    if dx == 0 and dy == 0:
        return (cx, cy)
    hw, hh = max((x1 - x0) / 2, 1e-6), max((y1 - y0) / 2, 1e-6)
    t = min(hw / abs(dx) if dx else math.inf, hh / abs(dy) if dy else math.inf, 1.0)
    return (cx + dx * t, cy + dy * t)


def _arrow(draw, start, end, width):
    """A line with a filled head at `end`, edged in INK."""
    (x0, y0), (x1, y1) = start, end
    length = math.hypot(x1 - x0, y1 - y0)
    if length < width * 6:
        return
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    head, half = width * 4.0, width * 2.4
    base = (x1 - ux * head, y1 - uy * head)
    tip = [(x1, y1), (base[0] - uy * half, base[1] + ux * half),
           (base[0] + uy * half, base[1] - ux * half)]
    edge = width * 0.8
    out = [(x1 + ux * edge * 1.6, y1 + uy * edge * 1.6),
           (base[0] - uy * (half + edge) - ux * edge, base[1] + ux * (half + edge) - uy * edge),
           (base[0] + uy * (half + edge) - ux * edge, base[1] - ux * (half + edge) - uy * edge)]
    draw.line((start, base), fill=INK, width=round(width + 2 * edge))
    draw.polygon(out, fill=INK)
    draw.line((start, base), fill=AMBER, width=round(width))
    draw.polygon(tip, fill=AMBER)
