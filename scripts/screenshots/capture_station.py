"""The station's own windows, offscreen, for the manual's pictures.

    python3 capture_station.py <out folder>

Run by make_pictures.sh, with ROS and ~/arm_ws/install sourced. It runs the
station's real main() with --no-ros, offscreen (nothing appears on any
screen) and in a scratch HOME (the station's own files are never read or
written), takes over its event loop, puts each window in the state a
picture needs, and saves it: <name>.png, and <name>.json with where each
widget a picture marks was, in the png's pixels.

No ROS means no 3D arm (the ARM VIEW is covered with a label, as the
manual's first pictures were) and no BLOCK CODE button, which main() makes
only with ROS: it is made here the way main() does, with TurboWarp's
launcher stubbed. Exploration Descent's window is made in this process too.
"""

import dataclasses
import json
import os
from pathlib import Path
import sys
import tempfile

OUT = Path(sys.argv[1]).resolve()
OUT.mkdir(parents=True, exist_ok=True)
SCRATCH = Path(tempfile.mkdtemp(prefix='manual-shots-home-'))
os.environ['HOME'] = str(SCRATCH)
for name in ('XDG_CONFIG_HOME', 'XDG_DATA_HOME', 'XDG_CACHE_HOME', 'XDG_STATE_HOME',
             'XDG_RUNTIME_DIR', 'DISPLAY', 'WAYLAND_DISPLAY'):
    os.environ.pop(name, None)
os.environ['QT_QPA_PLATFORM'] = 'offscreen'
# Not QT_SCALE_FACTOR: Qt 5's offscreen screen is 800x600 and cannot be
# changed, and at 2x a menu taller than its 300 would wrap into columns.
# Each widget is painted into a picture with twice its pixels instead.
DPR = 2
os.environ['ARM_STATION_REAL_ARM'] = 'false'

from PyQt5.QtCore import QEvent, QObject, QPoint, Qt  # noqa: E402
from PyQt5.QtGui import QImage  # noqa: E402
from PyQt5.QtWidgets import QApplication, QLabel, QWidget  # noqa: E402

import arm_station  # noqa: E402
from arm_station import station_app  # noqa: E402
from arm_station.power import arm_sequence  # noqa: E402

assert str(SCRATCH) in str(Path.home()), 'HOME is not the scratch one'
print('arm_station from', arm_station.__file__)

SIZE = (1280, 720)                # logical pixels, as the manual's first pictures
SHELLS = []


class Shell(station_app.ShellController):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        SHELLS.append(self)


class NoLander:
    def open(self, *_):
        pass

    def close(self, *_):
        pass


class NoTurboWarp:
    def start(self):
        return True


def settle(rounds=6):
    app = QApplication.instance()
    for _ in range(rounds):
        app.processEvents()


def ratio(_widget):
    return DPR


def box_in(widget, top):
    """`widget`'s box in `top`'s grabbed pixels."""
    p = widget.mapTo(top, QPoint(0, 0))
    r = ratio(top)
    return [round(p.x() * r), round(p.y() * r),
            round((p.x() + widget.width()) * r), round((p.y() + widget.height()) * r)]


def shoot(name, top, widgets=None, extra=None):
    settle()
    pixmap = QImage(top.width() * DPR, top.height() * DPR, QImage.Format_ARGB32)
    pixmap.setDevicePixelRatio(DPR)
    pixmap.fill(Qt.black)
    top.render(pixmap)
    pixmap.save(str(OUT / f'{name}.png'))
    boxes = {}
    for key, w in (widgets or {}).items():
        if w is None or not w.isVisible():
            print(f'  {name}: no {key} to mark')
            continue
        boxes[key] = box_in(w, top)
    boxes.update({k: v for k, v in (extra or {}).items() if v is not None})
    (OUT / f'{name}.json').write_text(json.dumps(boxes, indent=1))
    print('shot', name, pixmap.width(), 'x', pixmap.height(), sorted(boxes))


def cover_arm_view(ops):
    """The ARM VIEW draws nothing with no ROS: say what goes there."""
    body = ops.arm_body
    label = QLabel('(the 3D view of the arm shows here)', body)
    label.setAlignment(Qt.AlignCenter)
    label.setStyleSheet('color: #7d8aa6; font-size: 20px; background: #0a0f1c;')
    label.resize(body.size())
    label.show()
    follow = Follow(label)
    body.installEventFilter(follow)
    return label, follow


class Follow(QObject):
    """Keeps a cover the size of the widget it covers."""

    def __init__(self, label):
        super().__init__(label)
        self.label = label

    def eventFilter(self, watched, event):
        if event.type() == QEvent.Resize:
            self.label.resize(watched.size())
        return False


def capture():
    shell = SHELLS[0]
    ops = shell.ops_view
    window = ops.window()
    for w in shell.windows:
        w.resize(*SIZE)
    shell.set_ready(True)
    shell.set_arm_power(arm_sequence.ON_SCREEN)
    from arm_station.health import codes
    from arm_station.health.assessment import Finding
    shell.apply_findings([   # as test_log_strip.py's HEALTHY: ALL SYSTEMS GO
        Finding(codes.SUBSYSTEM_CONTROLLERS, codes.OK, 'CONTROLLERS_READY'),
        Finding(codes.SUBSYSTEM_ARM, codes.OK, 'ARM_READY'),
        Finding(codes.SUBSYSTEM_INPUT, codes.OK, 'CONTROLS_READY')])
    # What the arm's bridge would say: the tool flown, and its mode, which
    # TOOL and ARM POSES wait for (views.py, _show_tool and _draw_poses).
    ops.set_tool('adaptive_gripper')            # robot.launch.xml's default
    ops.control_panel.set_mode('CARTESIAN')
    cover = cover_arm_view(ops)
    missions = ops.mission_panel
    settle(20)

    # BLOCK CODE, as main() makes it with ROS (station_app.py).
    from arm_station.ui import block_code as block_code_ui
    block_code = block_code_ui.BlockCode(False, NoTurboWarp())
    missions.add_beside_corner(block_code.button)
    block_code.enabled_changed.connect(shell.note_code_mode)
    shutdown = window.findChild(QWidget, 'shutdownButton') or _by_text(window, 'SHUT DOWN')
    shoot('ops-welcome', window, {'block_code': block_code.button, 'shut_down': shutdown,
                                  'mission_panel': missions})
    block_code.toggle()
    settle(10)
    strip = _log_strip(window)
    shoot('ops-block-code-on', window, {'block_code': block_code.button,
                                        'shut_down': shutdown, 'log': strip},
          extra={'log_line': _line_box(window, 'BLOCK CODE ON')})
    block_code.toggle()
    settle(10)

    # The mission list, with the ARM VIEW out: SWITCH TO REAL ARM.
    missions.welcome_page.choose_button.click()     # as a person does: the ARM VIEW slides out
    settle(40)
    switch = _by_text(window, 'SWITCH TO REAL ARM')
    poses = _by_text(window, 'ARM POSES')
    tool = _by_text(window, 'TOOL')
    shoot('ops-missions', window, {'switch_real_arm': switch, 'arm_poses': poses,
                                   'tool_label': tool, 'mission_panel': missions,
                                   'options': missions.select_view.options_button,
                                   'block_code': block_code.button})

    # The Options menu.
    menu = missions.select_view.options_menu
    menu.popup(missions.select_view.options_button.mapToGlobal(QPoint(0, 0)))
    settle(10)
    clear = missions.select_view.clear_scores_action
    objects = missions.select_view.objects_action
    edit = missions.select_view.edit_action
    r = ratio(menu)
    extra = {}
    for key, action in (('clear_scores', clear), ('objects', objects), ('edit', edit)):
        g = menu.actionGeometry(action)
        extra[key] = [round(g.left() * r), round(g.top() * r),
                      round((g.right() + 1) * r), round((g.bottom() + 1) * r)]
    shoot('options-menu', menu, extra=extra)
    menu.hide()

    # A mission with Exploration Descent offered: its finished page.
    mission = next(m for m in missions._store.load_all().missions if m.name == 'First Flight')
    offered = dataclasses.replace(mission, lander_game=True)
    missions.start_mission(offered)
    settle(10)
    for _ in range(40):
        if missions.game_button.isVisible():
            break
        missions.next_step()
        settle(3)
    shoot('mission-finished-game', missions, {'game': missions.game_button,
                                              'choose_another': _by_text(
                                                  missions, 'CHOOSE ANOTHER MISSION')})
    missions.back_to_select()
    settle(10)

    # The mission form, scrolled to Exploration Descent's tick box: the
    # ARM VIEW put away, as the manual's first editor pictures had it, so the
    # form has the window's width.
    ops.arm_panel.set_retracted(True)
    settle(20)
    missions.edit_mission(mission)
    settle(20)
    editor = missions.editor
    box = editor.lander_box
    _scroll_to(box)
    shoot('editor-lander-box', missions, {'lander_box': box,
                                          'save': _by_text(missions, 'SAVE')})
    editor.lander_box.setChecked(True)
    shoot('editor-lander-box-ticked', missions, {'lander_box': box,
                                                 'save': _by_text(missions, 'SAVE')})

    capture_objects_editor()
    capture_lander()
    QApplication.instance().quit()
    return 0


def capture_objects_editor():
    from arm_station.objects.library import ObjectLibrary
    from arm_station.ui.objects_editor import ObjectsEditor
    from arm_station.cameras import tags as tag_views
    store = station_app.open_object_store()
    assert store is not None, 'no object store'
    library = ObjectLibrary(store, tag_views.load_names())
    editor = ObjectsEditor(store, library.reserved)
    editor.resize(1280, 860)
    editor.refresh()
    editor.show()
    settle(10)
    editor.new_object()
    settle(5)
    editor.name_edit.setText('Moon rock')
    editor.kind_edit.setText('A piece of rock from the Moon (a pretend one)')
    editor.facts_edit.setPlainText('Astronauts brought 382 kg of Moon rock back to Earth.\n'
                                   'The Moon has no wind, so footprints there stay for ages.')
    sizes = [editor.size_box.itemText(i) for i in range(editor.size_box.count())]
    print('tag sizes offered:', sizes)
    settle(5)
    shoot('objects-editor', editor, {
        'new_object': editor.new_button, 'name': editor.name_edit,
        'kind': editor.kind_edit, 'facts': editor.facts_edit,
        'size': editor.size_box, 'bar': editor.bar_edit,
        'save': editor.save_button, 'save_tag': editor.save_tag_button,
        'tag_label': editor.tag_label, 'list': editor.list_widget,
        'choose_picture': editor.choose_picture})
    editor.close()


def capture_lander():
    from arm_station.lander import app as lander_app
    from arm_station.lander.scores import Board
    board = Board(root=SCRATCH / 'lander')
    # Made-up players; the Space Cadets claimed as the game does, so the
    # name box suggests the next one, not one already on the board.
    for name, score, level, world in (('Comet Crew', 18450, 6, 'Mars'),
                                      ('Star Pilots', 12200, 4, 'Titan'),
                                      (None, 9100, 3, 'Europa'),
                                      ('Rocket Team', 6550, 2, 'Mars'),
                                      (None, 2300, 1, 'Moon')):
        board.record(name or board.claim_cadet_name(), score, level, world)
    win = lander_app.LanderWindow(board=board, seed=3)
    win.resize(*lander_app.WINDOW_SIZE)
    win.show()
    settle(10)
    page = win.start_page
    page.refresh()
    settle(5)
    print('lander start page children:',
          [(type(c).__name__, c.objectName(), getattr(c, 'text', lambda: '')())
           for c in page.findChildren(QWidget) if c.isVisible()][:40])
    shoot('lander-start', win, _named_children(page))

    # A game in flight: rocket on, slowing, over the pads.
    win.start_game('Comet Crew')
    view = win.view
    view.stop()                                  # stepped by hand, not by the clock
    from arm_station.lander import game as rules
    view.set_panel(0, False)
    for _ in range(2000):
        view.advance(1 / 60)
        game = view.game
        if game.state == rules.FLYING and game.time > 4.0:
            view.set_panel(0, game.lander.vy > 25)
        if (game.state == rules.FLYING and game.time > 6.0 and view.controls()[0]
                and game.safe_to_land() and game.lander.y > 300):
            break
    print('lander in flight: state', game.state, 'time', round(game.time, 2),
          'safe', game.safe_to_land(), 'at', round(game.lander.x), round(game.lander.y),
          'fuel', round(game.fuel_fraction, 2))
    view.update()
    settle(5)

    def world_box(x0, y0, x1, y1):
        a, b = view.from_world(x0, y0), view.from_world(x1, y1)
        p = view.mapTo(win, QPoint(0, 0))
        r = ratio(win)
        return [round((p.x() + a.x()) * r), round((p.y() + a.y()) * r),
                round((p.x() + b.x()) * r), round((p.y() + b.y()) * r)]
    W = rules.WIDTH
    extra = {
        'score': world_box(24, 14, 240, 76),
        'fuel': world_box(24, 86, 318, 112),
        'level': world_box(W / 2 - 190, 14, W / 2 + 190, 48),
        'landers': world_box(W - 40 - (game.lives - 1) * 44 - 22, 18, W - 18, 66),
        'status': world_box(W - 284, 76, W - 22, 138),
        'lander': world_box(game.lander.x - 30, game.lander.y - 34,
                            game.lander.x + 30, game.lander.y + 30),
    }
    from arm_station.lander.app import BUTTONS
    for name, (x, y, radius) in BUTTONS.items():
        extra[f'button_{name}'] = world_box(x - radius, y - radius, x + radius, y + radius)
    for i, pad in enumerate(game.pads):
        extra[f'pad_{i}'] = world_box(pad.x0, pad.y - 6, pad.x1, pad.y + 6)
        print('  pad', i, 'x', round(pad.x0), round(pad.x1), 'y', round(pad.y),
              'x', pad.multiplier)
    shoot('lander-flying', win, extra=extra)
    win.close()
    return win


def _named_children(widget):
    out = {}
    for c in widget.findChildren(QWidget):
        name = c.objectName()
        if name and c.isVisible() and name not in out:
            out[name] = c
    for attr in ('name_edit', 'start_button', 'close_button', 'table', 'scores'):
        w = getattr(widget, attr, None)
        if isinstance(w, QWidget):
            out[attr] = w
    return out


def _by_text(top, text):
    for w in top.findChildren(QWidget):
        get = getattr(w, 'text', None)
        if callable(get) and get().rstrip(' ▾') == text and w.isVisible():
            return w
    return None


def _log_strip(top):
    from arm_station.ui.log_strip import LogStrip
    strips = [w for w in top.findChildren(LogStrip) if w.isVisible()]
    return strips[0] if strips else None


def _line_box(top, words):
    """The box of the visible text holding `words`, in `top`'s picture."""
    from PyQt5.QtWidgets import QLabel
    for w in top.findChildren(QLabel):
        if words in w.text() and w.isVisible():
            print('  found', repr(w.text()), type(w).__name__)
            box = box_in(w, top)
            # The label is as wide as its row: only as far as its words go.
            words_px = w.fontMetrics().horizontalAdvance(w.text()) + w.contentsRect().left()
            box[2] = min(box[2], box[0] + round((words_px + 8) * ratio(top)))
            return box
    print('  no visible text with', words)
    return None


def _scroll_to(widget):
    from PyQt5.QtWidgets import QScrollArea
    parent = widget.parentWidget()
    while parent is not None and not isinstance(parent, QScrollArea):
        parent = parent.parentWidget()
    if parent is not None:
        parent.ensureWidgetVisible(widget, 50, 200)
    settle(5)


def main():
    import atexit
    import shutil
    atexit.register(shutil.rmtree, SCRATCH, True)
    station_app.ShellController = Shell
    station_app.LanderLauncher = NoLander
    QApplication.exec_ = lambda self: capture()
    return station_app.main(['--no-ros'])


if __name__ == '__main__':
    code = main()
    print('done', code)
    sys.exit(code or 0)
