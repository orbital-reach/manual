"""Read KiCad 7 symbol libraries (.kicad_sym) as text.

Used by panel_schematic.py: it copies the symbols a schematic uses into the
schematic's own lib_symbols, and needs each pin's position to put a label
on it.
"""
import re
from pathlib import Path


def match_paren(text, start):
    """Index of the ')' closing the '(' at start, skipping quoted strings."""
    depth = 0
    i = start
    in_str = False
    while i < len(text):
        c = text[i]
        if in_str:
            if c == '\\':
                i += 2
                continue
            if c == '"':
                in_str = False
        elif c == '"':
            in_str = True
        elif c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
            if depth == 0:
                return i
        i += 1
    raise ValueError('unbalanced')


def top_symbols(text):
    """{name: block} for every top-level symbol of a library file."""
    out = {}
    for m in re.finditer(r'\n  \(symbol "([^"]+)"', text):
        s = m.start() + 1
        out[m.group(1)] = text[s:match_paren(text, s) + 1]
    return out


class Library:
    def __init__(self, root):
        self.root = Path(root)
        self.cache = {}

    def lib(self, name):
        if name not in self.cache:
            self.cache[name] = top_symbols((self.root / f'{name}.kicad_sym').read_text())
        return self.cache[name]

    custom = {}

    def flat(self, lib_id):
        """The symbol's block, with any 'extends' resolved, named lib_id."""
        if lib_id in self.custom:
            return self.custom[lib_id]
        lib, name = lib_id.split(':')
        syms = self.lib(lib)
        block = syms[name]
        m = re.search(r'\(extends "([^"]+)"\)', block)
        if m:
            parent = syms[m.group(1)]
            # the child's own properties, the parent's flags and units
            props = re.findall(r'\n    \(property .*?\n    \)', block, re.S)
            head_end = parent.index('\n')
            head = parent[:head_end].replace(f'(symbol "{m.group(1)}"', f'(symbol "{name}"', 1)
            units = []
            for um in re.finditer(r'\n    \(symbol "' + re.escape(m.group(1)) + r'_(\d+)_(\d+)"', parent):
                s = um.start() + 1
                u = parent[s:match_paren(parent, s) + 1]
                units.append(u.replace(f'(symbol "{m.group(1)}_', f'(symbol "{name}_', 1))
            block = head + ''.join(props) + ''.join('\n    ' + u for u in units) + '\n  )'
        # name it lib:name at the top only
        block = block.replace(f'(symbol "{name}"', f'(symbol "{lib_id}"', 1)
        return block

    def units(self, lib_id):
        """[(unit, style, block)] of a symbol's sub-symbols."""
        block = self.flat(lib_id)
        base = re.escape(lib_id.split(':')[1])
        out = []
        for um in re.finditer(r'\(symbol "' + base + r'_(\d+)_(\d+)"', block):
            s = um.start()
            out.append((int(um.group(1)), int(um.group(2)), block[s:match_paren(block, s) + 1]))
        return out

    def pins(self, lib_id):
        """[(unit, number, name, x, y, angle, length, type)], library coordinates (y up), style 1 only."""
        out = []
        for unit, style, u in self.units(lib_id):
            if style > 1:
                continue
            for pm in re.finditer(r'\(pin (\w+) \w+ \(at ([-\d.]+) ([-\d.]+) ([-\d.]+)\) \(length ([\d.]+)\)(?: hide)?\s*'
                                  r'\(name "([^"]*)".*?\(number "([^"]*)"', u, re.S):
                out.append((unit, pm.group(7), pm.group(6), float(pm.group(2)), float(pm.group(3)),
                            int(float(pm.group(4))), float(pm.group(5)), pm.group(1)))
        return out

    def body(self, lib_id, unit=1):
        """(xmin, ymin, xmax, ymax) of a unit's rectangle, library coordinates, or None."""
        best = None
        for un, style, u in self.units(lib_id):
            if un not in (0, unit) or style > 1:
                continue
            for r in re.finditer(r'\(rectangle \(start ([-\d.]+) ([-\d.]+)\) \(end ([-\d.]+) ([-\d.]+)\)', u):
                x1, y1, x2, y2 = map(float, r.groups())
                bb = (min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2))
                if best is None or (bb[2] - bb[0]) * (bb[3] - bb[1]) > (best[2] - best[0]) * (best[3] - best[1]):
                    best = bb
        return best
