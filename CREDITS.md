# Credits and third-party notices

## BockwurstWilly and the original HD Patch

The Dark Corners of the Earth Complete Launcher is based on the
**[CoC DCotE HD Patch](https://github.com/BockwurstWilly/CoC-DCotE-HD-Patch)** by
**[BockwurstWilly](https://github.com/BockwurstWilly)**. BockwurstWilly created the patch and its design: the
in-memory fixes in `CoCHD.asi` for resolution, Alt+Tab-safe fullscreen, the frame rate, gamma, film grain, mouse look
and controllers, the launcher and its settings, and the setup that backs up and restores the game folder.

This project continues that work as a fork, under the same license. The original's license notice is kept unchanged:

```
Required Notice: Copyright 2026 BockwurstWilly (https://github.com/BockwurstWilly)
```

It stays at the top of [LICENSE](LICENSE), in the launcher's **About** page, in the file properties of every program,
and in every copy of the download. Thank you, BockwurstWilly.

## ThirteenAG

| Project | License | How it is used here |
|---|---|---|
| [Ultimate ASI Loader](https://github.com/ThirteenAG/Ultimate-ASI-Loader) 7.7.0 | MIT | `Engine\dinput8.dll`, unchanged. Loads the fixes into the game |
| [Widescreen Fixes Pack](https://github.com/ThirteenAG/WidescreenFixesPack), Call of Cthulhu fix (2024-09-11) | MIT | `Engine\scripts\CallOfCthulhu.WidescreenFix.asi`, unchanged. Aspect ratio, HUD, text and videos |

Their license notices are in `payload/licenses/` and ship with every download.

## DCoTE Mod Studio

[DCoTE Mod Studio](https://github.com/coreydwillis/DCoTE-mods) (MIT) provides:

- `dcotemod.exe`, installed into `_HDPatch\DCoTE-mods` to apply mod packs that rebuild level scripts;
- `src/common/ModPacks.cs` and `MiniJson.cs`, the mod pack reader shared with the Studio;
- the five built-in mod packs in `payload/ModPacks/`.

`dcotemod.exe` contains sucklead's DCoTETools, the .NET runtime and Roslyn, and the NAudio, NVorbis and
OggVorbisEncoder audio libraries (with libvorbis). Their notices are listed in [THIRD-PARTY.txt](THIRD-PARTY.txt) and
ship in `payload/licenses/`. See [DCoTE Mod Studio's credits](https://github.com/coreydwillis/DCoTE-mods/blob/main/CREDITS.md)
for details.

## sucklead

**[sucklead](https://github.com/sucklead)** did much of the reverse engineering that modding the game builds on.

| Project | License | How it is used here |
|---|---|---|
| [DCoTETools](https://github.com/sucklead/DCoTETools) | MIT | Inside `dcotemod.exe`: the script compiler and decompiler, `functiontable.csv` and `fixtable.csv` |
| [DCoTEHook](https://github.com/sucklead/DCoTEHook) | MIT | Reference only. `CoCHD.asi` uses its `mods` folder layout and its table of where the settings XMLs sit in the exe. No code is copied |

## Research and references

- **The [PCGamingWiki](https://www.pcgamingwiki.com/wiki/Call_of_Cthulhu:_Dark_Corners_of_the_Earth) community**:
  notes on Alt+Tab, the frame rate and known bugs.
- **The original Xbox manual**, preserved on the [Internet Archive](https://archive.org): the default controller
  layout.

## The game

Call of Cthulhu: Dark Corners of the Earth was developed by Headfirst Productions and published by Bethesda Softworks
(2005), a ZeniMax Media company. Call of Cthulhu is a registered trademark of Chaosium Inc. Their trademarks and
content belong to their owners. This project is unofficial, contains none of the game's files, and works on the copy
you own. The launcher shows main menu artwork decoded at runtime from your own game folder.
