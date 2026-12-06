# Call of Cthulhu: Dark Corners of the Earth HD Patch and Launcher

> An unofficial HD patch with its own launcher for **Call of Cthulhu: Dark Corners of the Earth (GOG)** on Windows
> 10 and 11.

One setup, and the game runs at your monitor's resolution, survives Alt+Tab, and plays with a modern mouse or an Xbox
or PlayStation controller. The launcher's **Mods** tab plays mod packs made with
[DCoTE Mod Studio](https://github.com/coreydwillis/DCoTE-mods). Uninstalling restores the game folder byte for byte.

*Inoffizieller HD-Patch mit Launcher für die GOG-Version. Deutsche Kurzfassung [unten](#deutsch).*

![Launcher](docs/launcher_graphics.png)

## Contents

- [Features](#features)
- [Install](#install)
- [Mods](#mods)
- [Controller layout](#controller-layout)
- [Build from source](#build-from-source)
- [Testing](#testing)
- [Repository layout](#repository-layout)
- [Technical notes](#technical-notes)
- [Credits](#credits)
- [License](#license)

## Features

| Area | What the patch does |
|---|---|
| Resolution | Taken from the monitor on every start, also from GOG Galaxy. The game's interface can't go wider than about 3276 px, so wider monitors render at 3264 px with their aspect ratio (4K: 3264 x 1836) and are scaled |
| Widescreen | ThirteenAG's Widescreen Fix: aspect ratio, HUD, text and videos |
| Fullscreen | A borderless window over the whole monitor, at 60 Hz while playing. The original crashes on Alt+Tab, because it resets the device without releasing its resources |
| Frame rate | Locked to 60 fps. Above that, scripts hang and the known stairs and bookcase bugs appear |
| Graphics | MSAA, 16x anisotropic filtering and Large Address Aware. Film grain and scratches can be turned off. The in-game brightness option and screen flashes work again |
| Mouse | Frame-rate-independent mouse look, with sensitivity on the Counter-Strike scale (0.022 degrees x value per count). Measured: 1000 counts turn 44.00 degrees at 2.0, at both 60 and 30 fps |
| Keyboard | Key bindings and invert mouse in the launcher, with "Original" and "Modern (WASD)" presets. Hold Del to clear a binding |
| Controller | Xbox and PlayStation controllers (DualShock 4 and DualSense, read directly over USB or Bluetooth; no Steam or DS4Windows needed), mapped onto your key bindings. Analog walking speed in any direction; the d-pad navigates menus |
| Sound | FMOD Ex mixes everything in software, without EAX or hardware 3D. The patch deliberately adds nothing |
| Game | Skip the logo videos (story videos stay), subtitles, game language |
| Mods | The **Mods** tab lists and applies mod packs. See [Mods](#mods) |
| Launcher | English or German (follows Windows; switch under **About**). Usable with a controller: d-pad or stick to select and change, A to switch, LB and RB to change the page, Y to apply, Start to play |

![Controller](docs/launcher_controller.png)

The full player documentation, in German and English, is [README.txt](README.txt), which is also in the download.

## Install

1. Download `CoCHD_Patch_<version>.zip` from [Releases](../../releases), unzip it and run `CoCHD_Setup.exe`. It
   finds the GOG game and checks its files.
2. Play from **Call of Cthulhu - HD Launcher** or from GOG Galaxy as usual. The HD launcher replaces
   `CoCDCoTELauncher.exe`; the original is backed up.
3. To uninstall, use Windows **Apps & Features**. Every original file comes back.

Tested with the GOG release 1.0(A) (`CoCMainWin32.exe` SHA1 `84AD74871D8F1BCB3B647271E08963C7B24B48A6`).

## Mods

The **Mods** tab lists the mod packs in `<game>\mods\ModPacks`, the same `mods` folder Vortex and DCoTEHook use,
with each pack's details: its author, version, description, credits, tags, list of changes, whether it needs a new
game, and whether its author says AI was used to make its art.

1. Select **Import...** to add a pack someone shared as a `.zip`.
2. Tick the packs you want.
3. Select **Play**. The launcher applies the ticked packs to your copy of the game, then starts it.

Five packs come with the patch: All Weapons, God Mode, Double Ammo Capacity, Unlock Difficulties and Cinematics, and
Developer Debug Menu.

Packs that change scripts, levels, text, collision, use points, tuning tables, shaders or textures inside packed files
are rebuilt by `dcotemod.exe`, which the setup installs into `_HDPatch\DCoTE-mods`.

**Make your own mods** with [DCoTE Mod Studio](https://github.com/coreydwillis/DCoTE-mods), the mod maker for the game, and its
`dcotemod` command-line tool.

| To | See |
|---|---|
| Make a first mod | [Getting started](https://github.com/coreydwillis/DCoTE-mods/blob/main/docs/getting-started.md) |
| Share it as a pack | [Mod packs](https://github.com/coreydwillis/DCoTE-mods/blob/main/docs/mod-packs.md) |
| Learn how the patch loads mods | [How mods reach the game](https://github.com/coreydwillis/DCoTE-mods/blob/main/docs/getting-started.md#how-mods-reach-the-game) |

## Controller layout

The default layout follows the Xbox version's manual.

| Button | Action | Button | Action |
|---|---|---|---|
| Left stick | Move (speed follows the tilt) | LB / L1 | Quick heal |
| Right stick | Look | RB / R1 | Inventory |
| RT / R2 | Fire | Right stick click | Sneak |
| LT / L2 | Aim | View / Share | Skip scene |
| A / Cross | Action | Start / Options | Menu |
| B / Circle | Crouch | D-pad up | Next weapon |
| X / Square | Jump | D-pad down | Show or hide weapon |
| Y / Triangle | Reload | D-pad left / right | Lean left or right |

In menus, the d-pad selects, the stick moves the pointer, A confirms and Start goes back.

## Build from source

**Before you begin**, install:

- Windows 10 or 11, with Windows PowerShell 5.1;
- Visual Studio 2022 Build Tools with **Desktop development with C++** (MSVC x86, for `CoCHD.asi`);
- .NET Framework 4.x (part of Windows; its `csc.exe` builds the C# 7.3 code);
- a build of [DCoTE Mod Studio](https://github.com/coreydwillis/DCoTE-mods) (its `build.ps1`), whose `dist` folder is
  bundled. It is found in `..\DCoTE-mods\dist`; pass `-DCoTEMod <dist folder>` if it is elsewhere.

Then run:

```powershell
powershell -ExecutionPolicy Bypass -File build.ps1
```

| Output | What it is |
|---|---|
| `out\CoCHD_Setup.exe` | One setup with everything embedded: launcher, payload, docs and licenses |
| `out\release\CoCHD_Patch_<version>.zip` | The release package |

The version is in `src\common\Text.cs` (`Version.Text`), both `AssemblyInfo.cs` files and `src\asi\cochd.rc`.

`src\common\ModPacks.cs` and `MiniJson.cs` are copied from the DCoTE Mod Studio repository's `src/shared`. Change them there and copy them
here, so the launcher and `dcotemod.exe` read mod packs the same way.

## Testing

```powershell
# install, update (settings kept), uninstall, then a byte comparison with the starting state
powershell -ExecutionPolicy Bypass -File tests\e2e.ps1 -GameCopy "<copy: original Engine, Development\pcvideo, MainMenu\ENGAGINGSCREENS>"
# PlayStation report parser, offline
powershell -ExecutionPolicy Bypass -File tests\sony_parse_test.ps1
```

> [!WARNING]
> The in-game tests take over the mouse and keyboard. Run them only when the PC is free.

| Script | What it does |
|---|---|
| `tools\build-tools.ps1` | Builds the test helpers into `tools\bin` (once) |
| `tools\live\restart.ps1`, `toGame.ps1` | Starts the game and clicks into it |
| `tools\live\measure.ps1` | Feeds mouse counts and reads the turned angle from the log |
| `tools\live\alttab.ps1`, `gamma.ps1`, `grain.ps1` | Tests Alt+Tab, the gamma ramp and film grain |
| `tools\fakepad\padsession.ps1 -Scenario speed\|direction`, `menunav.ps1` | Controller tests with a simulated pad (its test `xinput1_4.dll` is removed afterwards) |

`CoCHD.asi` writes its measurements to `Engine\scripts\CoCHD.log` when `[Debug] Log=1` is set.

| Program | Switches for tests |
|---|---|
| Launcher | `/snapshot=<folder>`, `/keys=modern\|original`, `/lang=en\|de` |
| Setup | `/install /silent /dir="<game folder>"`, `/uninstall /silent` |

## Repository layout

| Path | Contents |
|---|---|
| `src/asi/` | `CoCHD.asi`: resolution, fullscreen, frame rate, mouse, controller, gamma, film grain, the `mods` folder (C, MSVC x86). `sony_pad.h` reads DualShock 4 and DualSense reports |
| `src/common/` | Shared by the launcher and setup: game detection, settings, key bindings, texts (German and English), theme, mod packs |
| `src/launcher/` | `CoCDCoTELauncher.exe`, the HD launcher |
| `src/setup/` | `CoCHD_Setup.exe`: install, update and uninstall |
| `src/res/` | Logos |
| `payload/` | Third-party files for the game folder (unchanged), their licenses, and the built-in mod packs |
| `tests/` | The end-to-end test and the PlayStation parser test |
| `tools/` | In-game tests and the simulated pad |
| `docs/` | Screenshots |

Game files are **not** part of the repository (`reference/` and `out/` are in `.gitignore`).

## Technical notes

Everything happens in memory. Apart from the Large Address Aware bit, the exe stays unchanged, and every code location
is found by byte pattern rather than a fixed address.

- **Fullscreen.** The game always gets a windowed device; "fullscreen" is a pinned borderless window plus a one-time
  switch to 60 Hz. Needless resets are skipped.
- **Gamma.** The game sets brightness and flashes with `SetGammaRamp`, which only exclusive fullscreen honours. The
  patch keeps the ramp and applies it before `Present` with a lookup texture and a small pixel shader.
- **Mouse.** The `dt x 60` factor in the look code (`fmul [60.0]`) becomes 1, and the four look scales (1/65535)
  point to the patch's own values.
- **Controller.** XInput (or a DualShock 4 or DualSense read as HID) is read in the game's DirectInput polls and
  mapped onto the bindings in `Configuration.Data`. While the pad walks, the patch replaces the direction and speed
  the movement code reads from the keys and the configuration. Measured: a 30 degree stick gives a 29.7 degree
  walking direction.
- **Film grain.** A post effect draws a 64x64 noise texture, refilled with `rand()` every frame, over the picture,
  stronger and with scratches in cutscenes. Its draw call is skipped when turned off.
- **Mods folder.** `CoCHD.asi` hooks the exe's `CreateFileA` and `GetFileAttributesA`, the D3DX texture loaders and
  FMOD's sound loading, so a file in `<game>\mods\X` is read in place of `<game>\X`. Before the game starts, it also
  writes each `mods\Settings\<name>.xml` over the matching XML in the exe's memory.

## Credits

- **ThirteenAG**: [Ultimate ASI Loader](https://github.com/ThirteenAG/Ultimate-ASI-Loader) and
  [Widescreen Fixes Pack](https://github.com/ThirteenAG/WidescreenFixesPack) (MIT).
- **The PCGamingWiki community**: notes on Alt+Tab, frame rate and known bugs.
- **The original Xbox manual** (archive.org): the controller layout.
- **[DCoTE Mod Studio](https://github.com/coreydwillis/DCoTE-mods)** (MIT): `dcotemod.exe`, the mod pack code and the
  built-in packs.

Details and versions: [THIRD-PARTY.txt](THIRD-PARTY.txt).

## About AI

The patch and launcher were developed with the help of an AI coding assistant (Claude), under the maintainer's
direction and review. The launcher's Mods tab is meant for mod content made by people, with
[DCoTE Mod Studio](https://github.com/coreydwillis/DCoTE-mods) or by hand. Each pack's author states whether AI was
used to make its art, and the Mods tab shows that answer. It is on the honor system: nothing checks it.

## License

© 2026 [BockwurstWilly](https://github.com/BockwurstWilly). The patch's own code and documentation are licensed under
the **[PolyForm Noncommercial License 1.0.0](LICENSE)**: you may use, share and change them for any non-commercial
purpose, as long as the `Required Notice` line (credit to BockwurstWilly, with the link) stays with every copy.
Commercial use (selling, paid bundles, ad-financed download portals) only by arrangement: contact me via GitHub.

Third-party files in `payload/` keep their own licenses (see [THIRD-PARTY.txt](THIRD-PARTY.txt)). The logos in
`src/res/` belong to their owners.

Call of Cthulhu: Dark Corners of the Earth © 2005 Bethesda Softworks LLC. Unofficial fan project; contains no game
files.

---

## Deutsch

Inoffizieller HD-Patch mit eigenem Launcher für die GOG-Version von *Call of Cthulhu: Dark Corners of the Earth*
unter Windows 10/11: Auflösung automatisch aus dem Monitor (höchstens 3264 Pixel breit, mehr kann die Spieloberfläche
nicht), Widescreen Fix von ThirteenAG, Alt+Tab-sicheres Vollbild (randlos + 60 Hz), 60 fps, MSAA und 16x AF, Large
Address Aware, Filmkorn abschaltbar, Helligkeit im Spielmenü und Blitz-Effekte wirken wieder, bildratenunabhängige
Maus mit Counter-Strike-Empfindlichkeit, Tastenbelegung im Launcher, Xbox- und PlayStation-Controller (DualShock 4 und
DualSense direkt per USB oder Bluetooth) mit stufenlosem Laufen, Belegung wie in der Xbox-Fassung, Logo-Videos
überspringen. Der Ton bleibt, wie das Spiel ihn macht (FMOD Ex). Launcher auf Deutsch oder Englisch. Der Reiter Mods
spielt Mod-Pakete, die mit [DCoTE Mod Studio](https://github.com/coreydwillis/DCoTE-mods) gemacht wurden. Ein Setup; die
Deinstallation stellt den Spielordner byte-genau wieder her. Ausführlich: [README.txt](README.txt).

Lizenz: PolyForm Noncommercial 1.0.0. Frei nutzen, weitergeben und verändern, aber nicht kommerziell; der Hinweis auf
BockwurstWilly muss bleiben. Kommerzielle Nutzung nur nach Absprache.

Made by BockwurstWilly using Claude
