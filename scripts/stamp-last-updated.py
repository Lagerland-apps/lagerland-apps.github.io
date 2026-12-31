#!/usr/bin/env python3
"""Set the top-level `last_updated: YYYY-MM-DD` front-matter field on site pages.

`last_updated` drives <lastmod> in sitemap.xml / ai-sitemap.xml, the
`dateModified` in JSON-LD and (on journal posts) the visible "Updated" date.
Search engines only trust lastmod when it moves on real edits, so stamp
every page you change, and only those.

Usage (run from the repo root):
  python3 scripts/stamp-last-updated.py --changed          # files changed vs HEAD (staged + unstaged + untracked)
  python3 scripts/stamp-last-updated.py FILE [FILE ...]    # explicit files, stamped with today's date
  python3 scripts/stamp-last-updated.py --backfill         # pages with no last_updated get their last git commit date
  add --date YYYY-MM-DD to force a date, --dry-run to only print.

Never touched: privacy and terms pages (their last_updated is the policy's effective
date; change it by hand when the policy text changes), files without front
matter, and anything outside the content folders below. Translated pages in the
language folders (de/, fr/, ... TRANSLATION.md) are content too; their privacy
pages are skipped like the English ones (layout: privacy or a /privacy/ path).
"""
import argparse, datetime, os, re, subprocess, sys

CONTENT_DIRS = ("_apps/", "_journal/", "alternatives/", "guides/", "for/",
                "apps/", "journal/", "lagerland-apps/", "transparency/", "support/")
# Translated pages live in one folder per language (TRANSLATION.md 2, 4.13): de/, fr/, ..., es-mx/, pt-br/.
LANG_DIR_RE = re.compile(r"^(de|fr|it|es|pt|zh|ja|ko|id|es-mx|pt-br|pl|tr|nl|ru|ar)/")
BOT_PREFIX = "Sync App Store ratings"


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout


def is_content(path):
    if not (path.endswith(".html") or path.endswith(".md")):
        return False
    return path == "index.html" or path.startswith(CONTENT_DIRS) or bool(LANG_DIR_RE.match(path))


def last_commit_date(path):
    """Date of the newest commit touching `path`, ignoring the ratings bot."""
    for line in git("log", "--format=%cs%x09%s", "--", path).splitlines():
        date, _, subject = line.partition("\t")
        if not subject.startswith(BOT_PREFIX):
            return date
    return None


def split_front_matter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    return text[4:end + 1], text[end + 1:]


def stamp(path, date, only_if_missing=False, dry=False):
    text = open(path, encoding="utf-8").read()
    parts = split_front_matter(text)
    if not parts:
        return "skip (no front matter)"
    fm, rest = parts
    if re.search(r"^layout:\s*privacy\s*$", fm, re.M) or "/privacy/" in "/" + path.replace(os.sep, "/"):
        return "skip (privacy policy date is set by hand)"
    if "/terms/" in "/" + path.replace(os.sep, "/"):
        return "skip (terms date is set by hand, like a privacy policy)"
    has = re.search(r"^last_updated:.*$", fm, re.M)
    if has and only_if_missing:
        return "skip (already has last_updated)"
    line = f"last_updated: {date}"
    if has:
        if has.group(0).strip() == line:
            return "unchanged"
        fm = fm[:has.start()] + line + fm[has.end():]
    else:
        fm = fm + line + "\n"
    if not dry:
        open(path, "w", encoding="utf-8").write("---\n" + fm + rest)
    return f"-> {date}"


BOOKKEEPING = re.compile(r"^[+-](last_updated|translated_from|lang):")


def only_bookkeeping(path):
    """True when the file's uncommitted diff only moves last_updated / translated_from / lang (e.g. after
    `i18n.py synced`): that is not a content edit, so the page's date must not move."""
    diff = git("diff", "-U0", "HEAD", "--", path)
    lines = [l for l in diff.splitlines() if l[:1] in "+-" and not l.startswith(("+++", "---"))]
    return bool(lines) and all(BOOKKEEPING.match(l) for l in lines)


def changed_files():
    files = []
    for line in git("status", "--porcelain", "--untracked-files=all").splitlines():
        status, path = line[:2], line[3:]
        if "D" in status:
            continue
        if " -> " in path:
            path = path.split(" -> ", 1)[1]
        path = path.strip('"')
        if status.strip() != "??" and only_bookkeeping(path):
            continue
        files.append(path)
    return files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*")
    ap.add_argument("--changed", action="store_true")
    ap.add_argument("--backfill", action="store_true")
    ap.add_argument("--date")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    today = a.date or datetime.date.today().isoformat()

    if a.backfill:
        for p in sorted(git("ls-files").splitlines()):
            if not is_content(p) or p.startswith("_journal/"):
                continue  # journal posts fall back to `date`; bump them when you edit them
            d = a.date or last_commit_date(p)
            if d:
                print(f"{p}: {stamp(p, d, only_if_missing=True, dry=a.dry_run)}")
        return 0
    files = a.files or (changed_files() if a.changed else [])
    if not files:
        ap.error("give files, --changed or --backfill")
    for p in files:
        if os.path.isfile(p) and is_content(p):
            print(f"{p}: {stamp(p, today, dry=a.dry_run)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
