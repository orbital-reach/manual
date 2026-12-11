#!/usr/bin/env python3
"""Write the control panel's schematic, as built, as a KiCad project.

    scripts/panel_schematic.py --symbols /usr/share/kicad/symbols --kicad-cli kicad-cli
    scripts/panel_schematic.py --symbols-from docs/hardware/control-panel-schematic --kicad-cli kicad-cli

writes docs/hardware/control-panel-schematic/: control-panel.kicad_pro and
its five pages (.kicad_sch), in KiCad 7's format, which KiCad 7 or later
opens. With --kicad-cli it then has KiCad export the netlist, checks it
against the tables below, and only if they agree exports
control-panel-schematic.pdf beside them and one SVG per page into
docs/hardware/images/.

--symbols needs KiCad 7's own symbol libraries: kicadlib reads their
layout, and KiCad 8 and later lay theirs out differently. --symbols-from
takes the symbols instead from the schematic already drawn, which holds
every symbol it uses as KiCad 7 wrote it. KiCad 7.0 exported the first
version (2026-12-06); KiCad 10.0's kicad-cli the second (2026-12-11),
from the symbols of the first.

This script drew both versions. Once the schematic has been edited in
KiCad, edit it there and export from KiCad: running this again overwrites
the KiCad files.

Sources: the panel builders' hand drawing (2026-11-21), corrected by what
the project's engineering notes (arm_ws docs/control-panel.md) measured on
the panel up to 2026-12-04, and the station's map of it (panel.yaml). The
second version adds, from the builders' KiCad drawing (revision 4,
2026-12-10): the fuse's rating, GPIO 18 to every 74HC595's ~OE with its
10 kOhm pull-up (the hand drawing had ~OE on GND), the MAX7219s' 68 kOhm
ISET resistors, which of the encoder's pins is CLK, the ADC's ADDR on GND
(the hand drawing does not show ADDR), and the 74HCT125's unused fourth
gate, its ~OE and input on GND (the hand drawing had its ~OE on +5 V).
Every connection is in the tables below, and check_netlist() compares them
with the netlist KiCad makes from the drawn schematic.
"""
import argparse
import json
import math
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import uuid as uuidlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kicadlib import Library  # noqa: E402

PROJECT = 'control-panel'
REPO = Path(__file__).resolve().parent.parent
OUT = REPO / 'docs' / 'hardware' / 'control-panel-schematic'
IMAGES = REPO / 'docs' / 'hardware' / 'images'
PDF = 'control-panel-schematic.pdf'
SHEET_SVG = ['control-panel-sheet-1-overview.svg', 'control-panel-sheet-2-input-board.svg',
             'control-panel-sheet-3-controls.svg', 'control-panel-sheet-4-lights.svg',
             'control-panel-sheet-5-displays.svg']
DATE = '2026-12-11'
REV = '2'
NS = uuidlib.UUID('5b0d6c1e-6a39-4c55-9a5e-0d3c6e9b7a11')
POWER_NETS = {'+3V3', '+5V', '+12V', 'GND'}
FONT = '(effects (font (size 1.27 1.27))'


def g(v):
    """v on KiCad's 1.27 mm grid."""
    return round(round(v / 1.27) * 1.27, 4)


def fmt(v):
    s = f'{v:.4f}'.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def q(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n') + '"'


# ---------------------------------------------------------------------------
# the panel, as tables
# ---------------------------------------------------------------------------

# 74HC165 input letters (the datasheet's: A is pin 11, E is pin 3), KiCad's names
IN_PINS = {'A': '11', 'B': '12', 'C': '13', 'D': '14', 'E': '3', 'F': '4', 'G': '5', 'H': '6'}
# 74HC595 outputs
OUT_PINS = {'QA': '15', 'QB': '1', 'QC': '2', 'QD': '3', 'QE': '4', 'QF': '5', 'QG': '6', 'QH': '7'}
# the builders' drawing: each ULN2803's input pin, from its 595's output ("ULN is upside down on board")
ULN_FROM = {'1': 'QA', '2': 'QH', '3': 'QG', '4': 'QF', '5': 'QE', '6': 'QD', '7': 'QC', '8': 'QB'}

# the panel's parts: number, printed name, kind, inputs (panel.yaml, 2026-12-04)
CONTROLS = [
    ('2', 'MONITORS', 'toggle', ['IR5.G']),
    ('3', 'CAMERA', 'toggle', ['IR5.E']),
    ('4', 'LIGHTS', 'toggle', ['IR4.H']),
    ('5', 'CONTROL ARM', 'toggle', ['IR5.F']),
    ('6', 'INPUT', 'toggle', ['IR5.H']),
    ('7', 'OPEN GRIPPER', 'button', ['IR1.F']),
    ('8', 'CLOSE GRIPPER', 'button', ['IR1.G']),
    ('9', 'FORWARD', 'button', ['IR1.H']),
    ('10', 'BACK', 'button', ['IR1.E']),
    ('11', 'GO HOME', 'button', ['IR3.G']),
    ('12', 'GO REST', 'button', ['IR3.F']),
    ('13', 'SWITCH JOINT', 'button', ['IR3.H']),
    ('14', 'HELP', 'button', ['IR3.E']),
    ('15', 'TURN LEFT', 'button', ['IR4.G']),
    ('16', 'TURN RIGHT', 'button', ['IR4.F']),
    ('17', 'ARM POSITION', 'knob', ['IR5.B', 'IR5.C']),          # left, right
    ('18', 'CONTROL MODE', 'knob', ['IR5.A', 'IR5.D']),
    ('19', 'ROTATE', 'encoder', ['IR1.B', 'IR1.C']),             # changes first clockwise, then
    ('20', 'BIG MOVE', 'stick', ['IR2.C', 'IR2.D', 'IR2.A', 'IR2.B']),    # up, down, left, right
    ('21', 'SMALL MOVE', 'stick', ['IR4.D', 'IR4.C', 'IR4.B', 'IR4.A']),
    ('22', 'TILT/TURN', 'stick', ['IR3.D', 'IR3.C', 'IR3.B', 'IR3.A']),
]
SLIDERS = [('23', 'AUDIO', 'A2'), ('24', 'SPEED', 'A0'), ('25', 'LIGHTS', 'A1')]

# the lights: net name, printed or panel name, chip output (panel.yaml, measured 2026-12-04)
LIGHTS = [
    ('LIGHT_A', 'A  COMPUTER', 'OR2.QA'), ('LIGHT_B', 'B  CAMERA', 'OR2.QF'),
    ('LIGHT_C', 'C  ARM', 'OR1.QG'), ('LIGHT_D', 'D  ENCLOSURE', 'OR2.QG'),
    ('LIGHT_E', 'E  HELP', 'OR3.QB'),
    ('LIGHT_F', 'F  beside switch 2', 'OR1.QA'), ('LIGHT_G', 'G  beside switch 3', 'OR2.QE'),
    ('LIGHT_H', 'H  beside switch 4', 'OR3.QE'), ('LIGHT_I', 'I  beside switch 5', 'OR3.QD'),
    ('LIGHT_J', 'J  beside switch 6', 'OR3.QC'),
    ('LIGHT_7', 'in button 7  OPEN GRIPPER', 'OR1.QB'), ('LIGHT_8', 'in button 8  CLOSE GRIPPER', 'OR1.QC'),
    ('LIGHT_9', 'in button 9  FORWARD', 'OR1.QD'), ('LIGHT_10', 'in button 10  BACK', 'OR1.QE'),
    ('LIGHT_11', 'in button 11  GO HOME', 'OR1.QF'), ('LIGHT_12', 'in button 12  GO REST', 'OR1.QH'),
    ('LIGHT_13', 'in button 13  SWITCH JOINT', 'OR2.QD'), ('LIGHT_14', 'in button 14  HELP', 'OR2.QC'),
    ('LIGHT_17', 'in knob 17  ARM POSITION', 'OR2.QH'), ('LIGHT_18', 'in knob 18  CONTROL MODE', 'OR2.QB'),
]

# the displays: chip, display letter, printed name
DISPLAYS = [('MAX1', 'M', 'SPEED'), ('MAX2', 'L', 'PERIOD IN MISSION'), ('MAX3', 'K', 'CURRENT TIME')]
# MAX7219 pin -> the display's pin (CC56-12EWA numbering), from the builders' drawing
MAX_TO_DISPLAY = {'2': '12', '11': '9', '6': '8', '7': '6',            # DIG 0-3 -> the digits' cathodes
                  '14': '11', '16': '7', '20': '4', '23': '2',         # SEG A, B, C, D
                  '21': '1', '15': '10', '17': '5', '22': '3'}          # SEG E, F, G, DP
DISPLAY_NET = {'12': 'D1', '9': 'D2', '8': 'D3', '6': 'D4', '11': 'a', '7': 'b', '4': 'c', '2': 'd',
               '1': 'e', '10': 'f', '5': 'g', '3': 'dp'}
# the screw terminals on the output board, per display: terminal pin -> display pin
TERMINAL_8 = ['12', '8', '6', '9', '2', '3', '1', '4']
TERMINAL_4 = ['5', '7', '10', '11']

# ---------------------------------------------------------------------------
# custom symbols
# ---------------------------------------------------------------------------


def custom_symbol(lib_id, ref, value, width, height, left, right, top=(), bottom=(), graphics=''):
    """A rectangle with pins: each side a list of (number, name, type)."""
    name = lib_id.split(':')[1]
    hw, hh = width / 2, height / 2
    pins = []

    def pin(t, x, y, a, n, nm):
        pins.append(f'      (pin {t} line (at {fmt(x)} {fmt(y)} {a}) (length 2.54)\n'
                    f'        (name {q(nm)} {FONT}))\n        (number {q(n)} {FONT}))\n      )')
    for i, (n, nm, t) in enumerate(left):
        pin(t, -hw - 2.54, hh - 2.54 * (i + 1), 0, n, nm)
    for i, (n, nm, t) in enumerate(right):
        pin(t, hw + 2.54, hh - 2.54 * (i + 1), 180, n, nm)
    for i, (n, nm, t) in enumerate(top):
        pin(t, (i - (len(top) - 1) / 2) * 5.08, hh + 2.54, 270, n, nm)
    for i, (n, nm, t) in enumerate(bottom):
        pin(t, (i - (len(bottom) - 1) / 2) * 5.08, -hh - 2.54, 90, n, nm)
    return (f'  (symbol {q(lib_id)} (pin_names (offset 1.016)) (in_bom yes) (on_board yes)\n'
            f'    (property "Reference" {q(ref)} (at {fmt(-hw)} {fmt(hh + 1.27)} 0)\n      {FONT} (justify left))\n    )\n'
            f'    (property "Value" {q(value)} (at {fmt(-hw)} {fmt(-hh - 1.27)} 0)\n      {FONT} (justify left))\n    )\n'
            f'    (property "Footprint" "" (at 0 0 0)\n      {FONT} hide)\n    )\n'
            f'    (property "Datasheet" "" (at 0 0 0)\n      {FONT} hide)\n    )\n'
            f'    (symbol "{name}_0_1"\n'
            f'      (rectangle (start {fmt(-hw)} {fmt(hh)}) (end {fmt(hw)} {fmt(-hh)})\n'
            f'        (stroke (width 0.254) (type default))\n        (fill (type background))\n      )\n{graphics}'
            f'    )\n'
            f'    (symbol "{name}_1_1"\n' + '\n'.join(pins) + '\n    )\n  )')


CUSTOM = {
    'Panel:ADS1115_Breakout': custom_symbol(
        'Panel:ADS1115_Breakout', 'U', 'ADS1115 breakout', 12.7, 20.32,
        left=[('3', 'SCL', 'input'), ('4', 'SDA', 'bidirectional'), ('5', 'ADDR', 'input'), ('6', 'ALRT', 'output')],
        right=[('7', 'A0', 'input'), ('8', 'A1', 'input'), ('9', 'A2', 'input'), ('10', 'A3', 'input')],
        top=[('1', 'VDD', 'power_in')], bottom=[('2', 'GND', 'power_in')]),
    'Panel:Encoder_Module': custom_symbol(
        'Panel:Encoder_Module', 'ENC', 'Rotary encoder module', 12.7, 15.24,
        left=[], right=[('1', 'CLK', 'output'), ('2', 'DT', 'output'), ('3', 'SW', 'output')],
        top=[('4', '+', 'power_in')], bottom=[('5', 'GND', 'power_in')]),
    'Panel:Joystick_4': custom_symbol(
        'Panel:Joystick_4', 'JS', 'Joystick, 4 switches', 12.7, 20.32,
        left=[], right=[('5', 'UP', 'passive'), ('4', 'DOWN', 'passive'), ('2', 'LEFT', 'passive'),
                        ('3', 'RIGHT', 'passive')], bottom=[('1', 'COM', 'passive')]),
}

# ---------------------------------------------------------------------------
# drawing
# ---------------------------------------------------------------------------


def rotate(x, y, rot):
    """A screen vector (y down) turned anticlockwise on screen by rot degrees."""
    r = math.radians(rot)
    c, s = round(math.cos(r), 9), round(math.sin(r), 9)
    return (x * c + y * s, -x * s + y * c)


class Placed:
    def __init__(self, sheet, lib_id, ref, x, y, rot, unit):
        self.sheet, self.lib_id, self.ref, self.x, self.y, self.rot, self.unit = sheet, lib_id, ref, x, y, rot, unit

    def pin(self, number):
        """(x, y, (dx, dy)) of a pin's end, and the direction away from the symbol."""
        for unit, n, name, px, py, a, length, t in self.sheet.lib.pins(self.lib_id):
            if n == number and unit in (0, self.unit):
                ox, oy = rotate(px, -py, self.rot)
                a_out = math.radians(a + 180)
                dx, dy = rotate(math.cos(a_out), -math.sin(a_out), self.rot)
                return (round(self.x + ox, 4), round(self.y + oy, 4), (round(dx), round(dy)))
        raise KeyError(f'{self.ref} has no pin {number} in unit {self.unit}')


class Sheet:
    def __init__(self, project, name, filename, title, paper='A3', page=1):
        self.project, self.lib = project, project.lib
        self.name, self.filename, self.title, self.paper, self.page = name, filename, title, paper, page
        self.uuid = str(uuidlib.uuid5(NS, filename))
        self.block_uuid = str(uuidlib.uuid5(NS, 'sheet-block/' + filename))
        self.items, self.used, self.placed = [], set(), []
        self.n = 0

    def uid(self, kind):
        self.n += 1
        return str(uuidlib.uuid5(NS, f'{self.filename}/{kind}/{self.n}'))

    def path(self):
        root = self.project.root
        return f'/{root.uuid}' if self is root else f'/{root.uuid}/{self.block_uuid}'

    # -- primitives
    def wire(self, *pts):
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            self.items.append(f'  (wire (pts (xy {fmt(x1)} {fmt(y1)}) (xy {fmt(x2)} {fmt(y2)}))\n'
                              f'    (stroke (width 0) (type default))\n    (uuid {self.uid("wire")})\n  )')

    def junction(self, x, y):
        self.items.append(f'  (junction (at {fmt(x)} {fmt(y)}) (diameter 0) (color 0 0 0 0)\n    (uuid {self.uid("junction")})\n  )')

    def nc(self, x, y):
        self.items.append(f'  (no_connect (at {fmt(x)} {fmt(y)}) (uuid {self.uid("nc")}))')

    def text(self, s, x, y, size=1.27, bold=False, justify='left top'):
        b = ' bold' if bold else ''
        self.items.append(f'  (text {q(s)} (at {fmt(x)} {fmt(y)} 0)\n'
                          f'    (effects (font (size {fmt(size)} {fmt(size)}){b}) (justify {justify}))\n    (uuid {self.uid("text")})\n  )')

    def box(self, x1, y1, x2, y2, title=None):
        self.items.append(f'  (rectangle (start {fmt(x1)} {fmt(y1)}) (end {fmt(x2)} {fmt(y2)})\n'
                          f'    (stroke (width 0) (type dash) (color 120 120 120 1))\n    (fill (type none))\n    (uuid {self.uid("rect")})\n  )')
        if title:
            self.text(title, x1 + 1.27, y1 - 1.27, size=1.778, bold=True, justify='left bottom')

    def label(self, net, x, y, d, glob=False, shape='bidirectional'):
        angle = {(1, 0): 0, (-1, 0): 180, (0, -1): 90, (0, 1): 270}[d]
        just = 'left' if angle in (0, 90) else 'right'
        if glob:
            self.items.append(f'  (global_label {q(net)} (shape {shape}) (at {fmt(x)} {fmt(y)} {angle}) (fields_autoplaced)\n'
                              f'    {FONT} (justify {just}))\n    (uuid {self.uid("glabel")})\n'
                              f'    (property "Intersheetrefs" "${{INTERSHEET_REFS}}" (at {fmt(x)} {fmt(y)} 0)\n'
                              f'      {FONT} (justify {just}) hide)\n    )\n  )')
        else:
            self.items.append(f'  (label {q(net)} (at {fmt(x)} {fmt(y)} {angle}) (fields_autoplaced)\n'
                              f'    {FONT} (justify {just} bottom))\n    (uuid {self.uid("label")})\n  )')

    def symbol(self, lib_id, ref, value, x, y, rot=0, unit=1, ref_at=None, value_at=None, hide_ref=False,
               hide_value=False, note=None):
        """Place a symbol. ref_at / value_at: (x, y, justify) on the sheet, or None to work one out."""
        self.used.add(lib_id)
        x, y = g(x), g(y)
        p = Placed(self, lib_id, ref, x, y, rot, unit)
        self.placed.append(p)
        body = self.lib.body(lib_id, unit)
        if body:
            corners = [rotate(bx, -by, rot) for bx in (body[0], body[2]) for by in (body[1], body[3])]
            xs, ys = [x + c[0] for c in corners], [y + c[1] for c in corners]
        else:
            xs, ys = [x - 2.54, x + 2.54], [y - 2.54, y + 2.54]
        if ref_at is None:
            ref_at = (max(xs) + 1.27, min(ys) - 1.27, 'left')
        if value_at is None:
            value_at = (max(xs) + 1.27, max(ys) + 2.54, 'left')

        def prop(k, v, at, hide):
            h = ' hide' if hide else ''
            j = '' if at[2] == 'center' else f' (justify {at[2]})'
            fa = 90 if rot in (90, 270) else 0
            return (f'    (property {q(k)} {q(v)} (at {fmt(at[0])} {fmt(at[1])} {fa})\n'
                    f'      {FONT}{j}{h})\n    )')
        pins = sorted({n for u, n, *_ in self.lib.pins(lib_id) if u in (0, unit)}, key=lambda s: (len(s), s))
        props = [prop('Reference', ref, ref_at, hide_ref), prop('Value', value, value_at, hide_value),
                 prop('Footprint', '', (x, y, 'left'), True), prop('Datasheet', '', (x, y, 'left'), True)]
        if note:
            props.append(prop('Note', note, (x, y, 'left'), True))
        self.items.append(
            f'  (symbol (lib_id {q(lib_id)}) (at {fmt(x)} {fmt(y)} {rot}) (unit {unit})\n'
            f'    (in_bom yes) (on_board yes) (dnp no)\n    (uuid {self.uid("sym")})\n' + '\n'.join(props) + '\n' +
            ''.join(f'    (pin {q(n)} (uuid {self.uid("pin")}))\n' for n in pins) +
            f'    (instances\n      (project {q(PROJECT)}\n        (path {q(self.path())} (reference {q(ref)}) (unit {unit}))\n      )\n    )\n  )')
        return p

    def power(self, net, x, y, d):
        """A power symbol whose pin is at (x, y), its body pointing d."""
        lib_id = 'power:' + net
        up_rot = {(0, -1): 0, (0, 1): 180, (-1, 0): 90, (1, 0): 270}
        down_rot = {(0, 1): 0, (0, -1): 180, (-1, 0): 270, (1, 0): 90}
        rot = (down_rot if net == 'GND' else up_rot)[d]
        if d[1]:
            at = (x, y + d[1] * (5.08 if d[1] > 0 else 3.81), 'center')
        else:
            # centred: a turned symbol turns its fields' left and right too
            at = (x + d[0] * (3.81 + 0.7 * 1.27 * len(net)), y, 'center')
        self.project.pwr += 1
        return self.symbol(lib_id, f'#PWR{self.project.pwr:03d}', net, x, y, rot,
                           ref_at=(x, y, 'left'), value_at=at, hide_ref=True)

    def flag(self, net, x, y, d):
        """A PWR_FLAG on a net, with that net's power symbol, at (x, y)."""
        self.power(net, x, y, d)
        self.project.flg += 1
        self.symbol('power:PWR_FLAG', f'#FLG{self.project.flg:02d}', 'PWR_FLAG', x, y,
                    {(0, 1): 180, (0, -1): 0, (-1, 0): 90, (1, 0): 270}[(-d[0], -d[1])],
                    ref_at=(x, y, 'left'), hide_ref=True,
                    value_at=(x - d[0] * 6.35, y - d[1] * 6.35 + (0.635 if d[1] == 0 else 0),
                              {(1, 0): 'right', (-1, 0): 'left'}.get(d, 'center')))

    # -- connecting a pin
    def to(self, placed, pin, net, stub=2.54, glob=None, shape='bidirectional', pdir=None):
        """Connect a pin to a net: a power symbol, a label, or (net None) a no-connect flag."""
        x, y, d = placed.pin(pin)
        self.project.intent.setdefault((placed.ref, pin), net)
        if net is None:
            self.nc(x, y)
            return
        if net in POWER_NETS:
            if stub:
                ex, ey = x + d[0] * stub, y + d[1] * stub
                self.wire((x, y), (ex, ey))
                x, y = ex, ey
            self.power(net, x, y, pdir or d)
            return
        ex, ey = x + d[0] * stub, y + d[1] * stub
        if stub:
            self.wire((x, y), (ex, ey))
        if glob is None:
            glob = net in self.project.global_nets
        self.label(net, ex, ey, d, glob=glob, shape=shape)

    def render(self):
        libs = '\n'.join(self.lib.flat(lid) if not lid.startswith('Panel:') else CUSTOM[lid]
                         for lid in sorted(self.used))
        libs = '\n'.join('  ' + line if line else line for line in libs.split('\n'))
        root = self.project.root
        title = (f'  (title_block\n    (title {q(self.title)})\n    (date {q(DATE)})\n    (rev {q(REV)})\n'
                 f'    (company "Orbital Reach: the control panel, as built")\n'
                 f'    (comment 1 "From the panel builders\' drawings and the panel as tested to 2026-12-04")\n'
                 f'    (comment 2 "Drawn by scripts/panel_schematic.py in the manual\'s repository")\n  )')
        out = ['(kicad_sch (version 20230121) (generator eeschema)\n', f'  (uuid {self.uuid})\n',
               f'  (paper {q(self.paper)})\n', title + '\n', f'  (lib_symbols\n{libs}\n  )\n']
        out += [i + '\n' for i in self.items]
        if self is root:
            for i, s in enumerate(self.project.sheets[1:]):
                out.append(s.sheet_block() + '\n')
            out.append('  (sheet_instances\n    (path "/" (page "1"))\n  )\n')
        out.append(')\n')
        return ''.join(out)

    def sheet_block(self):
        x, y, w, h = self.at
        root = self.project.root
        return (f'  (sheet (at {fmt(x)} {fmt(y)}) (size {fmt(w)} {fmt(h)}) (fields_autoplaced)\n'
                f'    (stroke (width 0.1524) (type solid))\n    (fill (color 0 0 0 0.0000))\n'
                f'    (uuid {self.block_uuid})\n'
                f'    (property "Sheetname" {q(self.name)} (at {fmt(x)} {fmt(y - 0.7116)} 0)\n'
                f'      (effects (font (size 1.524 1.524) bold) (justify left bottom))\n    )\n'
                f'    (property "Sheetfile" {q(self.filename)} (at {fmt(x)} {fmt(y + h + 0.5874)} 0)\n'
                f'      {FONT} (justify left top))\n    )\n'
                f'    (instances\n      (project {q(PROJECT)}\n        (path "/{root.uuid}" (page "{self.page}"))\n      )\n    )\n  )')


class Project:
    def __init__(self, lib):
        self.lib = lib
        self.sheets = []
        self.intent = {}
        self.pwr = 0
        self.flg = 0
        self.global_nets = set()

    def sheet(self, *a, **k):
        s = Sheet(self, *a, page=len(self.sheets) + 1, **k)
        self.sheets.append(s)
        return s

    @property
    def root(self):
        return self.sheets[0]


# ---------------------------------------------------------------------------
# the sheets
# ---------------------------------------------------------------------------

PI_GPIO = {  # Pi header pin -> net
    '5': 'SW1_POWER', '11': 'OUT_DATA', '12': 'OUT_EN', '13': 'OUT_CLK', '15': 'OUT_LATCH',
    '16': 'IN_LOAD', '18': 'IN_DATA', '22': 'IN_CLK', '19': 'DISP_DATA', '23': 'DISP_CLK',
    '24': 'DISP_LOAD', '38': 'ADC_SCL', '40': 'ADC_SDA',
}
GLOBAL = {'OUT_DATA', 'OUT_CLK', 'OUT_LATCH', 'OUT_EN', 'IN_LOAD', 'IN_DATA', 'IN_CLK', 'DISP_DATA',
          'DISP_CLK', 'DISP_LOAD', 'ADC_SCL', 'ADC_SDA', 'SLIDER_AUDIO', 'SLIDER_SPEED', 'SLIDER_LIGHTS'} | {
    f'IR{c}.{p}' for c in range(1, 6) for p in 'ABCDEFGH'}


SHEET_NOTES = ['The five 74HC165s that read the switches,\nbuttons, knobs and sticks; their 40 pull-ups;\nand the ADC that reads the sliders',
               'Every switch, button, knob, stick and\nslider on the faceplate',
               'Three 74HC595s, each with a ULN2803A,\nand the 20 lights',
               'The 74HCT125, the three MAX7219s and\nthe three displays']


def heading(s, title, sub):
    s.text(title, 20.32, 20.32, size=2.54, bold=True, justify='left bottom')
    s.text(sub, 20.32, 24.13)


def overview(s):
    heading(s, 'Control panel, as built',
            "The panel's own computer, a Raspberry Pi 3 B+, reads the panel through two hand-soldered boards, an input board and an output board.\n"
            'Each page after this one is one part of them. Names in boxes (global labels) join the pages; a power symbol joins every point of its supply.')
    # the Pi
    s.box(40.64, 43.18, 205.74, 177.8, "Raspberry Pi 3 B+ (the panel's computer)")
    pi = s.symbol('Connector:Raspberry_Pi_2_3', 'U1', 'Raspberry Pi 3 B+', 120.65, 110.49)
    for pin, net in PI_GPIO.items():
        if net != 'SW1_POWER':
            s.to(pi, pin, net, stub=5.08, shape='input' if net == 'IN_DATA' else 'output')
    for pins, net in ((('1', '17'), '+3V3'), (('2', '4'), '+5V'),
                      (('6', '9', '14', '20', '25', '30', '34', '39'), 'GND')):
        for pin in pins:
            s.project.intent[('U1', pin)] = net
    s.to(pi, '1', '+3V3')
    s.to(pi, '2', '+5V')
    s.to(pi, '6', 'GND')
    for n in range(1, 41):
        if ('U1', str(n)) not in s.project.intent and str(n) not in PI_GPIO:
            s.to(pi, str(n), None)
    # switch 1, on GPIO 3 (pin 5)
    x, y, d = pi.pin('5')
    s.project.intent[('U1', '5')] = 'SW1_POWER'
    s.wire((x, y), (x + 12.7, y))
    sw = s.symbol('Switch:SW_SPST', 'SW1', '1  OFF / ON', x + 17.78, y, ref_at=(x + 17.78, y - 7.62, 'center'),
                  value_at=(x + 17.78, y - 5.08, 'center'))
    s.project.intent[('SW1', '1')] = 'SW1_POWER'
    s.to(sw, '2', 'GND', pdir=(0, 1))
    s.text('Switch 1: GPIO 3 (pin 5) to GND.\nPin 5 alone wakes a halted Pi.', x + 10.16, y + 8.89)
    s.text('The ADC is on a second I2C bus, set in /boot/config.txt:\n'
           'dtoverlay=i2c-gpio,bus=3,i2c_gpio_sda=21,i2c_gpio_scl=20', 45.72, 156.21)
    s.text("GPIO 18 (OUT_EN): the lights' enable, to ~OE of every 74HC595,\n"
           'with a 10 kOhm pull-up to 3.3 V (page 4).', 45.72, 166.37)
    # power
    s.box(220.98, 43.18, 410.21, 137.16, 'Power')
    j = s.symbol('Connector:Screw_Terminal_01x02', 'J1', '12 V in', 236.22, 59.69, rot=180,
                 ref_at=(236.22, 53.34, 'center'), value_at=(229.87, 59.69, 'center'))
    (x1, y1, _), (x2, y2, _) = j.pin('2'), j.pin('1')            # 12V+ above, 12V- below
    f = s.symbol('Device:Fuse', 'F1', '3 A slow-blow', x1 + 11.43, y1, rot=90, ref_at=(x1 + 11.43, y1 - 2.54, 'center'),
                 value_at=(x1 + 13.97, y1 + 3.81, 'center'))       # clear of J1's GND symbol
    fl, fr = sorted([('1', f.pin('1')), ('2', f.pin('2'))], key=lambda p: p[1][0])
    s.wire((x1, y1), fl[1][:2])
    s.project.intent[('J1', '2')] = 'V12_IN'
    s.project.intent[('F1', fl[0])] = 'V12_IN'
    s.project.intent[('F1', fr[0])] = '+12V'
    s.wire(fr[1][:2], (fr[1][0] + 5.08, fr[1][1]))
    s.power('+12V', fr[1][0] + 5.08, fr[1][1], (0, -1))
    s.project.intent[('J1', '1')] = 'GND'
    s.wire((x2, y2), (x2 + 2.54, y2))
    s.power('GND', x2 + 2.54, y2, (0, 1))
    s.text("J1: a screw terminal on the output board, for the panel's 12 V cable. The cable's other end joins the lights'\n"
           'own 12 V supply at a barrel-jack connector, and the supply plugs into surge protector A under the control station.\n'
           "12 V feeds the panel's lights only, through F1, a 3 A slow-blow glass fuse, 5 x 20 mm. 12 V- is joined to GND.",
           226.06, 72.39)
    s.text("+5 V and +3.3 V come from the Pi's own pins (5 V: pins 2 and 4; 3.3 V: pins 1 and 17). The Pi itself is\n"
           'powered by its own 5 V supply, into its micro-USB socket; that supply also plugs into surge protector A.\n'
           "+3.3 V: the 74HC165s and their pull-ups, the ADC, the sliders, the encoder, the 74HC595s and GPIO 18's pull-up.\n"
           "+5 V: the 74HCT125 and the MAX7219s, through the output board's terminal marked +5.5V.", 226.06, 85.09)
    s.text("Power flags, for KiCad's electrical rules check:", 226.06, 106.68)
    for i, (net, d) in enumerate((('+3V3', (0, -1)), ('+5V', (0, -1)), ('+12V', (0, -1)), ('GND', (0, 1)))):
        s.flag(net, 241.3 + i * 22.86, 124.46, d)
    # the other pages
    s.box(220.98, 152.4, 410.21, 238.76, 'The other pages')
    for i, sh in enumerate(s.project.sheets[1:]):
        sh.at = (228.6 + (i % 2) * 91.44, 162.56 + (i // 2) * 35.56, 78.74, 20.32)
        s.text(SHEET_NOTES[i], sh.at[0] + 2.54, sh.at[1] + 2.54)
    s.text("Network: the Pi's Ethernet socket is cabled straight to the station computer's Ethernet socket.\n"
           'Between the two boards: screw terminals for GPIO 17, 18, 22 and 27; for GPIO 10, 11 and 8; for +5 V;\n'
           'and jumper wires for +3.3 V and GND.', 20.32, 186.69)


def input_board(s):
    heading(s, 'Input board: the five 74HC165s, their pull-ups, and the ADC',
            'Every input is held at 3.3 V by its own 10 kOhm resistor, and the control on the panel connects it to GND: pressed, or switched on, reads 0.\n'
            "The chips are chained, IR1 to IR2 to IR3 to IR4 to IR5, and IR5 to the Pi's GPIO 24. Inputs are named by the datasheet's letters\n"
            '(A is pin 11, E is pin 3), which KiCad shows as D0 to D7.')
    for c in range(1, 6):
        bx = 15.24 + (c - 1) * 78.74
        s.box(bx, 40.64, bx + 74.93, 167.64, f'IR{c}')
        u = s.symbol('74xx:74HC165', f'U{c + 1}', '74HC165', bx + 41.91, 78.74)
        for letter, pin in IN_PINS.items():
            s.to(u, pin, f'IR{c}.{letter}')
        s.to(u, '1', 'IN_LOAD', shape='input')
        s.to(u, '2', 'IN_CLK', shape='input')
        s.to(u, '15', 'GND', pdir=(0, 1))
        if c == 1:
            s.to(u, '10', 'GND')
        else:
            s.to(u, '10', f'CHAIN_{c - 1}')
        s.to(u, '9', 'IN_DATA' if c == 5 else f'CHAIN_{c}', shape='output')
        s.to(u, '7', None)
        s.to(u, '16', '+3V3', stub=0)
        s.to(u, '8', 'GND', stub=0)
        ry, rail_y = 137.16, 127.0
        tops = []
        for i, letter in enumerate('ABCDEFGH'):
            rx = g(bx + 5.08 + i * 8.89)
            r = s.symbol('Device:R', f'R{c}{i + 1:02d}', '10k', rx, ry, ref_at=(rx + 1.27, ry - 1.27, 'left'),
                         value_at=(rx + 1.27, ry + 1.27, 'left'))
            top = r.pin('1')
            s.wire(top[:2], (top[0], rail_y))
            s.project.intent[(r.ref, '1')] = '+3V3'
            s.to(r, '2', f'IR{c}.{letter}')
            tops.append(top[0])
        s.wire(*[(x, rail_y) for x in tops])               # one segment per tap: kicad-cli joins ends only
        for x in tops[:-1]:
            s.junction(x, rail_y)
        s.wire((tops[0], rail_y), (tops[0], rail_y - 2.54))
        s.power('+3V3', tops[0], rail_y - 2.54, (0, -1))
    # the ADC
    s.box(15.24, 182.88, 175.26, 238.76, 'ADC: the three sliders')
    adc = s.symbol('Panel:ADS1115_Breakout', 'U7', 'ADS1115 breakout', 63.5, 210.82,
                   ref_at=(57.15, 196.85, 'right'), value_at=(57.15, 199.39, 'right'))
    s.to(adc, '1', '+3V3')
    s.to(adc, '2', 'GND')
    s.to(adc, '3', 'ADC_SCL', shape='input')
    s.to(adc, '4', 'ADC_SDA')
    s.to(adc, '5', 'GND')                    # ADDR, from the builders' KiCad drawing (rev 4)
    s.to(adc, '6', None)
    s.to(adc, '7', 'SLIDER_SPEED', shape='input')
    s.to(adc, '8', 'SLIDER_LIGHTS', shape='input')
    s.to(adc, '9', 'SLIDER_AUDIO', shape='input')
    s.to(adc, '10', None)
    s.text("Read at I2C address 0x48: ADDR on GND,\nas in the builders' KiCad drawing (rev 4).\nALRT and A3: not wired.", 109.22, 201.93)


def controls(s):
    heading(s, 'Panel controls: the switches, buttons, knobs, sticks and sliders on the faceplate',
            "Numbers and printed names as on the manual's Control Panel page. Each contact connects its input to GND.")
    simple = [c for c in CONTROLS if c[2] in ('toggle', 'button')]
    s.box(15.24, 40.64, 405.13, 111.76, 'Switches 2-6 and buttons 7-16')
    for i, (num, name, kind, nets) in enumerate(simple):
        x, y = g(40.64 + (i % 5) * 76.2), g(55.88 + (i // 5) * 22.86)
        lib = 'Switch:SW_SPST' if kind == 'toggle' else 'Switch:SW_Push'
        sw = s.symbol(lib, f'SW{num}', f'{num}  {name}', x, y, ref_at=(x, y - 10.16, 'center'),
                      value_at=(x, y - 7.62, 'center'))
        s.to(sw, '1', 'GND', pdir=(0, 1))
        s.to(sw, '2', nets[0])
    top = 124.46
    s.box(15.24, top, 405.13, 172.72, 'Knobs 17 and 18, and ROTATE (19)')
    for i, (num, name, kind, nets) in enumerate([c for c in CONTROLS if c[2] == 'knob']):
        x, y = g(40.64 + i * 76.2), g(top + 22.86)
        k = s.symbol('Switch:SW_SP3T', f'SW{num}', f'{num}  {name}', x, y, ref_at=(x, y - 10.16, 'center'),
                     value_at=(x, y - 7.62, 'center'))
        s.to(k, '3', 'GND', pdir=(0, 1))
        s.to(k, '1', nets[0])
        s.to(k, '2', None)
        s.to(k, '4', nets[1])
    s.text('Each knob: throw 1 is turned left, throw 4\nturned right; the middle (2) connects nothing.\n'
           'Three wires: blue and white to the inputs,\nblack to GND.', 22.86, 157.48)
    num, name, kind, nets = [c for c in CONTROLS if c[2] == 'encoder'][0]
    x, y = 215.9, g(top + 22.86)
    e = s.symbol('Panel:Encoder_Module', 'ENC19', f'{num}  {name}', x, y, ref_at=(x - 7.62, y - 2.54, 'right'),
                 value_at=(x - 7.62, y, 'right'))
    s.to(e, '1', nets[0])
    s.to(e, '2', nets[1])
    s.to(e, '3', None)
    s.to(e, '4', '+3V3')
    s.to(e, '5', 'GND')
    s.text("CLK on IR1.B and DT on IR1.C, as in the builders' KiCad\ndrawing (rev 4); the station counts IR1.B changing first\n"
           "as clockwise. SW, the push, is drawn unconnected: the\nstation does not read it, and the builders' KiCad drawing\n"
           'does not say where it lands.', x + 33.02, y - 6.35)
    top2 = 185.42
    s.box(15.24, top2, 405.13, 233.68, 'Sticks 20-22: each a 5-pin cable, 1 COM, 2 left, 3 right, 4 down, 5 up')
    for i, (num, name, kind, nets) in enumerate([c for c in CONTROLS if c[2] == 'stick']):
        x, y = g(55.88 + i * 127), g(top2 + 22.86)
        j = s.symbol('Panel:Joystick_4', f'JS{num}', f'{num}  {name}', x, y, ref_at=(x - 7.62, y - 2.54, 'right'),
                     value_at=(x - 7.62, y, 'right'))
        for pin, net in zip(('5', '4', '2', '3'), nets):
            s.to(j, pin, net)
        s.to(j, '1', 'GND')
    top3 = 246.38
    s.box(15.24, top3, 292.1, 281.94, 'Sliders 23-25: each from 3.3 V to GND, its wiper to the ADC on the input board')
    for i, (num, name, ch) in enumerate(SLIDERS):
        x, y = g(50.8 + i * 88.9), g(top3 + 16.51)
        rv = s.symbol('Device:R_Potentiometer', f'RV{num}', f'{num}  {name}', x, y,
                      ref_at=(x - 2.54, y - 1.27, 'right'), value_at=(x - 2.54, y + 1.27, 'right'))
        s.to(rv, '1', '+3V3')
        s.to(rv, '3', 'GND')
        s.to(rv, '2', 'SLIDER_' + name)


def lights(s):
    heading(s, 'Output board: the lights',
            "Three 74HC595s, chained from the Pi's GPIO 17, each driving its own ULN2803A. Each light's + is on 12 V and its - on a\n"
            'ULN2803A output, which connects it to GND to light it: a 1 sent to the chip lights the light.')
    for c in range(1, 4):
        by = 40.64 + (c - 1) * 69.85
        s.box(15.24, by, 177.8, by + 63.5, f'OR{c} and its ULN2803A')
        x595, y = 58.42, by + 31.75
        u = s.symbol('74xx:74HC595', f'U{c + 10}', '74HC595', x595, y)
        if c == 1:
            s.to(u, '14', 'OUT_DATA', shape='input')
        else:
            s.to(u, '14', f'OR_CHAIN_{c - 1}')
        s.to(u, '9', f'OR_CHAIN_{c}' if c < 3 else None)
        s.to(u, '11', 'OUT_CLK', shape='input')
        s.to(u, '12', 'OUT_LATCH', shape='input')
        s.to(u, '10', '+3V3')
        s.to(u, '13', 'OUT_EN', shape='input')
        s.to(u, '16', '+3V3', stub=0)
        s.to(u, '8', 'GND', stub=0)
        for q_, pin in OUT_PINS.items():
            s.to(u, pin, f'OR{c}.{q_}')
        uln = s.symbol('Transistor_Array:ULN2803A', f'U{c + 13}', 'ULN2803A', 129.54, y + 2.54)
        for ipin, q_ in ULN_FROM.items():
            s.to(uln, ipin, f'OR{c}.{q_}')
            light = [n for n, _, o in LIGHTS if o == f'OR{c}.{q_}']
            s.to(uln, str(19 - int(ipin)), light[0] if light else None)
        s.to(uln, '9', 'GND', stub=0)
        s.to(uln, '10', None)
    # GPIO 18's pull-up, from the builders' KiCad drawing (their R4)
    s.box(15.24, 254.0, 177.8, 281.94, "GPIO 18's pull-up")
    x, y = 45.72, 264.16
    r = s.symbol('Device:R', 'R60', '10k', x, y, rot=90, ref_at=(x, y - 2.54, 'center'),
                 value_at=(x, y + 2.54, 'center'))
    (n1, p1), (n2, p2) = sorted([('1', r.pin('1')), ('2', r.pin('2'))], key=lambda p: p[1][0])
    s.to(r, n1, '+3V3', pdir=(0, -1))
    s.to(r, n2, 'OUT_EN', shape='input')
    s.text("R60 holds ~OE of every 74HC595 at 3.3 V, which turns their\noutputs off (high impedance), "
           "until the panel's program\ndrives GPIO 18 low.", 22.86, 270.51)
    # the panel's lights
    bus = 233.68
    s.box(190.5, 35.56, 279.4, 251.46, "The panel's lights, on 12 V")
    ys = []
    for i, (net, name, out) in enumerate(LIGHTS):
        x, y = 222.25, g(50.8 + i * 10.16)
        d = s.symbol('Device:LED', f'D{i + 1}', name, x, y, ref_at=(x, y - 2.54, 'center'), hide_ref=True,
                     value_at=(bus + 3.81, y, 'left'))
        s.to(d, '1', net, stub=5.08)
        ax, ay, _ = d.pin('2')
        s.wire((ax, ay), (bus, ay))
        s.project.intent[(d.ref, '2')] = '+12V'
        ys.append(ay)
    s.wire((bus, ys[0] - 5.08), *[(bus, y) for y in ys])   # one segment per tap
    for y in ys[:-1]:
        s.junction(bus, y)
    s.power('+12V', bus, ys[0] - 5.08, (0, -1))
    s.text("~OE (pin 13) of each 74HC595 is on GPIO 18 (OUT_EN, page 1), with\n"
           "R60, 10 kOhm, up to 3.3 V, as in the builders' KiCad drawing (rev 4).\n"
           'Their hand drawing had ~OE on GND.\n\n'
           "The 74HC595s are chained, each QH' into the next one's SER: lit one\n"
           "at a time on 2026-12-04, each of the 24 outputs lit one light, or\n"
           "none. The builders' hand drawing put every SER on GPIO 17;\ntheir KiCad drawing (rev 4) chains them too.\n\n"
           'Each ULN2803A input is wired as the builders drew it (the chip sits\n'
           'upside down on the board): QA to I1, then QH to I2 down to QB to I8.\n'
           'COM (pin 10) of each ULN2803A: not connected, as drawn.\n\n'
           'Which output lights which light: lit one at a time on 2026-12-04,\n'
           'each light named from what was typed as it lit. Light G (OR2.QE)\n'
           'was typed as "3", and the light in button 14 (OR2.QC) as\n"help/freeze".\n\n'
           'Free outputs: OR3 QA, QF, QG and QH.', 287.02, 43.18)


def displays(s):
    heading(s, 'Output board: the displays',
            "A 74HCT125 turns the Pi's 3.3 V signals into 5 V. Three MAX7219s, chained, each drive one 4-digit display\n"
            'through two screw terminals on the board, of 8 and 4 wires.')
    s.box(15.24, 40.64, 92.71, 175.26, '74HCT125')
    units = [(1, '1', '2', '3', 'GND', 'DISP_DATA', 'MAX_DIN'), (2, '4', '5', '6', 'GND', 'DISP_CLK', 'MAX_CLK'),
             (3, '10', '9', '8', 'GND', 'DISP_LOAD', 'MAX_LOAD'), (4, '13', '12', '11', 'GND', 'GND', None)]
    for i, (unit, oe, a, y_, oen, an, yn) in enumerate(units):
        x, y = 53.34, g(55.88 + i * 22.86)
        gate = s.symbol('74xx:74LS125', 'U20', '74HCT125', x, y, unit=unit, ref_at=(x, y - 6.35, 'center'),
                        value_at=(x, y + 6.35, 'center'), hide_value=True)
        if oen == 'GND':
            s.to(gate, oe, oen, stub=0)
        else:
            s.to(gate, oe, oen, pdir=(1, 0))
        if an == 'GND':
            s.to(gate, a, an, pdir=(0, 1))
        else:
            s.to(gate, a, an, shape='input')
        s.to(gate, y_, yn)
    pwr = s.symbol('74xx:74LS125', 'U20', '74HCT125', 27.94, 152.4, unit=5, ref_at=(34.29, 147.32, 'left'),
                   value_at=(34.29, 149.86, 'left'))
    s.to(pwr, '14', '+5V', stub=0)
    s.to(pwr, '7', 'GND', stub=0)
    s.text("Unit 4 is not used: its ~OE\nand its input are on GND, as in\nthe builders' KiCad drawing\n"
           '(rev 4), and its output is not\nconnected. Their hand drawing\nhad its ~OE on +5 V.', 49.53, 154.94)
    for i, (chip, letter, name) in enumerate(DISPLAYS):
        by = 40.64 + i * 74.93
        s.box(100.33, by, 405.13 if i < 2 else 299.72, by + 71.12, f'{chip}: display {letter}, {name}')
        mx, my = 140.97, by + 35.56
        ref = f'U{21 + i}'
        m = s.symbol('Driver_LED:MAX7219', ref, 'MAX7219', mx, my)
        s.to(m, '1', 'MAX_DIN' if i == 0 else f'MAX{i}_DOUT')
        s.to(m, '24', f'MAX{i + 1}_DOUT' if i < 2 else None)
        s.to(m, '13', 'MAX_CLK')
        s.to(m, '12', 'MAX_LOAD')
        s.to(m, '19', '+5V', stub=0)
        s.to(m, '4', 'GND', stub=0)
        s.project.intent[(ref, '9')] = 'GND'
        for dig in ('3', '10', '5', '8'):
            s.to(m, dig, None)
        # ISET, through a resistor to V+
        x, y, d = m.pin('18')
        r = s.symbol('Device:R', f'R{70 + i}', '68k', x - 8.89, y, rot=90,
                     ref_at=(x - 8.89, y - 2.54, 'center'), value_at=(x - 8.89, y + 2.54, 'center'))
        (n1, p1), (n2, p2) = sorted([('1', r.pin('1')), ('2', r.pin('2'))], key=lambda p: -p[1][0])
        s.wire((x, y), p1[:2])
        s.project.intent[(ref, '18')] = f'ISET_{i + 1}'
        s.project.intent[(r.ref, n1)] = f'ISET_{i + 1}'
        s.to(r, n2, '+5V', stub=0, pdir=(0, -1))
        # decoupling, V+ to GND
        cx = 105.41
        c1 = s.symbol('Device:C', f'C{10 + 2 * i}', '100n', cx, my, ref_at=(cx + 2.54, my - 1.27, 'left'),
                      value_at=(cx + 2.54, my + 1.27, 'left'))
        c2 = s.symbol('Device:C_Polarized', f'C{11 + 2 * i}', '10u', cx + 10.16, my,
                      ref_at=(cx + 12.7, my - 1.27, 'left'), value_at=(cx + 12.7, my + 1.27, 'left'))
        for c in (c1, c2):
            s.to(c, '1', '+5V', stub=0)
            s.to(c, '2', 'GND', stub=0)
        for mpin, dpin in MAX_TO_DISPLAY.items():
            s.to(m, mpin, f'{letter}_{DISPLAY_NET[dpin]}')
        jx = 190.5
        j8 = s.symbol('Connector:Screw_Terminal_01x08', f'J{10 + 2 * i}', '8 wires', jx, my - 7.62,
                      ref_at=(jx + 2.54, my - 17.78, 'left'), value_at=(jx + 2.54, my - 15.24, 'left'))
        for tpin, dpin in enumerate(TERMINAL_8, start=1):
            s.to(j8, str(tpin), f'{letter}_{DISPLAY_NET[dpin]}')
        j4 = s.symbol('Connector:Screw_Terminal_01x04', f'J{11 + 2 * i}', '4 wires', jx, my + 20.32,
                      ref_at=(jx + 2.54, my + 15.24, 'left'), value_at=(jx + 2.54, my + 17.78, 'left'))
        for tpin, dpin in enumerate(TERMINAL_4, start=1):
            s.to(j4, str(tpin), f'{letter}_{DISPLAY_NET[dpin]}')
        dx = 254 if i < 2 else 248.92
        ds = s.symbol('Display_Character:CC56-12EWA', f'DS{i + 1}', f'{letter}  {name}', dx, my + 2.54,
                      ref_at=(dx - 25.4, my - 15.24, 'left'), value_at=(dx - 25.4, my - 12.7, 'left'))
        for dpin, dnet in DISPLAY_NET.items():
            s.to(ds, dpin, f'{letter}_{dnet}')
    s.text("ISET: 68 kOhm, as in the builders' KiCad drawing (rev 4);\ntheir hand drawing said \"30/68 kOhm\".\n\n"
           "The capacitors, 100 nF and 10 uF from V+ to GND by each\nMAX7219, are from the builders' drawings.\n\n"
           'DIG 4-7 are not used: each display has 4 digits.\n\n'
           "Each display: 4 digits of 7 segments, common cathode,\ndrawn as KiCad's CC56-12EWA, whose pin numbers match\n"
           "the builders' drawings.", 307.34, 193.04)


def build(lib_dir, out_dir):
    lib = Library(lib_dir)
    lib.custom = CUSTOM
    p = Project(lib)
    p.global_nets = GLOBAL
    root = p.sheet('Control panel', f'{PROJECT}.kicad_sch', 'Control panel: overview, the Pi and power')
    sheets = [
        (p.sheet('Input board', 'input-board.kicad_sch', 'Control panel: input board'), input_board),
        (p.sheet('Panel controls', 'panel-controls.kicad_sch', 'Control panel: the controls on the faceplate'), controls),
        (p.sheet('Output board: lights', 'output-lights.kicad_sch', 'Control panel: output board, lights'), lights),
        (p.sheet('Output board: displays', 'output-displays.kicad_sch', 'Control panel: output board, displays'), displays),
    ]
    overview(root)
    for s, fn in sheets:
        fn(s)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for s in p.sheets:
        (out / s.filename).write_text(s.render())
    pro = json.loads((Path(lib_dir).parent / 'template' / 'kicad.kicad_pro').read_text())
    pro['meta']['filename'] = f'{PROJECT}.kicad_pro'
    (out / f'{PROJECT}.kicad_pro').write_text(json.dumps(pro, indent=2) + '\n')
    return p


def export(project, kicad_cli, out):
    """Check KiCad's netlist against the tables; only then export the PDF and each page's SVG."""
    cli = shlex.split(kicad_cli)
    root = str(out / f'{PROJECT}.kicad_sch')

    def run(*args):
        r = subprocess.run(cli + ['sch', 'export', *args, root], capture_output=True, text=True)
        if r.returncode:
            sys.exit(f'kicad-cli sch export {args[0]} failed ({r.returncode}): {r.stdout}{r.stderr}')
    with tempfile.TemporaryDirectory() as tmp:
        run('netlist', '-o', f'{tmp}/panel.net')
        problems = check_netlist(project, f'{tmp}/panel.net')
        for pr in problems:
            print('PROBLEM', pr)
        if problems:
            sys.exit(f'{len(problems)} problems: nothing exported')
        print('NETLIST OK: every pin on the net the tables give it')
        run('pdf', '-o', str(out / PDF))
        run('svg', '-o', tmp)
        for sheet, name in zip(project.sheets, SHEET_SVG):
            svg = f'{PROJECT}.svg' if sheet is project.root else f'{PROJECT}-{sheet.name}.svg'
            shutil.copyfile(Path(tmp) / svg, IMAGES / name)
            print('exported', IMAGES / name)
        print('exported', out / PDF)


def check_netlist(project, netlist_path):
    """Every intended pin is on its intended net, and no two intended nets were joined."""
    from kicadlib import match_paren
    text = Path(netlist_path).read_text()
    got = {}
    # \s+: KiCad 7 writes a net on one line, KiCad 10 over several
    for m in re.finditer(r'\(net\s+\(code\s+"?\d+"?\)\s+\(name\s+"((?:[^"\\]|\\.)*)"\)', text):
        block = text[m.start():match_paren(text, m.start()) + 1]
        name = m.group(1).split('/')[-1]
        for nm in re.finditer(r'\(node\s+\(ref\s+"([^"]+)"\)\s+\(pin\s+"([^"]+)"\)', block):
            got[(nm.group(1), nm.group(2))] = name
    if not got:
        return ['no nets read from the netlist']
    problems = []
    groups = {}
    for (ref, pin), net in project.intent.items():
        if ref.startswith('#'):
            continue
        if net is None:
            if (ref, pin) in got and not got[(ref, pin)].startswith('unconnected-'):
                problems.append(f'{ref}.{pin} should be unconnected, is on {got[(ref, pin)]}')
            continue
        if (ref, pin) not in got:
            problems.append(f'{ref}.{pin} missing from the netlist (meant for {net})')
            continue
        groups.setdefault(got[(ref, pin)], set()).add(net)
    for kicad_net, nets in groups.items():
        if len(nets) > 1:
            problems.append(f'{kicad_net} joins {sorted(nets)}')
    by_net = {}
    for (ref, pin), net in project.intent.items():
        if net:
            by_net.setdefault(net, set()).add(got.get((ref, pin)))
    for net, kn in by_net.items():
        if len(kn) > 1:
            problems.append(f'{net} is split across {sorted(map(str, kn))}')
    for (ref, pin), name in got.items():
        if (ref, pin) not in project.intent and not ref.startswith('#'):
            problems.append(f'{ref}.{pin} on {name} was not meant to be anywhere')
    return problems


def symbols_from(sch_dir, into):
    """Write into/symbols/<lib>.kicad_sym and into/template/kicad.kicad_pro from a drawn schematic.

    The .kicad_sch files hold every symbol they use, as the library had it,
    two spaces deeper; this writes each library's symbols back as KiCad 7
    laid them out. Returns the symbols folder, for build().
    """
    from kicadlib import match_paren
    sch_dir, into = Path(sch_dir), Path(into)
    libs = {}
    for f in sorted(sch_dir.glob('*.kicad_sch')):
        t = f.read_text()
        start = t.index('(lib_symbols')
        end = match_paren(t, start)
        for m in re.finditer(r'\n    \(symbol "([^":]+):([^"]+)"', t[start:end]):
            lib, name = m.groups()
            if lib == 'Panel':
                continue                                    # this script's own, in CUSTOM
            s = start + m.start() + 1
            block = t[s:match_paren(t, s + 4) + 1]
            block = '\n'.join(line[2:] if line.startswith('  ') else line for line in block.split('\n'))
            block = block.replace(f'(symbol "{lib}:{name}"', f'(symbol "{name}"', 1)
            old = libs.setdefault(lib, {}).setdefault(name, block)
            if old != block:
                sys.exit(f'{lib}:{name} differs between the pages in {sch_dir}')
    if not libs:
        sys.exit(f'no symbols found in {sch_dir}')
    (into / 'symbols').mkdir(parents=True, exist_ok=True)
    for lib, syms in libs.items():
        (into / 'symbols' / f'{lib}.kicad_sym').write_text(
            '(kicad_symbol_lib (version 20220914) (generator kicad_symbol_editor)\n'
            + ''.join(syms[n] + '\n' for n in sorted(syms)) + ')\n')
    (into / 'template').mkdir(exist_ok=True)
    shutil.copyfile(sch_dir / f'{PROJECT}.kicad_pro', into / 'template' / 'kicad.kicad_pro')
    print(f'symbols from {sch_dir}: ' + ', '.join(f'{lib} {len(s)}' for lib, s in sorted(libs.items())))
    return into / 'symbols'


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument('--symbols', help="KiCad 7's symbol library folder")
    src.add_argument('--symbols-from', help='a folder of this schematic, already drawn: take its symbols')
    ap.add_argument('--kicad-cli', help='the kicad-cli command: check the netlist, then export the PDF and SVGs')
    ap.add_argument('--out', default=str(OUT), help='where the KiCad files go')
    ap.add_argument('--check', help='only check this netlist, exported from the written schematic')
    a = ap.parse_args()
    if a.symbols_from:
        # read before build() overwrites them, when they are the files it writes
        a.symbols = str(symbols_from(a.symbols_from, tempfile.mkdtemp(prefix='panel_symbols_')))
    proj = build(a.symbols, a.out)
    print(f'wrote {len(proj.sheets)} pages to {a.out}, {len(proj.intent)} pin connections')
    if a.check:
        problems = check_netlist(proj, a.check)
        for pr in problems:
            print('PROBLEM', pr)
        print('NETLIST OK' if not problems else f'{len(problems)} problems')
        sys.exit(1 if problems else 0)
    if a.kicad_cli:
        export(proj, a.kicad_cli, Path(a.out))
