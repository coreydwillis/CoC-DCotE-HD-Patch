# Contributing to the Dark Corners of the Earth Complete Launcher

> Issues and pull requests are welcome. Every change to `main` goes through a pull request that the maintainer
> reviews and approves.

## Report a bug or request a feature

Open an [issue](https://github.com/coreydwillis/DCotE-Launcher/issues/new/choose) and pick a template.

For a bug, include:

- the launcher version, from **About**;
- your Windows version, and your game version from **About**;
- the steps that lead to the problem, and what you expected;
- `Engine\scripts\CoCHD.log` if the problem is in the game. See
  [Troubleshooting](docs/troubleshooting.md#turn-on-the-diagnostic-log) for how to turn it on.

Problems with making mods, the Studio or `dcotemod` belong in
[DCoTE Mod Studio's issues](https://github.com/coreydwillis/DCoTE-mods/issues).

## Submit a pull request

1. Fork the repository and create a branch from `main`.
2. Make your change. Keep each pull request to one topic.
3. Build and check it:

   ```powershell
   powershell -ExecutionPolicy Bypass -File build.ps1
   powershell -ExecutionPolicy Bypass -File tests\e2e.ps1 -GameCopy "<a copy of the game folder>"
   ```

4. If you changed the launcher's look, check it in light and dark mode with `/theme=light` and `/theme=dark`, and
   update the screenshots in `docs/images`. See [Development](docs/development.md#command-line-switches).
5. Update the documentation in `docs\` and `README.txt` when you change what a setting or page does.
6. Open the pull request and fill in the template.

The maintainer reviews every pull request. A pull request is merged after it is approved and its review
conversations are resolved.

## Rules for everything in this repository

> [!IMPORTANT]
> **No game content.** Don't commit files from the game, its art, videos, sounds or scripts, or long extracts from any
> of them. Writing about how the game works is fine, and so are short identifiers such as function names, file names,
> offsets and byte patterns.

- **Respect licenses.** The launcher is under the PolyForm Noncommercial License 1.0.0, and its `Required Notice`
  stays with every copy. Code from other projects comes in only under a license that allows it, with its notice kept
  and credited in [CREDITS.md](CREDITS.md) and [THIRD-PARTY.txt](THIRD-PARTY.txt).
- **Follow Windows.** New screens use the controls in `src\common\Theme.cs`, so they follow light and dark mode, the
  accent color, and the Windows 11 and Windows 10 styles.
- **Keep installs safe.** Anything the setup changes in the game folder must be backed up and restored on uninstall.
  `tests\e2e.ps1` checks this byte for byte.
- **Write clear documentation.** Short sentences, sentence-case headings, bold for buttons and pages. No em or en
  dashes.

## Related

- [Development](docs/development.md): build from source, test switches and the repository layout.
- [Roadmap](docs/roadmap.md): what to work on next.
- [License](LICENSE): contributions are accepted under the PolyForm Noncommercial License 1.0.0.
