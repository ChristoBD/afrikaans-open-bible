#!/usr/bin/env python3
"""Build data/canon.json (when bsb.txt is available) and progress.json."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import OrderedDict, defaultdict
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
CANON_PATH = DATA / "canon.json"
PROGRESS_PATH = ROOT / "progress.json"
CANON_TOTAL = 31102

BOOKS = [
    (1, "Genesis", "Genesis", "genesis"),
    (2, "Exodus", "Eksodus", "eksodus"),
    (3, "Leviticus", "Levitikus", "levitikus"),
    (4, "Numbers", "Numeri", "numeri"),
    (5, "Deuteronomy", "Deuteronomium", "deuteronomium"),
    (6, "Joshua", "Josua", "josua"),
    (7, "Judges", "Rigters", "rigters"),
    (8, "Ruth", "Rut", "rut"),
    (9, "1 Samuel", "1 Samuel", "1-samuel"),
    (10, "2 Samuel", "2 Samuel", "2-samuel"),
    (11, "1 Kings", "1 Konings", "1-konings"),
    (12, "2 Kings", "2 Konings", "2-konings"),
    (13, "1 Chronicles", "1 Kronieke", "1-kronieke"),
    (14, "2 Chronicles", "2 Kronieke", "2-kronieke"),
    (15, "Ezra", "Esra", "esra"),
    (16, "Nehemiah", "Nehemia", "nehemia"),
    (17, "Esther", "Ester", "ester"),
    (18, "Job", "Job", "job"),
    (19, "Psalm", "Psalms", "psalms"),
    (20, "Proverbs", "Spreuke", "spreuke"),
    (21, "Ecclesiastes", "Prediker", "prediker"),
    (22, "Song of Solomon", "Hooglied", "hooglied"),
    (23, "Isaiah", "Jesaja", "jesaja"),
    (24, "Jeremiah", "Jeremia", "jeremia"),
    (25, "Lamentations", "Klaagliedere", "klaagliedere"),
    (26, "Ezekiel", "Esegiël", "esegiel"),
    (27, "Daniel", "Daniël", "daniel"),
    (28, "Hosea", "Hosea", "hosea"),
    (29, "Joel", "Joël", "joel"),
    (30, "Amos", "Amos", "amos"),
    (31, "Obadiah", "Obadja", "obadja"),
    (32, "Jonah", "Jona", "jona"),
    (33, "Micah", "Miga", "miga"),
    (34, "Nahum", "Nahum", "nahum"),
    (35, "Habakkuk", "Habakuk", "habakuk"),
    (36, "Zephaniah", "Sefanja", "sefanja"),
    (37, "Haggai", "Haggai", "haggai"),
    (38, "Zechariah", "Sagaria", "sagaria"),
    (39, "Malachi", "Maleagi", "maleagi"),
    (40, "Matthew", "Matteus", "matteus"),
    (41, "Mark", "Markus", "markus"),
    (42, "Luke", "Lukas", "lukas"),
    (43, "John", "Johannes", "johannes"),
    (44, "Acts", "Handelinge", "handelinge"),
    (45, "Romans", "Romeine", "romeine"),
    (46, "1 Corinthians", "1 Korintiërs", "1-korintiers"),
    (47, "2 Corinthians", "2 Korintiërs", "2-korintiers"),
    (48, "Galatians", "Galasiërs", "galasiers"),
    (49, "Ephesians", "Efesiërs", "efesiers"),
    (50, "Philippians", "Filippense", "filippense"),
    (51, "Colossians", "Kolossense", "kolossense"),
    (52, "1 Thessalonians", "1 Tessalonisense", "1-tessalonisense"),
    (53, "2 Thessalonians", "2 Tessalonisense", "2-tessalonisense"),
    (54, "1 Timothy", "1 Timoteus", "1-timoteus"),
    (55, "2 Timothy", "2 Timoteus", "2-timoteus"),
    (56, "Titus", "Titus", "titus"),
    (57, "Philemon", "Filemon", "filemon"),
    (58, "Hebrews", "Hebreërs", "hebreers"),
    (59, "James", "Jakobus", "jakobus"),
    (60, "1 Peter", "1 Petrus", "1-petrus"),
    (61, "2 Peter", "2 Petrus", "2-petrus"),
    (62, "1 John", "1 Johannes", "1-johannes"),
    (63, "2 John", "2 Johannes", "2-johannes"),
    (64, "3 John", "3 Johannes", "3-johannes"),
    (65, "Jude", "Judas", "judas"),
    (66, "Revelation", "Openbaring", "openbaring"),
]

ALLOWED = {"ai-draft", "reviewed-by-christo", "disputed-footnoted"}


def book_path(number: int, slug: str) -> Path:
    return DATA / f"{number:02d}-{slug}.json"


def parse_bsb(path: Path) -> OrderedDict:
    text = path.read_text(encoding="utf-8-sig")
    chapters: dict[str, dict[int, int]] = {}
    order: list[str] = []
    for line in text.splitlines():
        if "\t" not in line:
            continue
        ref, _verse = line.split("\t", 1)
        if " " not in ref or ":" not in ref:
            continue
        book, cv = ref.rsplit(" ", 1)
        chapter_s, verse_s = cv.split(":")
        if not chapter_s.isdigit() or not verse_s.isdigit():
            continue
        chapter, verse = int(chapter_s), int(verse_s)
        if book not in chapters:
            chapters[book] = {}
            order.append(book)
        chapters[book][chapter] = max(chapters[book].get(chapter, 0), verse)
    expected = [en for _n, en, _af, _slug in BOOKS]
    if order != expected:
        raise SystemExit(f"Unexpected BSB book order: {order}")
    canon = OrderedDict()
    total = 0
    books_out = []
    for number, en, af, slug in BOOKS:
        ch_map = chapters[en]
        chapter_totals = {str(ch): ch_map[ch] for ch in sorted(ch_map)}
        verses = sum(chapter_totals.values())
        total += verses
        books_out.append(
            {
                "number": number,
                "slug": slug,
                "name_af": af,
                "name_en": en,
                "verses": verses,
                "chapters": chapter_totals,
            }
        )
    if total != CANON_TOTAL:
        raise SystemExit(f"BSB verse total {total} != {CANON_TOTAL}")
    canon["versification"] = "BSB"
    canon["total_verses"] = total
    canon["books"] = books_out
    return canon


def load_canon(bsb_path: Path | None) -> dict:
    if bsb_path is not None:
        canon = parse_bsb(bsb_path)
        CANON_PATH.write_text(json.dumps(canon, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return canon
    if CANON_PATH.exists():
        return json.loads(CANON_PATH.read_text(encoding="utf-8"))
    raise SystemExit("data/canon.json is missing; rerun with --bsb path/to/bsb.txt")


def load_book_records(path: Path) -> list[dict]:
    records = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(records, list):
        raise SystemExit(f"{path} is not a JSON list")
    for rec in records:
        status = rec.get("status")
        if status not in ALLOWED:
            raise SystemExit(f"{path} verse {rec.get('chapter')}:{rec.get('verse')} has invalid status {status!r}")
    return records


def git_output(args: list[str]) -> str | None:
    try:
        result = subprocess.run(
            ["git", *args],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
    except OSError:
        return None
    if result.returncode != 0:
        return None
    return result.stdout


def verse_key(slug: str, chapter: int, verse: int) -> str:
    return f"{slug}:{chapter}:{verse}"


def history_events(canon: dict) -> list[dict] | None:
    log = git_output(["log", "--reverse", "--pretty=format:%H %cI", "--", "data"])
    if log is None:
        return None
    commits = [line.split(" ", 1) for line in log.splitlines() if line.strip()]
    if not commits:
        return None

    slug_by_file = {f"{b['number']:02d}-{b['slug']}.json": b["slug"] for b in canon["books"]}
    previous: dict[str, str] = {}
    events = []
    for sha, stamp in commits:
        day = stamp[:10]
        current: dict[str, str] = {}
        for filename, slug in slug_by_file.items():
            blob = git_output(["show", f"{sha}:data/{filename}"])
            if blob is None:
                continue
            try:
                records = json.loads(blob)
            except json.JSONDecodeError:
                continue
            if not isinstance(records, list):
                continue
            for rec in records:
                try:
                    key = verse_key(slug, int(rec["chapter"]), int(rec["verse"]))
                except (KeyError, TypeError, ValueError):
                    continue
                status = rec.get("status")
                if status in ALLOWED:
                    current[key] = status
        drafted_new = 0
        reviewed_new = 0
        for key, status in current.items():
            old = previous.get(key)
            if old is None:
                drafted_new += 1
            if status == "reviewed-by-christo" and old != "reviewed-by-christo":
                reviewed_new += 1
        if drafted_new or reviewed_new:
            events.append(
                {
                    "date": day,
                    "commit": sha,
                    "drafted": drafted_new,
                    "reviewed": reviewed_new,
                }
            )
        previous = current
    return events


def collapse_days(events: list[dict]) -> list[dict]:
    by_day: OrderedDict[str, dict] = OrderedDict()
    for event in events:
        day = event["date"]
        slot = by_day.setdefault(day, {"date": day, "drafted": 0, "reviewed": 0})
        slot["drafted"] += event["drafted"]
        slot["reviewed"] += event["reviewed"]
    return list(by_day.values())


def build_progress(canon: dict) -> dict:
    books_out = []
    drafted = reviewed = disputed = ai_draft = 0
    chapters_drafted = chapters_reviewed = 0

    for book in canon["books"]:
        path = book_path(book["number"], book["slug"])
        records = load_book_records(path) if path.exists() else []
        by_chapter: dict[int, dict[int, str]] = defaultdict(dict)
        counts = {"drafted": 0, "reviewed": 0, "disputed": 0, "ai_draft": 0}
        for rec in records:
            chapter, verse, status = int(rec["chapter"]), int(rec["verse"]), rec["status"]
            by_chapter[chapter][verse] = status
            counts["drafted"] += 1
            if status == "reviewed-by-christo":
                counts["reviewed"] += 1
            elif status == "disputed-footnoted":
                counts["disputed"] += 1
            else:
                counts["ai_draft"] += 1
        full_draft = 0
        full_review = 0
        for chapter_s, verse_total in book["chapters"].items():
            chapter = int(chapter_s)
            present = by_chapter.get(chapter, {})
            if len(present) == verse_total and all(v in present for v in range(1, verse_total + 1)):
                full_draft += 1
                if all(present[v] == "reviewed-by-christo" for v in range(1, verse_total + 1)):
                    full_review += 1
        drafted += counts["drafted"]
        reviewed += counts["reviewed"]
        disputed += counts["disputed"]
        ai_draft += counts["ai_draft"]
        chapters_drafted += full_draft
        chapters_reviewed += full_review
        books_out.append(
            {
                "number": book["number"],
                "slug": book["slug"],
                "name_af": book["name_af"],
                "canon_verses": book["verses"],
                "drafted": counts["drafted"],
                "reviewed": counts["reviewed"],
                "disputed": counts["disputed"],
                "ai_draft": counts["ai_draft"],
                "chapters_fully_drafted": full_draft,
                "chapters_fully_reviewed": full_review,
                "chapters": len(book["chapters"]),
            }
        )

    events = history_events(canon)
    source = "git"
    if not events:
        source = "build-date"
        today = date.today().isoformat()
        events = [{"date": today, "commit": None, "drafted": drafted, "reviewed": reviewed}]
    days = collapse_days(events)

    return {
        "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "canon_verses": canon["total_verses"],
        "drafted": drafted,
        "reviewed": reviewed,
        "disputed": disputed,
        "ai_draft": ai_draft,
        "chapters_fully_drafted": chapters_drafted,
        "chapters_fully_reviewed": chapters_reviewed,
        "date_source": source,
        "books": books_out,
        "days": days,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Build canon.json and progress.json")
    parser.add_argument("--bsb", type=Path, help="Path to public-domain bsb.txt")
    args = parser.parse_args()
    bsb = args.bsb
    if bsb is None:
        for candidate in (ROOT / "bsb.txt", Path("/tmp/bible-src/bsb.txt")):
            if candidate.exists():
                bsb = candidate
                break
    canon = load_canon(bsb)
    progress = build_progress(canon)
    PROGRESS_PATH.write_text(json.dumps(progress, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"drafted {progress['drafted']} of {progress['canon_verses']}; "
        f"reviewed {progress['reviewed']}; disputed {progress['disputed']}"
    )


if __name__ == "__main__":
    main()
