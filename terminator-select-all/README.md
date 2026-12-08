# terminator-select-all

Adds Select All to the right-click menu in [Terminator](https://gnome-terminator.org/), right below Paste.
Terminator has no Select All in that menu, no keyboard shortcut for it and no setting to add one, so this is a
small plugin.

```
Copy           Shift+Ctrl+C
Paste          Shift+Ctrl+V
Select All                     <- new
──────────────
Set Window Title
...
```

It selects everything in the terminal, the scrollback included. Shift+Ctrl+C, or Copy in the same menu, then copies
the whole history, for example a long build or test log.

The plugin is the one file `select_all.py`. Terminator loads it from `~/.config/terminator/plugins/`.

## Install

```bash
mkdir -p ~/.config/terminator/plugins
cp select_all.py ~/.config/terminator/plugins/
```

Then switch it on: right-click, open Preferences, go to the Plugins tab, tick SelectAll and close the window.
Restart Terminator if Select All doesn't show on the next right-click.

Instead of ticking the box, you can add `SelectAll` to the `enabled_plugins` line under `[global_config]` in
`~/.config/terminator/config`, with Terminator closed. Terminator rewrites that file when it saves its
preferences, so don't edit it while Terminator is running.

## Undo

Untick SelectAll on the Plugins tab of Preferences, then:

```bash
rm ~/.config/terminator/plugins/select_all.py
```

## How it works

Terminator calls every enabled `terminal_menu` plugin while it builds the right-click menu, after it has added Copy
and Paste. The plugin inserts its entry right after the item labelled `_Paste` and, when clicked, calls
`select_all()` on the terminal's VTE widget. Terminator translates the Paste label through the same `_()` the
plugin uses, so it finds the item in other languages too. If it can't find Paste (a future Terminator could build
the menu differently), the entry goes to the bottom of the menu instead, next to Custom Commands.

## Tested

By hand on 2026-12-08, on the Ubuntu 24.04 desktop: Select All shows right below Paste, and clicking it selects
the terminal text.

Before that, it'd only been checked on a virtual display, on Ubuntu 24.04 with Terminator 2.1.3 (the Ubuntu
package): Terminator's own menu code built the menu with the plugin enabled, Select All came right after Paste, and
clicking it selected the terminal text.
