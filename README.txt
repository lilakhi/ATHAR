ATYAB   /   003     ATHAR    0.1
Windows x64 prototype | Python 3.11+ with Tk | No pip packages

1. Extract all files to a folder. Keep the icon and scripts together.
2. Double-click Start.cmd. If Python is missing, install the 64-bit
   Windows version from https://www.python.org/downloads/windows/
   with Tcl/Tk and the launcher. Run Start.cmd again.
3. Approve counting on first launch. Hide to tray or close with X.
   Right-click the teal A beside the clock (look under ^) to reopen.
   On subsequent launches ATHAR starts in the tray. Exit stops it.
   It does not add itself to Windows startup or need admin rights.

TRY IT
Open Notepad and type a few words. Click a few times and reopen the
dashboard. The dashboard clicks count too. Exit and relaunch to check
that the totals survived. To diagnose launch errors open a terminal in
this folder and run py -3 athar.py. Run py -3 test_engine.py for tests.

RULES
1 XP per key-down or mouse button press. Holding a key can repeat.
Scripting and Precision level independently. Overall XP adds both and
earned bonuses. Level costs start at 500 and rise by 500 each level.
Mouse movement and scrolling interrupt rest without earning XP.

Prayer settings are optional and off by default. Use local 24-hour
times in order. Update them when the masjid schedule or time zone
changes. Check Windows notifications if reminders do not appear.
These are game windows from each reminder to the next, including Isha
across midnight. They are not rulings on prayer deadlines.
While running, let the PC sit awake without input for 15 continuous
minutes within a window. ATHAR samples Windows idle time every half
second. Give it an extra second before returning. +25 overall XP once
per dated reminder. A new break after a reward requires new activity.
Quitting or sleep gaps reset unfinished breaks. No verification of
worship, penalty, offline XP or multiplier. Local saves can be edited.

PRIVACY
Windows Raw Input delivers device packets. ATHAR inspects event flags
and discards the packet, including keyboard identity data. Counts can
include password fields. No key values, text, file names, app names,
URLs or coordinates are logged. No network calls. Windows may retain
reminder notifications. Only totals, claimed window IDs and settings
live in %LOCALAPPDATA%\Atyab\ATHAR\progress.json. Autosave every
10 seconds when active, on hide, on reward and on Exit. To remove it,
exit, delete the extracted folder and optionally delete that save.
