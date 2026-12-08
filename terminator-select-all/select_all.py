"""Terminator plugin: adds "Select All" to the terminal right-click menu, just below "Paste".

Install: copy this file to ~/.config/terminator/plugins/, then tick "SelectAll" in
Preferences -> Plugins. See README.md.
"""
import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk

import terminatorlib.plugin as plugin
from terminatorlib.translation import _

AVAILABLE = ['SelectAll']


class SelectAll(plugin.MenuItem):
    """Right-click menu entry that selects the whole terminal, scrollback included."""
    capabilities = ['terminal_menu']

    def callback(self, menuitems, menu, terminal):
        item = Gtk.MenuItem.new_with_mnemonic(_('Select _All'))
        item.connect('activate', lambda _widget: terminal.vte.select_all())
        item.show()

        # Terminator has already added Copy and Paste when it calls plugins, so put the entry
        # right after Paste. Terminator labels it _('_Paste'), so this also works in other languages.
        for position, child in enumerate(menu.get_children()):
            if isinstance(child, Gtk.MenuItem) and child.get_label() == _('_Paste'):
                menu.insert(item, position + 1)
                return

        # Paste not found (a future Terminator may build the menu differently): Terminator then
        # puts this entry at the bottom of the menu, with the other plugin entries.
        menuitems.append(item)
