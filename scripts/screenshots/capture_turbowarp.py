"""TurboWarp on the station's Robot arm project, for the manual's pictures.

    unshare -rn sh -c 'ip link set lo up && exec unshare --map-user=<your uid> \\
        --map-group=<your gid> python3 capture_turbowarp.py <TurboWarp folder> <out folder>'

Run by make_pictures.sh --turbowarp, with ROS and ~/arm_ws/install sourced
(for the arm's description and arm_station's own files).

**No ROS runs, and nothing the station looks for.** In place of
block_bridge, this script answers TurboWarp itself, as the bridge does at
its first connection: it serves the arm's blocks, three.js and the arm's
models over HTTP, and on the WebSocket sends a status (BLOCK CODE on,
"Ready."), the arm's model, and one picture of the arm at the screen arm's
starting pose (initial_positions.yaml), worked out from the description
here, without TF (its tool point and direction matched teleop's PyKDL
chain to 0.1 mm, 2026-12-05). It never drives anything: what a running
program sends is only written to its log. The station's scripts find stray stacks by program name
(arm_ws scripts/lib_sim_procs.sh); none of those names runs here.

It must run in a network namespace of its own, and stops if it is not:
there, port 8000 (the address the starter project loads the arm's blocks
from) is its own, so the manual's preview, or a block_bridge on the same
computer, is never reached. And not as root, hence the second unshare
above, which maps you back. As the first unshare's root, TurboWarp 1.17.1
stops at once (2026-12-05):

    FATAL:electron/shell/app/electron_main_delegate.cc:224] Running as root without --no-sandbox is not supported. See https://crbug.com/638180.

TurboWarp runs with no window (arm_ws docs/block-coding.md s9.5's recipe)
on the starter project, in a scratch HOME and profile, driven over its
DevTools port. It saves turbowarp-editor.png and turbowarp-file-menu.png,
each with a .json of where its parts are, and is stopped at the end.

Uses the Python standard library only for the WebSockets: the station's
`websockets` is not on every computer the manual is edited on.
"""

import asyncio
import base64
import hashlib
from http import HTTPStatus
import json
import math
import os
from pathlib import Path
import re
import shutil
import signal
import socket
import struct
import subprocess
import sys
import tempfile
import time
import urllib.request
import xml.etree.ElementTree as ET

import yaml

from arm_station.blocks import picture, scene, words
from arm_station.blocks.launcher import EXTENSION
from arm_station.blocks.starter import write_starter

TW_DIR = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2]).resolve()

# This process's own interfaces: /sys/class/net shows the mounter's namespace.
nets = sorted(name for _, name in socket.if_nameindex())
if nets != ['lo']:
    sys.exit(f'not in a network namespace of its own ({nets}): see the docstring')
if os.geteuid() == 0:
    sys.exit('running as root, which TurboWarp refuses: see the docstring')
if 'UP' not in subprocess.run(['ip', 'link', 'show', 'lo'], capture_output=True,
                              text=True).stdout:
    sys.exit('lo is down: bring it up before the second unshare (see the docstring)')
OUT.mkdir(parents=True, exist_ok=True)

SCRATCH = Path(tempfile.mkdtemp(prefix='manual-shots-tw-'))
LOGS = SCRATCH / 'logs'
LOGS.mkdir()

WIDTH, HEIGHT, SCALE = 1440, 900, 2        # TurboWarp's window, CSS pixels, and 2x
PORT = 8000                                # the starter project's, and block_bridge's
DEVTOOLS = 9223
END_EFFECTOR = 'adaptive_gripper'          # robot.launch.xml's defaults
CAMERA_MOUNT = 'arducam_wrist'
BASE, TIP = 'base_link', 'tcp'             # block_bridge's base_frame and tip_frame

# Copied from arm_station/blocks/node.py, which cannot be imported without
# rclpy and websockets; check_against_bridge() stops the run if it changed.
SAID_READY = 'Ready.'
TURBOWARP_ORIGIN = 'tw-editor://.'
VENDOR_FILES = ('three.min.js', 'ColladaLoader.js', 'STLLoader.js')
MESH_TYPES = {'.dae': 'model/vnd.collada+xml', '.stl': 'model/stl',
              '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg'}
JAW_LENGTH_M = 0.107
ADAPTIVE_JAW_LENGTH_M = 0.053
JAWS = {'gripper_finger_left': JAW_LENGTH_M, 'gripper_finger_right': JAW_LENGTH_M,
        'gripper_left_finger': ADAPTIVE_JAW_LENGTH_M,
        'gripper_right_finger': ADAPTIVE_JAW_LENGTH_M}


def check_against_bridge():
    text = (Path(picture.__file__).parent / 'node.py').read_text()
    for line in ("SAID_READY = 'Ready.'", "TURBOWARP_ORIGIN = 'tw-editor://.'",
                 "VENDOR_FILES = ('three.min.js', 'ColladaLoader.js', 'STLLoader.js')",
                 'JAW_LENGTH_M = 0.107', 'ADAPTIVE_JAW_LENGTH_M = 0.053',
                 "'gripper_left_finger': ADAPTIVE_JAW_LENGTH_M",
                 "async def _status(self", "await self._send_picture(force=True)"):
        if line not in text:
            sys.exit(f'block_bridge has changed ({line!r} is gone): check this script against it')


def share_dir(package):
    from ament_index_python.packages import (PackageNotFoundError,
                                             get_package_share_directory)
    try:
        return get_package_share_directory(package)
    except (PackageNotFoundError, ValueError):
        return None


# --- the arm, without TF ---------------------------------------------------------

def floats(text, default):
    return [float(v) for v in text.split()] if text else list(default)


def rpy_matrix(r, p, y):
    cr, sr, cp, sp, cy, sy = (math.cos(r), math.sin(r), math.cos(p), math.sin(p),
                              math.cos(y), math.sin(y))
    return [[cy * cp, cy * sp * sr - sy * cr, cy * sp * cr + sy * sr],
            [sy * cp, sy * sp * sr + cy * cr, sy * sp * cr - cy * sr],
            [-sp, cp * sr, cp * cr]]


def axis_matrix(axis, angle):
    n = math.sqrt(sum(a * a for a in axis))
    x, y, z = (a / n for a in axis)
    c, s, C = math.cos(angle), math.sin(angle), 1 - math.cos(angle)
    return [[c + x * x * C, x * y * C - z * s, x * z * C + y * s],
            [y * x * C + z * s, c + y * y * C, y * z * C - x * s],
            [z * x * C - y * s, z * y * C + x * s, c + z * z * C]]


def compose(a, b):
    """(R, t) of b, then a: a's frame holds b."""
    (ra, ta), (rb, tb) = a, b
    r = [[sum(ra[i][k] * rb[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    t = [ta[i] + sum(ra[i][k] * tb[k] for k in range(3)) for i in range(3)]
    return r, t


def inverse(a):
    r, t = a
    rt = [[r[j][i] for j in range(3)] for i in range(3)]
    return rt, [-sum(rt[i][k] * t[k] for k in range(3)) for i in range(3)]


def quaternion(r):
    """(x, y, z, w) of a rotation matrix."""
    trace = r[0][0] + r[1][1] + r[2][2]
    if trace > 0:
        s = 2 * math.sqrt(trace + 1)
        return ((r[2][1] - r[1][2]) / s, (r[0][2] - r[2][0]) / s,
                (r[1][0] - r[0][1]) / s, s / 4)
    if r[0][0] > r[1][1] and r[0][0] > r[2][2]:
        s = 2 * math.sqrt(1 + r[0][0] - r[1][1] - r[2][2])
        return (s / 4, (r[0][1] + r[1][0]) / s, (r[0][2] + r[2][0]) / s,
                (r[2][1] - r[1][2]) / s)
    if r[1][1] > r[2][2]:
        s = 2 * math.sqrt(1 + r[1][1] - r[0][0] - r[2][2])
        return ((r[0][1] + r[1][0]) / s, s / 4, (r[1][2] + r[2][1]) / s,
                (r[0][2] - r[2][0]) / s)
    s = 2 * math.sqrt(1 + r[2][2] - r[0][0] - r[1][1])
    return ((r[0][2] + r[2][0]) / s, (r[1][2] + r[2][1]) / s, s / 4,
            (r[1][0] - r[0][1]) / s)


def description():
    share = Path(share_dir('arm_description'))
    urdf = subprocess.run(['xacro', str(share / 'urdf' / 'arm.urdf.xacro'),
                           f'end_effector:={END_EFFECTOR}', f'camera_mount:={CAMERA_MOUNT}'],
                          check=True, capture_output=True, text=True).stdout
    pose = yaml.safe_load((share / 'config' / 'mycobot_280' /
                           'initial_positions.yaml').read_text())['initial_positions']
    return urdf, {name: float(v) for name, v in pose.items()}


def frames(urdf, pose):
    """{frame: (R, t) in BASE} for every link, as robot_state_publisher would
    put them in TF with the arm at `pose`, and {child: parent}."""
    root = ET.fromstring(urdf)
    joints = {}
    for j in root.findall('joint'):
        o = j.find('origin')
        a = j.find('axis')
        m = j.find('mimic')
        joints[j.get('name')] = dict(
            kind=j.get('type'), parent=j.find('parent').get('link'),
            child=j.find('child').get('link'),
            xyz=floats(o.get('xyz') if o is not None else None, (0, 0, 0)),
            rpy=floats(o.get('rpy') if o is not None else None, (0, 0, 0)),
            axis=floats(a.get('xyz') if a is not None else None, (1, 0, 0)),
            mimic=None if m is None else (m.get('joint'),
                                          float(m.get('multiplier', 1)),
                                          float(m.get('offset', 0))))

    def position(name):
        j = joints[name]
        if j['mimic'] is not None:
            source, k, offset = j['mimic']
            return k * position(source) + offset
        return pose.get(name, 0.0)

    by_child = {j['child']: name for name, j in joints.items()}
    parents = {j['child']: j['parent'] for j in joints.values()}
    world = {}

    def place(link):
        if link in world:
            return world[link]
        if link not in by_child:
            world[link] = ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], [0, 0, 0])
            return world[link]
        j = joints[by_child[link]]
        here = compose(place(j['parent']), (rpy_matrix(*j['rpy']), j['xyz']))
        q = position(by_child[link])
        if j['kind'] in ('revolute', 'continuous'):
            here = compose(here, (axis_matrix(j['axis'], q), [0, 0, 0]))
        elif j['kind'] == 'prismatic':
            here = compose(here, ([[1, 0, 0], [0, 1, 0], [0, 0, 1]],
                                  [a * q for a in j['axis']]))
        world[link] = here
        return here

    links = {l.get('name') for l in root.findall('link')}
    for link in links:
        place(link)
    base = inverse(world[BASE])
    return {link: compose(base, world[link]) for link in links}, parents


def opening_messages():
    """What block_bridge sends a program as it connects, in its order:
    status, model, picture, scene (node.py's handle and _send_picture)."""
    urdf, pose = description()
    where, parents = frames(urdf, pose)
    chain = picture.chain_to(parents, BASE, TIP)
    assert chain is not None, f'no chain from {BASE} to {TIP}'
    jaws = [j for j in JAWS if j in parents]
    assert jaws, 'the adaptive gripper has no jaw frames here'
    drawn = picture.drawn_chain(chain, parents, jaws)
    points = [where[f][1] for f in drawn]
    lines = [picture.jaw_line(where[j][1], [row[2] for row in where[j][0]], JAWS[j])
             for j in jaws]
    visuals = picture.urdf_visuals(urdf)
    links = {v['link']: picture.link_pose(where[v['link']][1], quaternion(where[v['link']][0]))
             for v in visuals if v['link'] in where}
    tool_r, tool_t = where[TIP]
    box = picture.read_enclosure(Path(share_dir('arm_description')) / 'config' / 'enclosure.yaml')
    floor = box[0][2] if box is not None else 0.0
    status = {'status': {'ready': True, 'said': SAID_READY, 'tool': END_EFFECTOR,
                         'magnet': None, 'typing': False,
                         'phrases': list(words.load().phrases)}}
    things = share_dir('arm_gazebo')
    kinds = scene.read_kinds(things + '/config/things.yaml') if things else []
    return [status, {'model': {'visuals': visuals}},
            picture.message(points, lines, tool_t, box, links,
                            [row[2] for row in tool_r], floor),
            scene.message(None, time.monotonic(), kinds)]


# --- WebSockets, both ends, from the standard library -------------------------

GUID = '258EAFA5-E914-47DA-95CA-C5AB0DC85B11'


def masked(data, key):
    pad = (key * (len(data) // 4 + 1))[:len(data)]
    return (int.from_bytes(data, 'big') ^ int.from_bytes(pad, 'big')).to_bytes(len(data), 'big')


def frame(payload, opcode=1, mask=False):
    head = bytearray([0x80 | opcode])
    bit = 0x80 if mask else 0
    n = len(payload)
    if n < 126:
        head.append(bit | n)
    elif n < 65536:
        head.append(bit | 126)
        head += struct.pack('!H', n)
    else:
        head.append(bit | 127)
        head += struct.pack('!Q', n)
    if mask:
        key = os.urandom(4)
        head += key
        payload = masked(payload, key)
    return bytes(head) + payload


async def read_message(reader, writer, mask_replies):
    """One whole text message, or None once the other end closes."""
    parts = []
    while True:
        b1, b2 = await reader.readexactly(2)
        fin, opcode, n = b1 & 0x80, b1 & 0x0F, b2 & 0x7F
        if n == 126:
            n = struct.unpack('!H', await reader.readexactly(2))[0]
        elif n == 127:
            n = struct.unpack('!Q', await reader.readexactly(8))[0]
        key = await reader.readexactly(4) if b2 & 0x80 else None
        data = await reader.readexactly(n)
        if key:
            data = masked(data, key)
        if opcode == 8:
            return None
        if opcode == 9:
            writer.write(frame(data, 10, mask_replies))
            continue
        if opcode == 10:
            continue
        parts.append(data)
        if fin:
            return b''.join(parts).decode()


async def read_head(reader):
    head = (await reader.readuntil(b'\r\n\r\n')).decode('latin-1').split('\r\n')
    headers = {}
    for line in head[1:]:
        if ':' in line:
            k, v = line.split(':', 1)
            headers[k.strip().lower()] = v.strip()
    return head[0], headers


def file_for(path):
    """block_bridge's serve_file: (body, type), or None."""
    path = path.split('?', 1)[0]
    if path == '/' + EXTENSION.name:
        return EXTENSION.read_bytes(), 'application/javascript; charset=utf-8'
    if path.startswith('/vendor/') and path[len('/vendor/'):] in VENDOR_FILES:
        return ((EXTENSION.parent / 'vendor' / path[len('/vendor/'):]).read_bytes(),
                'application/javascript; charset=utf-8')
    if path.startswith('/mesh/'):
        parts = path[len('/mesh/'):].split('/', 1)
        if len(parts) != 2 or '..' in parts[1].split('/'):
            return None
        kind = MESH_TYPES.get(Path(parts[1]).suffix.lower())
        root = share_dir(parts[0])
        if kind is None or root is None:
            return None
        found = Path(os.path.normpath(os.path.join(root, parts[1])))
        if not str(found).startswith(os.path.normpath(root) + os.sep) or not found.is_file():
            return None
        return found.read_bytes(), kind
    return None


class StandIn:
    """block_bridge's side of the conversation, at its first connection."""

    def __init__(self, messages):
        self.messages = [json.dumps(m) for m in messages]
        self.log = open(LOGS / 'stand_in.log', 'w', buffering=1)
        self.connections = 0

    async def handle(self, reader, writer):
        try:
            request, headers = await read_head(reader)
            method, path = request.split(' ')[:2]
            if headers.get('upgrade', '').lower() == 'websocket':
                await self.program(reader, writer, path, headers)
                return
            found = file_for(path) if method == 'GET' else None
            if found is None:
                self.log.write(f'404 {request}\n')
                writer.write(b'HTTP/1.1 404 Not Found\r\nContent-Length: 0\r\n'
                             b'Connection: close\r\n\r\n')
            else:
                body, kind = found
                self.log.write(f'200 {request} {len(body)} bytes\n')
                writer.write((f'HTTP/1.1 200 OK\r\nContent-Type: {kind}\r\n'
                              f'Content-Length: {len(body)}\r\n'
                              'Access-Control-Allow-Origin: *\r\nCache-Control: no-store\r\n'
                              'Connection: close\r\n\r\n').encode() + body)
            await writer.drain()
        except (asyncio.IncompleteReadError, ConnectionError, ValueError) as e:
            self.log.write(f'dropped: {e!r}\n')
        finally:
            writer.close()

    async def program(self, reader, writer, path, headers):
        origin = headers.get('origin')
        if origin != TURBOWARP_ORIGIN:
            self.log.write(f'refused a WebSocket from {origin}\n')
            writer.write(b'HTTP/1.1 403 Forbidden\r\nContent-Length: 0\r\n\r\n')
            return
        accept = base64.b64encode(hashlib.sha1(
            (headers['sec-websocket-key'] + GUID).encode()).digest()).decode()
        writer.write(('HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\n'
                      f'Connection: Upgrade\r\nSec-WebSocket-Accept: {accept}\r\n\r\n').encode())
        self.connections += 1
        self.log.write(f'program connected ({path}, origin {origin})\n')
        for text in self.messages:
            writer.write(frame(text.encode()))
            self.log.write(f'sent {text[:100]}\n')
        await writer.drain()
        while True:
            text = await read_message(reader, writer, mask_replies=False)
            if text is None:
                self.log.write('program closed\n')
                return
            # Never acted on: nothing here moves anything.
            self.log.write(f'got {text[:200]}\n')


class DevTools:
    def __init__(self, reader, writer):
        self.reader, self.writer = reader, writer
        self.next_id = 0

    @classmethod
    async def connect(cls, url):
        m = re.match(r'ws://([^/:]+):(\d+)(/.*)', url)
        host, port, path = m.group(1), int(m.group(2)), m.group(3)
        reader, writer = await asyncio.open_connection(host, port, limit=2 ** 26)
        key = base64.b64encode(os.urandom(16)).decode()
        writer.write((f'GET {path} HTTP/1.1\r\nHost: {host}:{port}\r\nUpgrade: websocket\r\n'
                      f'Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\n'
                      'Sec-WebSocket-Version: 13\r\n\r\n').encode())
        status, _ = await read_head(reader)
        assert ' 101 ' in status, status
        return cls(reader, writer)

    async def call(self, method, **params):
        self.next_id += 1
        me = self.next_id
        self.writer.write(frame(json.dumps({'id': me, 'method': method,
                                            'params': params}).encode(), mask=True))
        while True:
            msg = json.loads(await read_message(self.reader, self.writer, mask_replies=True))
            if msg.get('id') == me:
                if 'error' in msg:
                    raise RuntimeError(f'{method}: {msg["error"]}')
                return msg['result']

    async def js(self, expression):
        result = await self.call('Runtime.evaluate', expression=expression,
                                 returnByValue=True, awaitPromise=True)
        if 'exceptionDetails' in result:
            raise RuntimeError(result['exceptionDetails'])
        return result['result'].get('value')

    async def press(self, selector, text):
        """A real mouse press and release on the element of `selector` whose
        text is `text`: Scratch's category list answers the press, not click()."""
        where = await self.js(
            """(() => { const e = [...document.querySelectorAll(%s)]
               .find(e => e.textContent.trim() === %s); if (!e) return null;
               const r = e.getBoundingClientRect();
               return [r.left + r.width / 2, r.top + r.height / 2]; })()"""
            % (json.dumps(selector), json.dumps(text)))
        if where is None:
            return False
        x, y = where
        await self.call('Input.dispatchMouseEvent', type='mouseMoved', x=x, y=y)
        for kind in ('mousePressed', 'mouseReleased'):
            await self.call('Input.dispatchMouseEvent', type=kind, x=x, y=y,
                            button='left', clickCount=1)
        return True

    async def shoot(self, name):
        # The pointer parked on the empty sprite list, so nothing shows hovered.
        await self.call('Input.dispatchMouseEvent', type='mouseMoved',
                        x=WIDTH * 0.8, y=HEIGHT * 0.8)
        await asyncio.sleep(0.5)
        boxes = await self.js(BOXES_JS)
        shot = await self.call('Page.captureScreenshot', format='png')
        (OUT / f'{name}.png').write_bytes(base64.b64decode(shot['data']))
        (OUT / f'{name}.json').write_text(json.dumps(boxes, indent=1))
        print('shot', name, sorted(boxes))


async def drive(stand_in):
    page = None
    for _ in range(240):
        try:
            with urllib.request.urlopen(f'http://127.0.0.1:{DEVTOOLS}/json', timeout=2) as r:
                page = next((t for t in json.load(r) if t.get('type') == 'page'), None)
            if page:
                break
        except OSError:
            pass
        await asyncio.sleep(0.5)
    assert page, 'TurboWarp never offered a page'
    tools = await DevTools.connect(page['webSocketDebuggerUrl'])
    # The window is 1x1 until this, and only for this connection (s9.5).
    await tools.call('Emulation.setDeviceMetricsOverride', width=WIDTH, height=HEIGHT,
                     deviceScaleFactor=SCALE, mobile=False)
    loaded = False
    for _ in range(240):
        loaded = await tools.js("typeof vm !== 'undefined' && "
                                "vm.extensionManager.isExtensionLoaded('armblocks')")
        if loaded:
            break
        await asyncio.sleep(0.5)
    assert loaded, 'the arm blocks never loaded'
    for _ in range(120):
        if stand_in.connections:
            break
        await asyncio.sleep(0.5)
    print('program connections:', stand_in.connections)
    # The arm's models load over HTTP after the model message.
    await asyncio.sleep(20)
    print('status:', await tools.js(STATUS_JS))
    # The arm's own blocks in the list, not Motion's "Stage selected: no
    # motion blocks": the Arm group clicked, and its scroll let finish.
    print('Arm pressed:', await tools.press('.scratchCategoryMenuItem', 'Arm'))
    await asyncio.sleep(2)
    await tools.shoot('turbowarp-editor')
    print('File pressed:', await tools.press('[class*="menu-bar_menu-bar-item"]', 'File'))
    await asyncio.sleep(1.5)
    await tools.shoot('turbowarp-file-menu')


STATUS_JS = r"""(() => JSON.stringify({
  targets: vm.runtime.targets.map(t => t.getName()), title: document.title,
  editing: vm.editingTarget && vm.editingTarget.getName()}))()"""

# Every box in screenshot pixels: CSS pixels times the scale.
BOXES_JS = r"""(() => {
  const S = %d;
  const out = {};
  const put = (key, el) => {
    if (!el) return;
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) return;
    out[key] = [r.left * S, r.top * S, r.right * S, r.bottom * S].map(Math.round);
  };
  const q = s => document.querySelector(s);
  put('green_flag', q('[class*="green-flag_green-flag"]'));
  put('stop', q('[class*="stop-all_stop-all"]'));
  put('stage', q('[class*="stage_stage_"]'));
  put('stage_header', q('[class*="stage-header_stage-header-wrapper"]'));
  put('categories', q('.scratchCategoryMenu'));
  put('flyout', q('.blocklyFlyout'));
  put('workspace', q('.blocklyMainBackground'));
  put('targets', q('[class*="target-pane_target-pane"]'));
  put('menu_bar', q('[class*="menu-bar_menu-bar"]'));
  for (const item of document.querySelectorAll('.scratchCategoryMenuItem')) {
    put('category:' + item.textContent.trim(), item);
  }
  for (const item of document.querySelectorAll('[class*="menu-bar_menu-bar-item"]')) {
    const t = item.textContent.trim();
    if (t && t.length < 30) put('menu:' + t, item);
  }
  for (const item of document.querySelectorAll('[class*="menu_menu-item"]')) {
    const t = item.textContent.trim();
    if (t && t.length < 40) put('file:' + t, item);
  }
  // The program's stacks by their first block's opcode ('top:event_whenflagclicked'),
  // a second of one kind as '#2'; the list's own blocks are left out.
  const seen = {};
  document.querySelectorAll('.blocklyBlockCanvas > g[data-id]').forEach(g => {
    if (g.closest('.blocklyFlyout')) return;
    const b = vm.editingTarget.blocks.getBlock(g.getAttribute('data-id'));
    if (!b) return;
    seen[b.opcode] = (seen[b.opcode] || 0) + 1;
    put('top:' + b.opcode + (seen[b.opcode] > 1 ? '#' + seen[b.opcode] : ''), g);
  });
  document.querySelectorAll('.blocklyBubbleCanvas > g, .scratchCommentRect')
    .forEach((g, i) => put('comment:' + i, g));
  return out;
})()""" % SCALE


async def run():
    check_against_bridge()
    stand_in = StandIn(opening_messages())
    server = await asyncio.start_server(stand_in.handle, 'localhost', PORT)
    project = write_starter(SCRATCH / 'project')
    log = open(LOGS / 'turbowarp.log', 'w')
    tw_env = {'HOME': str(SCRATCH), 'PATH': '/usr/bin:/bin', 'LANG': 'C.UTF-8'}
    turbowarp = subprocess.Popen(
        [str(TW_DIR / 'turbowarp-desktop'), '--ozone-platform=headless',
         f'--user-data-dir={SCRATCH / "profile"}', f'--remote-debugging-port={DEVTOOLS}',
         '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
         str(project)],
        env=tw_env, stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
    print('started TurboWarp', turbowarp.pid)
    try:
        await asyncio.wait_for(drive(stand_in), 300)
    finally:
        try:
            os.killpg(turbowarp.pid, signal.SIGTERM)
            turbowarp.wait(10)
        except ProcessLookupError:
            pass
        except subprocess.TimeoutExpired:
            os.killpg(turbowarp.pid, signal.SIGKILL)
            turbowarp.wait()
        print('stopped TurboWarp', turbowarp.returncode)
        server.close()
        shutil.rmtree(SCRATCH / 'profile', ignore_errors=True)   # TurboWarp's, large
        print('logs in', LOGS)


if __name__ == '__main__':
    asyncio.run(run())
