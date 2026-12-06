"""Reads the mod packs in the game's mods/ModPacks folder, in the order the Windows launcher keeps.

Read only: turning packs on and applying them comes later. The pack format is described in DCoTE Mod Studio's
docs/mod-packs.md, and src/common/ModPacks.cs reads it on Windows.
"""
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import List

from . import data
from .game import find_file
from .i18n import t


@dataclass
class ModPack:
    id: str
    name: str
    version: str = ""
    author: str = ""
    description: str = ""
    attribution: str = ""
    made_with: str = ""
    updated: str = ""
    new_game: bool = False
    ai_art: str = ""
    ai_note: str = ""
    tags: List[str] = field(default_factory=list)
    changes: List[str] = field(default_factory=list)
    enabled: bool = False
    counts: dict = field(default_factory=dict)
    broken: str = ""

    def summary(self) -> str:
        """What the pack changes, as the Windows list shows it: "2 scripts, 1 setting"."""
        parts = []
        for key, one, many in (("scripts", "mods_script", "mods_scripts"), ("settings", "mods_setting", "mods_settings"),
                               ("levels", "mods_level", "mods_levels"), ("text", "mods_textline", "mods_textlines"),
                               ("files", "mods_file", "mods_files")):
            n = self.counts.get(key, 0)
            if n:
                parts.append(t(one) if n == 1 else t(many, n))
        return ", ".join(parts) if not self.broken else t("mods_broken")

    def details(self) -> str:
        lines = []
        head = self.name + (" " + self.version if self.version else "")
        if self.author:
            head += "  ·  " + t("mods_by", self.author)
        lines.append(head)
        if self.broken:
            lines.append(self.broken)
            return "\n".join(lines)
        if self.description:
            lines.append(self.description)
        if self.new_game:
            lines.append(t("mods_newgame"))
        lines.append("")
        lines.append(t({"yes": "mods_ai_yes", "no": "mods_ai_no"}.get(self.ai_art, "mods_ai_unknown")))
        if self.ai_note:
            lines.append(t("mods_ai_note", self.ai_note))
        if self.tags:
            lines.append(t("mods_tags", ", ".join(self.tags)))
        if self.attribution:
            lines += ["", t("mods_credits"), self.attribution]
        if self.changes:
            lines += ["", t("mods_changes")] + ["  " + c for c in self.changes]
        return "\n".join(lines)


def _count(doc: dict, folder: Path) -> dict:
    settings = doc.get("settings") or []
    n_settings = sum(len(s.get("values", {})) or 1 for s in settings if isinstance(s, dict))
    return {
        "scripts": len(doc.get("scripts") or []),
        "settings": n_settings,
        "levels": len(doc.get("levels") or {}),
        "text": len(doc.get("text") or {}),
        "files": sum(1 for f in (folder / "files").rglob("*") if f.is_file()) if (folder / "files").is_dir() else 0,
    }


def _norm_ai(value) -> str:
    v = str(value or "").strip().lower()
    return "yes" if v in ("yes", "y", "true", "1") else "no" if v in ("no", "n", "false", "0") else ""


def read_pack(folder: Path) -> ModPack:
    try:
        doc = json.loads((folder / "modpack.json").read_text(encoding="utf-8-sig"))
        if not isinstance(doc, dict):
            raise ValueError("modpack.json is not an object")
    except (OSError, ValueError) as e:
        return ModPack(id=folder.name, name=folder.name, broken=str(e))
    return ModPack(
        id=str(doc.get("id") or folder.name),
        name=str(doc.get("name") or folder.name),
        version=str(doc.get("version") or ""),
        author=str(doc.get("author") or ""),
        description=str(doc.get("description") or ""),
        attribution=str(doc.get("attribution") or ""),
        made_with=str(doc.get("made_with") or ""),
        updated=str(doc.get("updated") or ""),
        new_game=bool(doc.get("new_game")),
        ai_art=_norm_ai(doc.get("ai_art")),
        ai_note=str(doc.get("ai_note") or ""),
        tags=[str(x) for x in doc.get("tags") or []],
        changes=[str(x) for x in doc.get("changes") or []],
        counts=_count(doc, folder),
    )


def list_packs(game_folder) -> List[ModPack]:
    """The game's mod packs: first in the saved order, then the rest by name."""
    if not game_folder:
        return []
    info = data.game_info()
    packs_dir = find_file(Path(game_folder), info["modPacks"])
    if packs_dir is None or not packs_dir.is_dir():
        return []
    packs = [read_pack(d) for d in sorted(packs_dir.iterdir(), key=lambda p: p.name.lower())
             if d.is_dir() and (d / "modpack.json").exists()]
    enabled, order = set(), []
    state = find_file(Path(game_folder), info["modState"])
    if state is not None:
        try:
            doc = json.loads(state.read_text(encoding="utf-8-sig"))
            enabled = {str(x) for x in doc.get("enabled") or []}
            order = [str(x) for x in doc.get("order") or []]
        except (OSError, ValueError, AttributeError):
            pass
    for p in packs:
        p.enabled = p.id in enabled
    rank = {pid: i for i, pid in enumerate(order)}
    packs.sort(key=lambda p: (rank.get(p.id, len(rank)), p.name.lower()))
    return packs
