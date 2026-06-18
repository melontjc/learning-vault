#!/usr/bin/env python3
"""Export reviewed Obsidian flashcards to Mochi-ready CSV files.

This tool intentionally reads only the "已审核闪卡" section. Candidate cards
under "可复习卡片候选" are ignored so drafts cannot leak into Mochi.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
CARD_RE = re.compile(r"^\s*-\s*Q:\s*(.*)$")
FIELD_RE = re.compile(r"^\s+(A|Tags|Source):\s*(.*)$")


@dataclass
class Card:
    front: str
    back: str
    tags: str = ""
    source: str = ""


class ExportError(Exception):
    """A user-actionable export problem."""


def clean_heading(title: str) -> str:
    title = title.strip().strip("#").strip()
    title = re.sub(r"^\d+[\.\、]\s*", "", title)
    return title.strip()


def read_reviewed_section(note_path: Path) -> list[str]:
    lines = note_path.read_text(encoding="utf-8").splitlines()
    start: int | None = None
    start_level: int | None = None

    for index, line in enumerate(lines):
        match = HEADING_RE.match(line)
        if not match:
            continue
        level = len(match.group(1))
        title = clean_heading(match.group(2))
        if title == "已审核闪卡":
            start = index + 1
            start_level = level
            break

    if start is None or start_level is None:
        raise ExportError("没有找到 `## 已审核闪卡` 区域，已停止导出。")

    end = len(lines)
    for index in range(start, len(lines)):
        match = HEADING_RE.match(lines[index])
        if match and len(match.group(1)) <= start_level:
            end = index
            break

    return lines[start:end]


def parse_cards(lines: list[str], default_source: str) -> list[Card]:
    cards: list[Card] = []
    current: dict[str, str] | None = None
    current_field: str | None = None

    def append_value(field: str, value: str) -> None:
        assert current is not None
        value = value.strip()
        if not value:
            return
        if current.get(field):
            current[field] = f"{current[field]}\n{value}"
        else:
            current[field] = value

    def flush() -> None:
        nonlocal current, current_field
        if current is None:
            return

        front = current.get("front", "").strip()
        back = current.get("back", "").strip()
        tags = current.get("tags", "").strip()
        source = current.get("source", "").strip() or default_source

        if front or back or tags or source != default_source:
            if not front or not back:
                raise ExportError("发现不完整的已审核闪卡：每张卡必须同时包含 Q 和 A。")
            cards.append(Card(front=front, back=back, tags=tags, source=source))

        current = None
        current_field = None

    for line in lines:
        card_match = CARD_RE.match(line)
        if card_match:
            flush()
            current = {"front": card_match.group(1).strip()}
            current_field = "front"
            continue

        if current is None:
            continue

        field_match = FIELD_RE.match(line)
        if field_match:
            raw_field = field_match.group(1)
            field_name = {"A": "back", "Tags": "tags", "Source": "source"}[raw_field]
            current_field = field_name
            append_value(field_name, field_match.group(2))
            continue

        if current_field and line.startswith((" ", "\t")) and line.strip():
            append_value(current_field, line)

    flush()

    if not cards:
        raise ExportError("`## 已审核闪卡` 区域为空，已停止导出。")

    return cards


def normalize_tags(raw_tags: str, project: str | None) -> str:
    pieces = re.split(r"[\s,，;；]+", raw_tags.strip())
    normalized: list[str] = []

    for piece in pieces:
        tag = piece.strip()
        if not tag:
            continue
        tag = tag.lstrip("#").replace("::", "/")
        tag = re.sub(r"\s+", "_", tag)
        if tag and tag not in normalized:
            normalized.append(tag)

    if project:
        project_tag = f"project/{project}"
        if project_tag not in normalized:
            normalized.append(project_tag)

    return " ".join(f"#{tag}" for tag in normalized)


def infer_project(path: Path) -> str | None:
    parts = path.resolve().parts
    for index, part in enumerate(parts):
        if part == "Projects" and index + 1 < len(parts):
            return parts[index + 1]
    return None


def default_source_from_note(note_path: Path) -> str:
    stem = note_path.stem
    return re.sub(r"^(笔记|补充|草稿|复盘)\s+-\s+", "", stem).strip()


def default_output_for_note(note_path: Path, project: str) -> Path:
    stem = default_source_from_note(note_path)
    output_name = f"卡片 - {stem}.mochi.csv"
    project_root = ROOT / "Projects" / project
    return project_root / "04_Flashcards" / output_name


def default_output_for_csv(csv_path: Path) -> Path:
    return csv_path.with_name(f"{csv_path.stem}.mochi.csv")


def write_mochi_csv(cards: list[Card], output_path: Path, project: str | None) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["Front", "Back", "Tags", "Source"])
        writer.writeheader()
        for card in cards:
            writer.writerow(
                {
                    "Front": card.front,
                    "Back": card.back,
                    "Tags": normalize_tags(card.tags, project),
                    "Source": card.source,
                }
            )


def load_cards_from_note(note_path: Path) -> list[Card]:
    section_lines = read_reviewed_section(note_path)
    return parse_cards(section_lines, default_source=default_source_from_note(note_path))


def load_cards_from_csv(csv_path: Path) -> list[Card]:
    with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {"Front", "Back"}
        missing = required.difference(reader.fieldnames or [])
        if missing:
            raise ExportError(f"CSV 缺少字段：{', '.join(sorted(missing))}")

        cards = [
            Card(
                front=(row.get("Front") or "").strip(),
                back=(row.get("Back") or "").strip(),
                tags=(row.get("Tags") or "").strip(),
                source=(row.get("Source") or "").strip(),
            )
            for row in reader
        ]

    cards = [card for card in cards if card.front or card.back]
    if not cards:
        raise ExportError("CSV 里没有可导出的卡片。")

    for card in cards:
        if not card.front or not card.back:
            raise ExportError("CSV 中发现不完整卡片：每张卡必须同时包含 Front 和 Back。")

    return cards


def command_from_note(args: argparse.Namespace) -> int:
    note_path = Path(args.note_path).expanduser().resolve()
    if not note_path.exists():
        raise ExportError(f"找不到笔记：{note_path}")

    project = args.project or infer_project(note_path)
    if not project:
        raise ExportError("无法从路径推断项目名，请添加 `--project <项目名>`。")

    output_path = Path(args.out).expanduser().resolve() if args.out else default_output_for_note(note_path, project)
    cards = load_cards_from_note(note_path)
    write_mochi_csv(cards, output_path, project)
    print(f"已导出 {len(cards)} 张 Mochi 卡片：{output_path}")
    return 0


def command_from_csv(args: argparse.Namespace) -> int:
    csv_path = Path(args.csv_path).expanduser().resolve()
    if not csv_path.exists():
        raise ExportError(f"找不到 CSV：{csv_path}")

    project = args.project or infer_project(csv_path)
    output_path = Path(args.out).expanduser().resolve() if args.out else default_output_for_csv(csv_path)
    cards = load_cards_from_csv(csv_path)
    write_mochi_csv(cards, output_path, project)
    print(f"已导出 {len(cards)} 张 Mochi 卡片：{output_path}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Export reviewed Obsidian flashcards to Mochi-ready CSV."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    from_note = subparsers.add_parser("from-note", help="Export cards from a note's 已审核闪卡 section.")
    from_note.add_argument("note_path", help="Path to the Obsidian note.")
    from_note.add_argument("--project", help="Project name used for output path and #project tag.")
    from_note.add_argument("--out", help="Optional output CSV path.")
    from_note.set_defaults(func=command_from_note)

    from_csv = subparsers.add_parser("from-csv", help="Convert an existing Front/Back CSV to Mochi CSV.")
    from_csv.add_argument("csv_path", help="Path to an existing CSV file.")
    from_csv.add_argument("--project", help="Project name used for the #project tag.")
    from_csv.add_argument("--out", help="Optional output CSV path.")
    from_csv.set_defaults(func=command_from_csv)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except ExportError as exc:
        print(f"导出失败：{exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
