# Type a command in the terminal

A few jobs in this manual are done with a command in a window called the
**terminal**: checking the arm's cords, for example. Copy the command from
the manual and paste it in. These steps are for the station computer, and
any other computer running Ubuntu.

!!! check "To check: drafted by Claude"
    - [ ] On the station computer, open the Manual icon and check that a
          copy button shows at the top right of a grey command box, and
          that what it copies pastes into the terminal whole

## Run a command

1. **Open a terminal:** press **Ctrl+Alt+T**. A window opens, with a line
   that ends in **$**. Commands go after the **$**.
2. **Copy the command** from the grey box in the manual: point at the box,
   and click the copy button at its top right. (Or select the whole command
   with the mouse and press **Ctrl+C**.)
3. **Paste it into the terminal: Ctrl+Shift+V.** Plain Ctrl+V does not
   work in a terminal. Right-click, then **Paste**, works too.
4. Press **Enter**.
5. **Wait for a new line ending in $.** That means it has finished. The
   lines just above it say whether it worked; the manual's page says what
   to look for.

If you are reading the manual on paper or on another device, type the
command instead, exactly as it is: every space, dot, dash and capital
letter counts.

!!! warning "Leave the terminal open until it has finished"
    Closing the window stops a command that is still running. Wait for the
    new line ending in **$**, then close it.

## Keys in the terminal

| Key | Does |
|---|---|
| **Ctrl+Shift+V** | pastes |
| **Enter** | runs what you pasted or typed |
| **Ctrl+C** | **stops** the command that is running. In the terminal it does not copy |
| **↑** (up arrow) | brings back the last command, to run it again |

## If it asks for a password

A line like **[sudo] password for ...:** asks for this computer's own
password, the one you log in with. Type it and press **Enter**. **Nothing
shows while you type it**, not even dots: that is normal.

## If it says something went wrong

| It says | What happened | Do this |
|---|---|---|
| **No such file or directory** | Part of the command is missing, or that folder is not on this computer | Copy the command again with the copy button, and paste it into a new terminal |
| **command not found** | The first word is mistyped, or the program is not installed | Copy it again. If it says the same, ask the team |
| **Permission denied** | The program is not allowed to run | Ask the team |
| A line starting with **>** and nothing happens | Part of the command did not paste, often a closing quote mark | Press **Ctrl+C**, then copy and paste it again |
| Nothing new for a long time | Some commands take minutes; the page says how long | Wait. If it is much longer than the page says, press **Ctrl+C** and ask the team |
