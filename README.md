# Dark Corners of the Earth Complete Launcher

A one-stop launcher for **Call of Cthulhu: Dark Corners of the Earth** (2005, PC) on Windows 10 and 11.

[![License: PolyForm Noncommercial 1.0.0](https://img.shields.io/badge/license-PolyForm%20Noncommercial-blue.svg)](LICENSE)
![Platform: Windows 10 and 11](https://img.shields.io/badge/platform-Windows%2010%20%7C%2011-lightgrey.svg)
![Game: GOG release](https://img.shields.io/badge/game-GOG%201.0(A)-8a2be2.svg)

One setup fixes the game's common problems, runs it at your monitor's resolution, and adds settings the original
never had. The same launcher plays mod packs made with [DCoTE Mod Studio](https://github.com/coreydwillis/DCoTE-mods).
Uninstalling restores the game folder byte for byte.

The launcher follows Windows: light or dark mode, your accent color, and the Windows 11 or Windows 10 look.

![The launcher's Graphics page in dark mode](docs/images/launcher-graphics-dark.png)

## Features

| Area | What the launcher does |
|---|---|
| **Common fixes** | No more crash on Alt+Tab, a 60 fps lock that avoids the known stairs and bookcase bugs, working in-game brightness and screen flashes, and save slots that overwrite with a 12-hour Windows clock |
| **HD resolution** | Taken from your monitor on every start, with ThirteenAG's Widescreen Fix for the aspect ratio, HUD, text and videos |
| **Graphics** | Fullscreen, borderless or windowed. MSAA, 16x anisotropic filtering, Large Address Aware, and film grain you can turn off |
| **Mouse and keyboard** | Mouse look that stays the same at any frame rate, sensitivity on the Counter-Strike scale, and key bindings with **Original** and **Modern (WASD)** presets |
| **Controller** | Xbox, DualShock 4 and DualSense controllers, read directly over USB or Bluetooth, with the Xbox version's layout and analog walking |
| **Mod packs** | The **Mods** page lists, imports, orders and applies mod packs. Five packs come with the launcher |
| **Mod making** | Bundles `dcotemod.exe` from DCoTE Mod Studio, so packs that change scripts, levels or text work out of the box |
| **Safe install** | Every changed file is backed up. Update keeps your settings, and uninstall puts every original file back |

## Get started

**Before you begin**, install the GOG release of the game. The launcher is tested with 1.0(A).

1. Download `DCoTE_Complete_Launcher_<version>.zip` from [Releases](../../releases), unzip it and run
   `CoCHD_Setup.exe`. It finds the game and checks its files.
2. Select **Install**.
3. Start the game from **Dark Corners of the Earth Complete Launcher** on the desktop or Start menu, or from GOG
   Galaxy as usual.

See [Getting started](docs/getting-started.md) for updating, uninstalling and what the setup changes.

## Documentation

The full documentation is in [docs/](docs/README.md).

| Start here | |
|---|---|
| [Getting started](docs/getting-started.md) | Install, update and uninstall |
| [Using the launcher](docs/launcher.md) | Every page and setting |
| [Controllers](docs/controller.md) | Supported pads and the button layout |
| [Mods](docs/mods.md) | Play mod packs, and make your own with DCoTE Mod Studio |
| [Troubleshooting](docs/troubleshooting.md) | Known game bugs and what to try |
| [Roadmap](docs/roadmap.md) | What comes next, including macOS and Linux |

The player guide that ships with the download is [README.txt](README.txt).

## Works with DCoTE Mod Studio

[DCoTE Mod Studio](https://github.com/coreydwillis/DCoTE-mods) is the mod maker for the game. You make a mod in the
Studio, export it as a pack, and the launcher's **Mods** page plays it. The setup installs the Studio's command-line
tool, `dcotemod.exe`, so every player can apply packs that rebuild level scripts. See [Mods](docs/mods.md).

## Contributing

Issues and pull requests are welcome. Every change to `main` goes through a reviewed pull request. See
[CONTRIBUTING.md](CONTRIBUTING.md) for how to report a bug, build from source and submit a change, and the two rules
that apply to everything here: **no game content**, and **respect licenses**.

## About AI

The launcher was developed with the help of an AI coding assistant, Claude, under the maintainer's direction and
review. The **Mods** page is meant for mod content made by people, with DCoTE Mod Studio or by hand. Each pack's
author states whether AI was used to make its art, and the **Mods** page shows that answer. It is on the honor
system: nothing checks it.

## Credits

This launcher began as the **[CoC DCotE HD Patch](https://github.com/BockwurstWilly/CoC-DCotE-HD-Patch)** by
**[BockwurstWilly](https://github.com/BockwurstWilly)**, who created the patch, its launcher and setup, and the
in-memory fixes they apply. This project continues that work under the same license, and the credit to
BockwurstWilly stays with every copy.

It also builds on **ThirteenAG**'s [Ultimate ASI Loader](https://github.com/ThirteenAG/Ultimate-ASI-Loader) and
[Widescreen Fixes Pack](https://github.com/ThirteenAG/WidescreenFixesPack), **sucklead**'s
[DCoTETools](https://github.com/sucklead/DCoTETools) and [DCoTEHook](https://github.com/sucklead/DCoTEHook), the
**PCGamingWiki** community's notes, and the original Xbox manual. See [CREDITS.md](CREDITS.md) for full attribution
and [THIRD-PARTY.txt](THIRD-PARTY.txt) for the license notices of bundled files.

## License

The launcher's code and documentation are under the **[PolyForm Noncommercial License 1.0.0](LICENSE)**. You may
use, share and change them for any non-commercial purpose, as long as the license's `Required Notice` line (the
credit to BockwurstWilly, with the link) stays with every copy. Commercial use (selling, paid bundles, ad-financed
download portals) is not permitted without an arrangement with the copyright holders.

Third-party files in `payload/` keep their own licenses. The logos in `src/res/` belong to their owners.

Call of Cthulhu: Dark Corners of the Earth is a trademark of its owners. This is an unofficial fan project, not
affiliated with or endorsed by them, and it contains none of the game's files.
