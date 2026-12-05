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


# The two TurboWarp pictures have never been made: capture_turbowarp.py has
# not run yet, so the box names here (category:..., stack:0, menu:File) are
# its own guesses, to check against its first .json.

@picture
def turbowarp_editor(raw):
    pic = Picture(raw / 'turbowarp-editor.png')
    b = pic.boxes
    pic.label('Green flag: runs the program', near='green_flag', side='below', gap=40,
              ring=True)
    pic.label('Stop sign: stops it', near='stop', side='right', gap=60, ring=True)
    arm_groups = [k for k in b if k.startswith('category:')][-5:]
    pic.label("The arm's blocks:\nfive coloured groups", near=arm_groups[2], side='right',
              gap=40, to=(_union(pic, arm_groups),), ring=False)
    pic.ring(_union(pic, arm_groups))
    pic.label('The starter program', near='stack:0', side='below', gap=24, ring=True)
    pic.label('The arm on the screen', near='stage', side='below', gap=-70, to=[])
    pic.label('File, then Save to\nyour computer', near='menu:File', side='below', gap=50,
              ring=True)
    pic.save(OPERATE / 'turbowarp-editor.png')


@picture
def turbowarp_file_menu(raw):
    pic = Picture(raw / 'turbowarp-file-menu.png')
    save = next(k for k in pic.boxes if k.startswith('file:Save to your computer'))
    pic.crop(_union(pic, ['menu:File', save]), margin=200)
    pic.label('Save to your computer', near=save, side='right', gap=40, ring=True)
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
