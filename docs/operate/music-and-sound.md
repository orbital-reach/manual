# Music and Sound

The station can play a song while no mission is open, a song for each
mission, and a song for a mission's finished page. It can also read mission
pages aloud, and make a sound for tagged objects.

## Volume { #how-loud }

- **Volume**, the sky-blue slider in CONTROLS (see
  [Arm Controls](control-the-arm.md)), turns all of the station's sound
  down together, and nothing else on the computer. All the way left is
  **OFF**. The station remembers where you left it.
- The sound changes **a moment after** the slider moves, from the screen
  or the control panel. That is normal: give it a moment before moving it
  further.
- No sound, or too quiet with **Volume** at the top: see
  [No Sound](#no-sound).

## Muting the Music { #turn-the-music-off-for-a-while }

In **Options**, tick **Mute the background music** (it asks for the PIN).
Every song goes quiet: between missions, in missions, and on finished
pages. LISTEN and the objects' sounds still play. Untick it to bring the
music back. The station remembers it, even after a restart.

## Song Schedule

| Sound | When it plays | Where you set it |
|---|---|---|
| **The song between missions** | while no mission is open, over and over | Options, **Music between missions** |
| **A mission's song** | from the moment its mission opens until it closes, over and over | the mission's own page: [Mission Editing](make-a-mission.md) |
| **A finished-page song** | from **MISSION ACCOMPLISHED** until the students choose another mission | the same page |
| **LISTEN** | when someone presses **LISTEN** on a mission page | nothing to set |
| **An object's sound** | when its tag is scanned, and quietly before | **Objects and tags...**: [below](#an-objects-sound) |

A mission with no song of its own is silent while it is open. A mission
with no finished-page song keeps its own song playing to the end.

The music plays at half its recorded loudness, so that the LISTEN voice is
louder than it, and drops lower still while the voice reads.

## Choosing the Song Between Missions

Press **Options**, point at **Music between missions**, and choose a song.
The one playing has a tick beside it. **No music** plays nothing between
missions. Either asks for the PIN.

## Adding Songs

**You need:** the song as a file (MP3 is the usual kind), on a USB stick or
already on the station computer, and the station PIN.

1. In the mission list, press **Options**, then point at **Music between
   missions**.

    ![The Music between missions menu](images/music-menu.png){ .framed width="420" }

2. Choose **Add a song from a file...** It asks for the PIN.
3. Find the song and open it. A USB stick is usually under **/media**.
4. The station copies the song into its own music folder and plays it
   straight away (unless a mission is open). You can take the USB stick out
   afterwards.

The song shows in the menu by its file name. A file called
`space_walk.mp3` shows as **Space Walk**.

## Song File Types

- **Kinds:** MP3, M4A, OGG, Opus, FLAC or WAV.
- **Size:** up to 50 MB. An MP3 of a song is usually 3 to 10 MB.

A file that is not one of these, is too big, or is not really music inside
is refused, and the message strip under the mission list says why.

## Song Folder { #where-the-songs-are-kept }

The songs for between missions are in this folder on the station computer:

```text
~/.local/share/arm_station/music
```

The last line of the **Music between missions** menu says the same. You
can also copy songs into that folder with the file manager, and delete
them from it.

**To open the folder:** press **Ctrl+Alt+T**, paste this with
**Ctrl+Shift+V**, and press **Enter**
([Terminal Commands](../maintain/type-a-command.md)). The folder
opens in the file manager:

```bash
mkdir -p ~/.local/share/arm_station/music && xdg-open ~/.local/share/arm_station/music
```

Or, in the file manager itself: open **Home**, press **Ctrl+H** to show
hidden folders, then open **.local**, **share**, **arm_station** and
**music**.

A song copied there shows in the menu the next time you open it, with no
restart needed. To remove a song, delete it from the folder.

A mission's own songs are kept with the mission, in
`~/.local/share/arm_station/missions/<the mission's name>/music`. Change
those from the mission's page, not from the folder.

## Object Sounds { #an-objects-sound }

A tagged object (see [Object Tags](../reproduce/print-a-tag.md))
can have a sound of its own, from the same kinds of file as the songs.

1. **Options**, then **Objects and tags...**, and choose the object.
2. Under **Sound**, press **Choose a sound** and pick the file.
3. **Heard before it is scanned too** starts ticked: the object plays
   quietly once a camera sees its tag, and louder as the arm comes near.
   Untick it if it should play only when a student scans the object.
4. Press **SAVE**.

To silence every object at once, tick **Mute the objects' sounds** in
**Options**.

## No Sound { #no-sound }

Nothing is heard from the station, or it is too quiet with **Volume** at
the top. Check each of these:

- **Volume on the screen**, the sky-blue slider in CONTROLS: it may be at
  **OFF**, or low. Drag it to the right. If CONTROLS is folded to one
  line, press **▲** at its right end to open it.
- **AUDIO on the control panel** (slider 23): moving it moves **Volume**
  on the screen too, so it may have been slid down to SOFT. Slide it up
  toward LOUD. See [Control Panel](control-panel.md#mission).
- **The computer's own volume**, which is separate from the station's:
  click the top right corner of the screen, and drag the slider beside the
  speaker symbol all the way to the right. If the sound is muted, click
  the speaker symbol to unmute it.
- **Only the music, or only the objects, is silent:** in **Options**,
  **Mute the background music** or **Mute the objects' sounds** may be
  ticked ([above](#turn-the-music-off-for-a-while)). A mission with no
  song of its own is silent while it is open, which is normal.
