"""TurboWarp on the station's Robot arm project, for the manual's pictures.

NOT YET RUN (2026-12-05): written, and never run to the end. Its first try
was stopped before it started, and the next waits for the user's OK (it
runs a robot_state_publisher and block_bridge on the computer the station
was open on; see below). The DOM names in BOXES_JS are TurboWarp 1.17's as
docs/block-coding.md describes them, not yet read from a running one.

    unshare -rn python3 capture_turbowarp.py <TurboWarp's folder> <out folder>

Run by make_pictures.sh, with ROS and ~/arm_ws/install sourced. It must run
in a network namespace of its own (`unshare -rn`), and stops if it is not:
there, port 8000 (the address the starter project loads the arm's blocks
from) and the ROS graph are its own, so a station running on the same
computer, or the manual's preview on port 8000, is never driven or reached.

**But the station's scripts still see it.** They find stray stacks by
program name, whatever the namespace (lib_sim_procs.sh): while this runs,
about a minute, a station started on the same computer refuses to start,
and one closed stops these programs too (arm_ws CLAUDE.md, "A private test
stack on the station host"). Ask whoever uses the station first, and do
not start or close it meanwhile.

It starts, in that namespace and a scratch HOME:

- the arm's description (xacro, as robot.launch.xml makes it) and a
  robot_state_publisher;
- a stand-in for the station: BLOCK CODE on, teleop's mode, the tool, and
  the arm's joints at the screen arm's starting pose
  (initial_positions.yaml);
- block_bridge;
- TurboWarp Desktop with no window (docs/block-coding.md s9.5's recipe), on
  the starter project, driven over its DevTools port.

and saves turbowarp-editor.png and turbowarp-file-menu.png, each with a
.json of where its parts are. Everything it started is stopped at the end.
"""

import asyncio
import base64
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
import urllib.request

TW_DIR = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2]).resolve()
OUT.mkdir(parents=True, exist_ok=True)

nets = sorted(os.listdir('/sys/class/net'))
if nets != ['lo']:
    sys.exit(f'not in a network namespace of its own ({nets}): run under unshare -rn')
subprocess.run(['ip', 'link', 'set', 'lo', 'up'], check=True)

SCRATCH = Path(tempfile.mkdtemp(prefix='manual-shots-tw-'))
LOGS = SCRATCH / 'logs'
LOGS.mkdir()
os.environ['HOME'] = str(SCRATCH)
for name in ('XDG_CONFIG_HOME', 'XDG_DATA_HOME', 'XDG_CACHE_HOME', 'XDG_STATE_HOME',
             'DISPLAY', 'WAYLAND_DISPLAY', 'FASTRTPS_DEFAULT_PROFILES_FILE'):
    os.environ.pop(name, None)
os.environ['ROS_DOMAIN_ID'] = '77'
os.environ['ROS_AUTOMATIC_DISCOVERY_RANGE'] = 'LOCALHOST'

WIDTH, HEIGHT, SCALE = 1440, 900, 2        # TurboWarp's window, CSS pixels, and 2x
PORT = 9223
END_EFFECTOR = 'adaptive_gripper'          # robot.launch.xml's default
CHILDREN = []

STAND_IN = r'''
import sys, rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, DurabilityPolicy, ReliabilityPolicy
from sensor_msgs.msg import JointState
from std_msgs.msg import Bool, String
names, positions = sys.argv[1].split(','), [float(v) for v in sys.argv[2].split(',')]
rclpy.init()
node = Node('manual_station_stand_in')
latched = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL,
                     reliability=ReliabilityPolicy.RELIABLE)
keep = []
for topic, kind, value in (('/station/code/enabled', Bool, True),
                           ('/arm_teleop/mode', String, 'CARTESIAN'),
                           ('/arm_teleop/enclosure', Bool, True),
                           ('/station/arm/tool', String, sys.argv[3])):
    pub = node.create_publisher(kind, topic, latched)
    pub.publish(kind(data=value))
    keep.append(pub)
joints = node.create_publisher(JointState, '/joint_states', 10)
def tick():
    msg = JointState(name=names, position=positions)
    msg.header.stamp = node.get_clock().now().to_msg()
    joints.publish(msg)
node.create_timer(0.1, tick)
rclpy.spin(node)
'''


def start(name, argv, **kwargs):
    log = open(LOGS / f'{name}.log', 'w')
    child = subprocess.Popen(argv, stdout=log, stderr=subprocess.STDOUT,
                             start_new_session=True, **kwargs)
    CHILDREN.append((name, child))
    print('started', name, child.pid)
    return child


def stop_all():
    for name, child in reversed(CHILDREN):
        try:
            os.killpg(child.pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
    deadline = time.time() + 10
    for name, child in reversed(CHILDREN):
        try:
            child.wait(max(0.1, deadline - time.time()))
        except subprocess.TimeoutExpired:
            os.killpg(child.pid, signal.SIGKILL)
            child.wait()
        print('stopped', name, child.returncode)


def description():
    from ament_index_python.packages import get_package_share_directory
    share = Path(get_package_share_directory('arm_description'))
    xacro = share / 'urdf' / 'arm.urdf.xacro'
    urdf = subprocess.run(['xacro', str(xacro), f'end_effector:={END_EFFECTOR}',
                           'camera_mount:=arducam_wrist'],
                          check=True, capture_output=True, text=True).stdout
    import xml.etree.ElementTree as ET
    import yaml
    root = ET.fromstring(urdf)
    movable = [j.get('name') for j in root.iter('joint')
               if j.get('type') not in ('fixed', None) and j.find('mimic') is None]
    start_pose = yaml.safe_load((share / 'config' / 'mycobot_280' /
                                 'initial_positions.yaml').read_text())
    pose = start_pose['initial_positions']
    positions = [float(pose.get(n, 0.0)) for n in movable]
    params = SCRATCH / 'rsp.yaml'
    params.write_text(yaml.safe_dump(
        {'/**': {'ros__parameters': {'robot_description': urdf}}}))
    return params, movable, positions


async def devtools():
    import websockets
    page = None
    for _ in range(240):
        try:
            with urllib.request.urlopen(f'http://127.0.0.1:{PORT}/json', timeout=2) as r:
                targets = json.load(r)
            page = next((t for t in targets if t.get('type') == 'page'), None)
            if page:
                break
        except OSError:
            pass
        await asyncio.sleep(0.5)
    assert page, 'TurboWarp never offered a page'
    async with websockets.connect(page['webSocketDebuggerUrl'], max_size=None) as ws:
        ids = iter(range(1, 10 ** 9))

        async def call(method, **params):
            me = next(ids)
            await ws.send(json.dumps({'id': me, 'method': method, 'params': params}))
            while True:
                msg = json.loads(await ws.recv())
                if msg.get('id') == me:
                    if 'error' in msg:
                        raise RuntimeError(f'{method}: {msg["error"]}')
                    return msg['result']

        async def js(expression):
            result = await call('Runtime.evaluate', expression=expression,
                                returnByValue=True, awaitPromise=True)
            if 'exceptionDetails' in result:
                raise RuntimeError(result['exceptionDetails'])
            return result['result'].get('value')

        async def shoot(name):
            boxes = await js(BOXES_JS)
            shot = await call('Page.captureScreenshot', format='png')
            (OUT / f'{name}.png').write_bytes(base64.b64decode(shot['data']))
            (OUT / f'{name}.json').write_text(json.dumps(boxes, indent=1))
            print('shot', name, sorted(boxes))

        # The window is 1x1 until this, and only for this connection (s9.5).
        await call('Emulation.setDeviceMetricsOverride', width=WIDTH, height=HEIGHT,
                   deviceScaleFactor=SCALE, mobile=False)
        loaded = False
        for _ in range(240):
            loaded = await js("typeof vm !== 'undefined' && "
                              "vm.extensionManager.isExtensionLoaded('armblocks')")
            if loaded:
                break
            await asyncio.sleep(0.5)
        assert loaded, 'the arm blocks never loaded'
        # The 3D models, and the first picture of the arm (s9.1: within ~25 s).
        await asyncio.sleep(30)
        print('status:', await js(STATUS_JS))
        await shoot('turbowarp-editor')

        await js("""(() => { const f = [...document.querySelectorAll('[class*="menu-bar_menu-bar-item"]')]
                     .find(e => e.textContent.trim() === 'File'); f.click(); return !!f; })()""")
        await asyncio.sleep(1.5)
        await shoot('turbowarp-file-menu')


STATUS_JS = r"""(() => {
  const t = vm.runtime.targets.map(t => t.getName());
  return JSON.stringify({targets: t, title: document.title,
    editing: vm.editingTarget && vm.editingTarget.getName()});
})()"""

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
  const stacks = document.querySelectorAll('.blocklyBlockCanvas > g');
  stacks.forEach((g, i) => put('stack:' + i, g));
  document.querySelectorAll('.blocklyBubbleCanvas > g, .scratchCommentRect')
    .forEach((g, i) => put('comment:' + i, g));
  return out;
})()""" % SCALE


def main():
    from arm_station.blocks.starter import write_starter
    project = write_starter(SCRATCH / 'project')
    params, joints, positions = description()
    try:
        start('state_publisher', ['ros2', 'run', 'robot_state_publisher',
                                  'robot_state_publisher', '--ros-args',
                                  '--params-file', str(params)])
        start('stand_in', [sys.executable, '-c', STAND_IN, ','.join(joints),
                           ','.join(map(str, positions)), END_EFFECTOR])
        start('bridge', ['ros2', 'run', 'arm_station', 'block_bridge',
                         '--ros-args', '-p', 'real_arm_possible:=false'])
        time.sleep(4)
        tw_env = {'HOME': str(SCRATCH), 'PATH': '/usr/bin:/bin', 'LANG': 'C.UTF-8'}
        start('turbowarp', [str(TW_DIR / 'turbowarp-desktop'),
                            '--ozone-platform=headless',
                            f'--user-data-dir={SCRATCH / "profile"}',
                            f'--remote-debugging-port={PORT}', '--use-gl=angle',
                            '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
                            str(project)], env=tw_env)
        asyncio.run(devtools())
    finally:
        stop_all()
        import shutil
        shutil.rmtree(SCRATCH / 'profile', ignore_errors=True)   # TurboWarp's, large
        print('logs in', LOGS)


if __name__ == '__main__':
    main()
