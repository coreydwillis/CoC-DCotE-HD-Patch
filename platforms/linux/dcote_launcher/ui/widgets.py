"""Building blocks shared by the launcher's views: the hero header and preference rows in the Windows layout."""
import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Adw, Gio, Gtk  # noqa: E402

from ..core.i18n import t  # noqa: E402

# the same pages, in the same order, as the Windows launcher; icons from the Adwaita icon theme
PAGES = [
    ("graphics", "nav_gfx", "video-display-symbolic"),
    ("sound", "nav_audio", "audio-speakers-symbolic"),
    ("mouse-keyboard", "nav_mouse", "input-keyboard-symbolic"),
    ("controller", "nav_pad", "input-gaming-symbolic"),
    ("game", "nav_game", "applications-games-symbolic"),
    ("mods", "nav_mods", "application-x-addon-symbolic"),
    ("about", "nav_info", "help-about-symbolic"),
]

PLATFORM = "Linux"


def hero(subtitle: str) -> Gtk.Widget:
    """The dark header with the game's name, as on Windows: kicker, title and a subtitle line."""
    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2, css_classes=["hero"])
    box.set_margin_top(12)
    box.set_margin_start(12)
    box.set_margin_end(12)
    box.append(Gtk.Label(label=t("hero_kicker"), xalign=0, css_classes=["kicker"]))
    box.append(Gtk.Label(label=t("hero_title"), xalign=0, css_classes=["title-1"]))
    box.append(Gtk.Label(label=subtitle, xalign=0, css_classes=["subtitle"]))
    return box


def prefix_icon(row: Adw.PreferencesRow, icon: str) -> None:
    if icon:
        row.add_prefix(Gtk.Image.new_from_icon_name(icon))


def combo(title: str, items, selected: int = 0, subtitle: str = "", icon: str = "", sensitive=False) -> Adw.ComboRow:
    row = Adw.ComboRow(title=title, model=Gtk.StringList.new(list(items)), selected=selected)
    if subtitle:
        row.set_subtitle(subtitle)
    prefix_icon(row, icon)
    row.set_sensitive(sensitive)
    return row


def switch(title: str, active: bool, subtitle: str = "", icon: str = "") -> Adw.SwitchRow:
    row = Adw.SwitchRow(title=title, active=active)
    if subtitle:
        row.set_subtitle(subtitle)
    prefix_icon(row, icon)
    row.set_sensitive(False)
    return row


def action(title: str, subtitle: str = "", icon: str = "", *suffixes: Gtk.Widget) -> Adw.ActionRow:
    row = Adw.ActionRow(title=title)
    if subtitle:
        row.set_subtitle(subtitle)
        row.set_subtitle_selectable(False)
    prefix_icon(row, icon)
    for widget in suffixes:
        widget.set_valign(Gtk.Align.CENTER)
        row.add_suffix(widget)
    return row


def button(label: str, on_click=None, icon: str = "", sensitive=True, suggested=False) -> Gtk.Button:
    b = Gtk.Button()
    if icon:
        b.set_child(Adw.ButtonContent(icon_name=icon, label=label))
    else:
        b.set_label(label)
    if suggested:
        b.add_css_class("suggested-action")
    if on_click:
        b.connect("clicked", lambda *_: on_click())
    b.set_sensitive(sensitive)
    if not sensitive:
        b.set_tooltip_text(t("later_tip"))
    return b


def open_uri(window: Gtk.Window, uri: str) -> None:
    try:
        Gtk.UriLauncher.new(uri).launch(window, None, None, None)
    except (AttributeError, TypeError):
        Gio.AppInfo.launch_default_for_uri(uri, None)
