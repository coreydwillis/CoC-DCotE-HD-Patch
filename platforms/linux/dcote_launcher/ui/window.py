"""The launcher window: setup until a game is chosen, then the Windows launcher's layout with native GNOME parts."""
import os
from pathlib import Path

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
gi.require_version("Graphene", "1.0")
from gi.repository import Adw, Gio, GLib, Graphene, Gtk  # noqa: E402

from ..core import config, data, game  # noqa: E402
from ..core.i18n import t  # noqa: E402
from . import pages  # noqa: E402
from .setup import SetupView  # noqa: E402
from .widgets import PAGES, PLATFORM, button, hero, open_uri  # noqa: E402

DEMO_DISPLAY = "~/Games/Heroic/Call of Cthulhu - DCotE"


class LauncherWindow(Adw.ApplicationWindow):
    def __init__(self, app, options):
        super().__init__(application=app, title=t("app_title"))
        self.set_default_size(1000, 760)
        self.set_size_request(360, 480)
        self.options = options
        self.demo = Path(options.demo).resolve() if options.demo else None
        self.cfg = {} if self.demo else config.load()
        self.game_dir = self.demo or (Path(self.cfg["game"]) if self.cfg.get("game") else None)
        self.game_check = game.check(self.game_dir) if self.game_dir else game.GameCheck()

        self.root = Gtk.Stack(transition_type=Gtk.StackTransitionType.CROSSFADE)
        self.set_content(self.root)
        self.setup = SetupView(self)
        self.root.add_named(self.setup, "setup")
        self._build_main()

        # narrow windows show the page list or a page, as GNOME apps do
        bp = Adw.Breakpoint.new(Adw.BreakpointCondition.parse("max-width: 640sp"))
        bp.add_setter(self.split, "collapsed", True)
        self.add_breakpoint(bp)

        if self.game_dir:
            self.root.set_visible_child_name("main")
        else:
            self.root.set_visible_child_name("setup")
            self.setup.start_search()

        if options.snapshot:
            self._snapshots = None
            GLib.timeout_add(1200, self._snapshot_step)

    # ---- main view --------------------------------------------------------------------------------------------

    def _build_main(self):
        self.split = Adw.NavigationSplitView(min_sidebar_width=220, max_sidebar_width=260)

        self.nav = Gtk.ListBox(css_classes=["navigation-sidebar"], selection_mode=Gtk.SelectionMode.SINGLE)
        for _name, key, icon in PAGES:
            box = Gtk.Box(spacing=12)
            box.append(Gtk.Image.new_from_icon_name(icon))
            box.append(Gtk.Label(label=t(key), xalign=0))
            self.nav.append(Gtk.ListBoxRow(child=box))
        self.nav.connect("row-selected", self._on_nav)
        sidebar = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        sidebar.append(Gtk.ScrolledWindow(child=self.nav, vexpand=True, hscrollbar_policy=Gtk.PolicyType.NEVER))
        motto = Gtk.Label(label=t("motto"), xalign=0, wrap=True, css_classes=["motto", "dim-label", "caption"])
        motto.set_margin_start(18)
        motto.set_margin_bottom(18)
        sidebar.append(motto)
        side_view = Adw.ToolbarView(content=sidebar)
        side_header = Adw.HeaderBar()
        side_header.set_title_widget(Adw.WindowTitle(title=t("hero_title"), subtitle=t("preview_badge", PLATFORM)))
        side_view.add_top_bar(side_header)
        self.split.set_sidebar(Adw.NavigationPage(child=side_view, title=t("app_title")))

        self.stack = Gtk.Stack(vexpand=True, transition_type=Gtk.StackTransitionType.CROSSFADE)
        self._fill_pages()
        body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        body.append(hero(t("hero_launcher", data.product()["version"])))
        body.append(self.stack)

        content = Adw.ToolbarView(content=body)
        self.page_title = Adw.WindowTitle(title=t(PAGES[0][1]))
        header = Adw.HeaderBar()
        header.set_title_widget(self.page_title)
        content.add_top_bar(header)
        banner = Adw.Banner(title=t("preview_short", PLATFORM), button_label=t("preview_roadmap"), revealed=True)
        banner.connect("button-clicked", lambda *_: self.open_uri(data.product()["roadmap"]))
        content.add_top_bar(banner)

        bar = Gtk.ActionBar()
        bar.pack_start(Gtk.Label(label=t("later_tip"), css_classes=["dim-label", "caption"]))
        bar.pack_end(button(t("btn_play"), icon="media-playback-start-symbolic", sensitive=False, suggested=True))
        bar.pack_end(button(t("btn_apply"), icon="document-save-symbolic", sensitive=False))
        content.add_bottom_bar(bar)
        self.content_page = Adw.NavigationPage(child=content, title=t(PAGES[0][1]))
        self.split.set_content(self.content_page)

        self.main = self.split
        self.root.add_named(self.main, "main")
        self.nav.select_row(self.nav.get_row_at_index(0))

    def _fill_pages(self):
        """(Re)builds the pages, which show the chosen game."""
        current = self.stack.get_visible_child_name()
        child = self.stack.get_first_child()
        while child is not None:
            following = child.get_next_sibling()
            self.stack.remove(child)
            child = following
        for name, key, _icon in PAGES:
            self.stack.add_titled(pages.BUILDERS[name](self), name, t(key))
        if current:
            self.stack.set_visible_child_name(current)

    def _on_nav(self, _box, row):
        if row is None:
            return
        name, key, _icon = PAGES[row.get_index()]
        self.stack.set_visible_child_name(name)
        self.page_title.set_title(t(key))
        self.content_page.set_title(t(key))
        self.split.set_show_content(True)

    def show_page(self, index: int):
        self.root.set_visible_child_name("main")
        self.nav.select_row(self.nav.get_row_at_index(index))

    # ---- actions the pages use --------------------------------------------------------------------------------

    def display(self, folder) -> str:
        """A folder as shown: the home folder as ~, and the screenshot copy under a neutral path."""
        if folder is None:
            return ""
        if self.demo and Path(folder).resolve() == self.demo:
            return DEMO_DISPLAY
        home = str(Path.home())
        text = str(folder)
        return "~" + text[len(home):] if text.startswith(home + os.sep) else text

    def open_uri(self, uri: str):
        open_uri(self, uri)

    def open_game_folder(self):
        if self.game_dir:
            self.open_uri(Gio.File.new_for_path(str(self.game_dir)).get_uri())

    def change_game(self):
        self.root.set_visible_child_name("setup")
        self.setup.start_search()

    def use_game(self, folder):
        self.game_dir = Path(folder)
        self.game_check = game.check(self.game_dir)
        if not self.demo:
            self.cfg["game"] = str(self.game_dir)
            config.save(self.cfg)
        self._fill_pages()
        self.root.set_visible_child_name("main")

    # ---- screenshots (--snapshot) -----------------------------------------------------------------------------

    def _snapshot_step(self):
        if self._snapshots is None:
            self._snapshots = [("setup", lambda: self._show_demo_setup())]
            self._snapshots += [(name, (lambda i=i: self.show_page(i))) for i, (name, _k, _ic) in enumerate(PAGES)]
            self._pending = None
        if self._pending:
            self._save_png(self._pending)
        if not self._snapshots:
            self.close()
            return False
        name, show = self._snapshots.pop(0)
        show()
        self._pending = name
        GLib.timeout_add(700, self._snapshot_step)
        return False

    def _show_demo_setup(self):
        self.root.set_visible_child_name("setup")
        if self.game_dir:
            self.setup.show_results([game.FoundGame(self.game_dir, "heroic", self.game_check)])

    def _save_png(self, name: str):
        scheme = "dark" if Adw.StyleManager.get_default().get_dark() else "light"
        os.makedirs(self.options.snapshot, exist_ok=True)
        widget = self.root
        w, h = widget.get_width(), widget.get_height()
        snap = Gtk.Snapshot()
        Gtk.WidgetPaintable.new(widget).snapshot(snap, w, h)
        node = snap.to_node()
        if node is None:
            return
        rect = Graphene.Rect().init(0, 0, w, h)
        texture = self.get_renderer().render_texture(node, rect)
        texture.save_to_png(os.path.join(self.options.snapshot, "linux-%s-%s.png" % (name, scheme)))
