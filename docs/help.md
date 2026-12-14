# Getting Help

If a page's steps did not fix it, stop there. Then:

1. **Search the engineering notes for the words on the screen.** The team
   that built the exhibit wrote down, beside the station's code, what went
   wrong while building it and how each problem was fixed:
   [Engineering Notes](software/index.md#engineering-notes). On the
   station computer, paste this into a terminal
   ([Terminal Commands](maintain/type-a-command.md)), but before
   pressing **Enter**, change `the words on the screen` to a few words
   copied from the message, keeping the quote marks:

    ```bash
    grep -rliF "the words on the screen" ~/arm_ws/docs ~/arm_ws/CLAUDE.md
    ```

    It lists the files that hold those words. If it lists nothing, try
    fewer words. Open a file from the **Files** app (**Home**, then
    **arm_ws**, then **docs**), and find the words in it with **Ctrl+F**.
    The notes are written for whoever works on the code, so they are long
    and technical.

2. **Contact the team.** Its members may still answer, but they may have
   moved on, and as the years go by an answer grows less likely: do not
   count on one.

    - **Email:** [davis420ben@gmail.com](mailto:davis420ben@gmail.com)
    - **Text:** 770.688.5304

    Tell them:

    - which page of this manual you followed, and the step where it went wrong
    - what the screen says: a photo of the screen is best
    - what the arm is doing: still, floppy, or moving
