"""The manual's marked-up screenshots, from the captures.

    python3 make_pictures.py <captures folder> [name ...]

Each function below is one picture in docs/: which capture, what is cut
away, and what is ringed and labelled. A label that names a button or a
box uses the screen's own words for it, as its page does. A picture whose
capture is missing is skipped, with a line saying so.
"""

from pathlib import Path
import sys

from annotate import Picture

DOCS = Path(__file__).resolve().parents[2] / 'docs'
OPERATE = DOCS / 'operate' / 'images'
REPRODUCE = DOCS / 'reproduce' / 'images'
PICTURES = {}


def picture(fn):
    PICTURES[fn.__name__.replace('_', '-')] = fn
    return fn


# --- Block Coding ---------------------------------------------------------------

@picture
def block_code_button(raw):
    pic = Picture(raw / 'ops-welcome.png')
    pic.label('Press BLOCK CODE', near='block_code', side='below', gap=30, ring=True)
    pic.save(OPERATE / 'block-code-button.png')


@picture
def block_code_on(raw):
    pic = Picture(raw / 'ops-block-code-on.png')
    pic.label('Now it reads STOP BLOCK CODE', near='block_code', side='below', gap=30,
              ring=True)
    pic.label('The MISSION LOG says BLOCK CODE ON', near='log_line', side='above', gap=34,
              ring=True)
    pic.save(OPERATE / 'block-code-on.png')


# TurboWarp 1.17.1 at 1440x900 (capture_turbowarp.py), with the Arm group
# chosen in the list. Labels go where the window is empty: the menu bar over
# the green flag, the flyout's foot, the gap under the starter program, and
# the stage's floor.

@picture
def turbowarp_editor(raw):
    pic = Picture(raw / 'turbowarp-editor.png')
    groups = ['category:' + g for g in ('Arm', 'Tool', 'Things', 'World', 'Mission')]
    assert all(g in pic.boxes for g in groups), sorted(pic.boxes)
    pic.ring('green_flag')
    pic.ring('stop')
    pic.label('Run', at=(1860, 48), to=[])
    pic.label('Stop', at=(2170, 48), to=[])
    # Ringed close: the column is only 122 px wide, and a ring at the usual
    # pad runs off the picture's edge and over My Blocks.
    x0, y0, x1, y1 = _union(pic, groups)
    pic.ring((x0 + 12, y0 + 4, x1 - 10, y1), pad=2)
    # From below, at the ring's foot: an arrow ends 9 px past its target, and
    # one from the right ended on the list's blocks.
    pic.label("The arm's\nblocks", at=(215, 1580), to=(x0 + 38, y1 + 4, x1 - 36, y1 + 10))
    pic.label('The starter program', near='top:event_whenflagclicked', side='below', gap=20,
              to=(_union(pic, ['top:event_whenflagclicked', 'comment:0']),), ring=True)
    pic.label('The arm on the screen', at=(2290, 850), to=[])
    pic.save(OPERATE / 'turbowarp-editor.png')


@picture
def turbowarp_file_menu(raw):
    pic = Picture(raw / 'turbowarp-file-menu.png', display=560)
    pic.crop((0, 0, 1500, 640))
    # Each arrow ends at its item's right end, not at the corner nearest the label.
    def right_end(name, out=0):
        x0, y0, x1, y1 = pic.boxes[name]
        return (x1 - 12 + out, (y0 + y1) / 2 - 7, x1 + out, (y0 + y1) / 2 + 7)
    pic.ring('file:Save as...')
    pic.label('Opens a saved program', at=(1080, 150), to=right_end('file:Load from your computer'))
    pic.label('Not this one: Robot arm\nis put back every time', at=(1080, 335),
              to=right_end('file:Save to Robot arm.sb3'))
    pic.label('This one, with a new name', at=(1080, 540), to=right_end('file:Save as...', 16))
    pic.save(OPERATE / 'turbowarp-file-menu.png')


def _union(pic, names):
    boxes = [pic.boxes[n] for n in names]
    return (min(b[0] for b in boxes), min(b[1] for b in boxes),
            max(b[2] for b in boxes), max(b[3] for b in boxes))


# --- Exploration Descent ----------------------------------------------------------

@picture
def game_offer_tick(raw):
    pic = Picture(raw / 'editor-lander-box-ticked.png')
    pic.crop((0, 420, 2460, 1118))
    pic.label('Tick this box', at=(2060, 490), to='lander_box', ring=True)
    pic.label('Then press SAVE', near='save', side='above', gap=40, ring=True)
    pic.save(OPERATE / 'game-offer-tick.png')


@picture
def game_finished_page(raw):
    pic = Picture(raw / 'mission-finished-game.png', display=480)
    pic.label('Opens the game', near='game', side='above', gap=60, ring=True)
    pic.save(OPERATE / 'game-finished-page.png')


@picture
def game_start_page(raw):
    pic = Picture(raw / 'lander-start.png')
    pic.label('The ten best scores', at=(250, 300), to='landerScores')
    pic.label('A name, or nothing\nfor the next Space Cadet', near='name_edit', side='below',
              gap=80, ring=True)
    pic.label('Then START', near='start_button', side='below', gap=80, ring=True)
    pic.label('CLOSE GAME', near='close_button', side='left', gap=40, ring=True)
    pic.save(OPERATE / 'game-start-page.png')


@picture
def game_playing(raw):
    pic = Picture(raw / 'lander-flying.png')
    pic.label('Score', near='score', side='right', gap=40, to='score')
    pic.label('Fuel left', near='fuel', side='below', gap=30)
    pic.label('Landers left', near='landers', side='left', gap=40)
    pic.label('SAFE TO LAND, TOO FAST\nor STAND UP STRAIGHT', near='status', side='below',
              gap=70, ring=True)
    pic.label('Lean left and right', at=(760, 1110), to=['button_left', 'button_right'])
    pic.label('Fire the rocket', near='button_thrust', side='above', gap=40)
    pic.label('Land on a glowing pad:\n×2 and ×5 pads score more', at=(1000, 820),
              to=['pad_0', 'pad_1', 'pad_2'])
    pic.save(OPERATE / 'game-playing.png')


@picture
def game_clear_scores(raw):
    pic = Picture(raw / 'options-menu.png', display=372)
    pic.ring('clear_scores', pad=1)
    pic.save(OPERATE / 'game-clear-scores.png')


# --- Daily Startup ----------------------------------------------------------------

@picture
def switch_to_real_arm(raw):
    pic = Picture(raw / 'ops-missions.png', display=620)
    pic.crop((0, 0, 1270, 330))
    pic.label('SWITCH TO REAL ARM, then Yes', at=(1000, 240), to='switch_real_arm',
              ring=True)
    pic.label('Later: ARM POSES, then GO HOME', at=(300, 240), to='arm_poses', ring=True)
    pic.save(OPERATE / 'switch-to-real-arm.png')


# --- Object Tags --------------------------------------------------------------------

@picture
def objects_editor(raw):
    pic = Picture(raw / 'objects-editor.png')
    fields = _union(pic, ['name', 'kind', 'facts'])
    pic.label('NEW OBJECT', near='new_object', side='above', gap=60, ring=True)
    pic.label('Name, What it is, Facts', at=(470, 300), to=(fields,), ring=True)
    pic.label('Tag prints at', at=(470, 900), to='size', ring=True)
    pic.label('The 100 mm bar measured\n(after printing)', at=(470, 1120), to='bar',
              ring=True)
    pic.label('SAVE TAG AS...:\nonto the USB stick', near='save_tag', side='right',
              gap=30, ring=True)
    pic.save(REPRODUCE / 'objects-editor.png')


def main():
    raw = Path(sys.argv[1]).resolve()
    names = sys.argv[2:] or list(PICTURES)
    for name in names:
        fn = PICTURES[name]
        try:
            fn(raw)
        except FileNotFoundError as missing:
            print(f'skipped {name}: no capture ({missing.filename})')


if __name__ == '__main__':
    main()
