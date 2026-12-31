#!/usr/bin/env python3
"""
Generate beautiful 1200x630 Open Graph share cards for every app.

For each `_apps/<slug>.md` it reads the front matter (name, tagline, icon,
screenshot) and renders a branded card to `assets/og/<slug>.png`.

Pipeline: build a self-contained HTML document (fonts + icon + screenshot all
base64-inlined, so headless Chrome never makes a network/file fetch), render it
with headless Google Chrome at 2x device-scale, then downscale to 1200x630 with
PIL Lanczos for crisp text. Output is opaque sRGB RGB PNG to match the existing
hand-made cards.

Usage:
    python3 scripts/generate-og.py                 # all apps
    python3 scripts/generate-og.py --only millrace shogiful
    python3 scripts/generate-og.py --dry-run       # list what would render
    python3 scripts/generate-og.py --lang de       # assets/og/de/<slug>.png for every app translated into de
    python3 scripts/generate-og.py --lang de --only observa --out /tmp/og   # write somewhere else

--lang <code> (TRANSLATION.md 4.13, 6.8): the tagline comes from the translated app page
`<code>/apps/<slug>/index.md` (`og_tagline` when set, else `tagline`), the small value line from its
`og_meta` (omitted when absent: the English META line is English), and the screenshot from
`assets/screenshots/<slug>/<code>/` when that folder holds every file the master `screenshots:` list names
(otherwise the English shot). Apps without a translated page are skipped. Languages whose script the
bundled Latin-1 Inter/Newsreader subsets do not cover need a font file in scripts/og-assets/fonts/ (see
SCRIPT_FONTS) or a macOS font named in SYSTEM_FONTS; otherwise the script stops with the missing file's name
rather than render tofu.
Without --lang the output is exactly what it was before the option existed.
"""

import argparse
import base64
import re
import subprocess
import sys
import tempfile
from io import BytesIO
from pathlib import Path

import yaml
from PIL import Image

REPO_ROOT = Path(__file__).resolve().parent.parent
APPS_DIR = REPO_ROOT / "_apps"
OG_DIR = REPO_ROOT / "assets" / "og"
ICONS_DIR = REPO_ROOT / "assets" / "icons"
SHOTS_DIR = REPO_ROOT / "assets" / "screenshots"
FONTS_DIR = Path(__file__).resolve().parent / "og-assets" / "fonts"

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---", re.DOTALL)

W, H = 1200, 630
DOMAIN = "lagerland.app"

# ---------------------------------------------------------------------------
# Curated, hand-authored brand data (auto icon-colour extraction is too muddy).
# accent  : the brand accent that tints the gradient + colours the tagline.
# tagline : overrides the front-matter tagline when it is empty / too long.
# meta    : the small "·"-separated value line.
# variant : "light" for the paper/serif treatment (calm, literary apps).
# ---------------------------------------------------------------------------
ACCENT = {
    "aftershift":    "#5B8DEF",
    "allpaid":       "#2D8CF0",
    "appmeta-pulse": "#6C6CF5",
    "appmeta":       "#4D6BF5",
    "chessful":      "#CF9A4E",
    "clippet":       "#3FBFAA",
    "doesitfit":     "#5A9BF2",
    "earnlock":      "#7FCB7F",
    "gymlogger-x":   "#2FC4C0",
    "liftlog":       "#E3A23C",
    "mediakit":      "#8A7CF2",
    "millrace":      "#E1A744",
    "mockly":        "#5B7CF7",
    "observa":       "#F2643C",
    "onehander":     "#F0A860",
    "pawza":         "#E0A05A",
    "rightsplit":    "#4F9CF7",
    "sabres-and-rails": "#3F6FB5",
    "shogiful":      "#EBB23E",
    "soon":          "#9D8CF5",
    "taskful-day":   "#3FC79A",
    "tare":          "#4BA3E3",
    "whileback":     "#C2531C",
    "goful":         "#D9A441",
    "marblings":     "#FF9A3D",
    "wanderwiki":    "#2FAACB",
    "xiangqiful":    "#DDAA45",
}

TAGLINE = {
    "aftershift":    "Recovery measured shift to shift.",
    "appmeta-pulse": "Your App Store Connect dashboard.",
    "clippet":       "Everything you copy, kept.",
    "doesitfit":     "Measure it once. Know in the store if it fits.",
    "millrace":      "A puzzle with a right answer.",
    "onehander":     "Watch web video with one thumb.",
    "sabres-and-rails": "Plan the war. Fight every battle yourself.",
    "whileback":     "Tap when it's done. See how long it's been.",
    "goful":         "See exactly where you lost at Go.",
    "marblings":     "Every chore drops a marble in the jar.",
    "gymlogger-x":   "Log lifts fast. Built for the gym.",
    "taskful-day":   "Plan the day. Finish it — calmly.",
    "tare":          "Balance every beam. Deduce the rest.",
    "xiangqiful":    "Chinese chess, taught properly.",
}

META = {
    "aftershift":    "Free · Shift-to-shift sleep · No account · iPhone",
    "allpaid":       "Free · No bank login · Widgets + Siri · iPhone · iPad · Mac",
    "appmeta-pulse": "Free · Read-only App Store Connect · iPhone",
    "appmeta":       "App Store Connect, native · $17.99/yr · Mac",
    "chessful":      "Free · Mistake analysis · iPhone · iPad · Mac",
    "clippet":       "Free · Your own iCloud · No account · iPhone · iPad · Mac",
    "doesitfit":     "Free to start · Fits, Tight Fit, Does Not Fit · Offline · iPhone",
    "whileback":     "Free for 3 events · No account · iPhone · iPad",
    "goful":         "Free download · On-device KataGo · iPhone · iPad · Mac",
    "marblings":     "Free for the family · 100 chores · No account · iPhone + iPad",
    "earnlock":      "$19.99 lifetime · No account · iPhone + Watch",
    "gymlogger-x":   "Free · Apple Watch · No account · iPhone",
    "liftlog":       "Pay once · Feels like equipment · iPhone",
    "mediakit":      "Every media tool, one app · iPhone + Mac",
    "millrace":      "Free · 64 solver-verified levels · No ads · iPhone + iPad",
    "mockly":        "Pro App Store screenshots · $12.99 once · Mac",
    "observa":       "Free · 100% on-device · No account · iPhone + iPad",
    "onehander":     "Pay once · Thumb scrubber · No account · iPhone",
    "pawza":         "Free · On-device AI · No account · iPhone + iPad",
    "rightsplit":    "Free · Scan receipts · $7.99 lifetime · iPhone",
    "sabres-and-rails": "Free to start · Real-time battles · 2 players · iPhone + iPad",
    "shogiful":      "Plain-English coaching · YaneuraOu engine · iPhone & Mac",
    "soon":          "Free · Beautiful countdowns · Widgets · iPhone + iPad",
    "taskful-day":   "Free · Calm planning · iPhone · iPad · Mac · Watch",
    "tare":          "20 levels free · No ads · No words · iPhone + iPad",
    "wanderwiki":    "Swipe Wikipedia · 33 languages · Ad-free · iPhone",
    "xiangqiful":    "Free · Pikafish on-device · No ads · iPhone · iPad · Mac",
}

VARIANT = {}

# Pick a specific screenshot when the first one is a busy marketing collage.
SHOT = {}

# Slides with a headline at the very top: draw the card's phone without its camera cut-out, which would cover the words.
NO_ISLAND = {"marblings"}

# --lang: languages whose text the bundled Latin-1 font subsets cannot draw, and the font file (variable
# woff2, OFL, self-hosted in scripts/og-assets/fonts/) each one needs. Never fetched from the network.
SCRIPT_FONTS = {
    "pl": "inter-latin-ext.woff2", "tr": "inter-latin-ext.woff2",
    "ru": "inter-cyrillic.woff2",
    "ar": "noto-sans-arabic.woff2",
    "zh": "noto-sans-sc.woff2", "ja": "noto-sans-jp.woff2", "ko": "noto-sans-kr.woff2",
}
# Languages drawn with a font that comes with macOS when their SCRIPT_FONTS file is not in the repo (cards are rendered on
# the Mac anyway), so nothing has to be downloaded.
SYSTEM_FONTS = {"ja": "Hiragino Sans", "ko": "Apple SD Gothic Neo"}
RTL_LANGS = {"ar"}
LANG_CODES = ("de", "fr", "it", "es", "pt", "zh", "ja", "ko", "id", "es-mx", "pt-br", "pl", "tr", "nl", "ru", "ar")
# Signs outside Latin-1 that the bundled Inter subset carries (dashes, quotes, ellipsis, euro, bullet).
LATIN1_EXTRA = set("\u2013\u2014\u2018\u2019\u201c\u201d\u2026\u20ac\u2022\u00b7\u2122")


def b64_font(name):
    return base64.b64encode((FONTS_DIR / name).read_bytes()).decode()


def b64_img(path, max_w=None):
    """Base64-inline a PNG, optionally pre-downscaled to keep the temp HTML lean."""
    im = Image.open(path).convert("RGBA")
    if max_w and im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    buf = BytesIO()
    im.save(buf, "PNG")
    return base64.b64encode(buf.getvalue()).decode()


FONTS = {
    "i6": b64_font("inter-600.woff2"),
    "i7": b64_font("inter-700.woff2"),
    "i8": b64_font("inter-800.woff2"),
    "s4": b64_font("newsreader-400.woff2"),
    "s5": b64_font("newsreader-500.woff2"),
}


def hex_rgba(h, a):
    h = h.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return f"rgba({r},{g},{b},{a})"


def is_landscape(slug):
    first = sorted((SHOTS_DIR / slug).glob("*.webp")) + sorted((SHOTS_DIR / slug).glob("*.png")) + sorted((SHOTS_DIR / slug).glob("*.jpg"))
    if not first:
        return False
    w, h = Image.open(first[0]).size
    return w > h


def first_shot(slug):
    if slug in SHOT:
        chosen = SHOTS_DIR / slug / SHOT[slug]
        if chosen.exists():
            return chosen
    shots = sorted((SHOTS_DIR / slug).glob("*.webp")) + sorted((SHOTS_DIR / slug).glob("*.png")) + sorted((SHOTS_DIR / slug).glob("*.jpg"))
    return shots[0] if shots else None


def mockup_html(slug, light, shot=None):
    shot = shot or first_shot(slug)
    if shot is None:
        return ""
    if is_landscape(slug):
        img = b64_img(shot, 1400)
        return f"""
        <div class="mac">
          <div class="bar"><span></span><span></span><span></span></div>
          <img src="data:image/png;base64,{img}">
        </div>"""
    img = b64_img(shot, 760)
    frame = "phone light" if light else "phone"
    island = "" if slug in NO_ISLAND else '<div class="island"></div>'
    return f"""
        <div class="{frame}">
          {island}
          <div class="scr"><img src="data:image/png;base64,{img}"></div>
        </div>"""


def render_html(slug, fm, tagline=None, meta=None, shot=None, extra_css="", text_dir=""):
    accent = ACCENT.get(slug, "#6FE3FF")
    light = VARIANT.get(slug) == "light"
    name = fm.get("name", slug).rstrip(".")
    if tagline is None:
        tagline = TAGLINE.get(slug) or fm.get("tagline") or ""
    if meta is None:
        meta = META.get(slug, "")
    dir_attr = f' dir="{text_dir}"' if text_dir else ""
    icon = b64_img(ICONS_DIR / f"{slug}.png", 200)
    mock = mockup_html(slug, light, shot)
    lay = "lay-mac" if is_landscape(slug) else "lay-phone"

    if light:
        bg = (f"radial-gradient(80% 90% at 18% 8%, {hex_rgba(accent,0.16)} 0%, transparent 52%),"
              f"radial-gradient(70% 80% at 96% 100%, {hex_rgba(accent,0.12)} 0%, transparent 55%),"
              f"linear-gradient(150deg, #FBF8F2 0%, #F2ECE0 100%)")
        ink, ink_soft, ink_mute = "#1C1A14", "rgba(28,26,20,.78)", "rgba(28,26,20,.50)"
        name_font, tag_font = "'Newsreader',serif", "'Newsreader',serif"
        name_weight, name_ls = "500", "-.01em"
        framecol = "#E7DFCF"
    else:
        bg = (f"radial-gradient(75% 85% at 16% 6%, {hex_rgba(accent,0.20)} 0%, transparent 50%),"
              f"radial-gradient(65% 80% at 99% 96%, {hex_rgba(accent,0.16)} 0%, transparent 52%),"
              f"linear-gradient(145deg, #11142E 0%, #080A18 60%, #05060F 100%)")
        ink, ink_soft, ink_mute = "rgba(255,255,255,.97)", "rgba(255,255,255,.80)", "rgba(255,255,255,.46)"
        name_font, tag_font = "'Inter',sans-serif", "'Inter',sans-serif"
        name_weight, name_ls = "800", "-.025em"
        framecol = "#0a0a0c"

    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Inter';font-weight:600;font-display:block;src:url(data:font/woff2;base64,{FONTS['i6']}) format('woff2')}}
@font-face{{font-family:'Inter';font-weight:700;font-display:block;src:url(data:font/woff2;base64,{FONTS['i7']}) format('woff2')}}
@font-face{{font-family:'Inter';font-weight:800;font-display:block;src:url(data:font/woff2;base64,{FONTS['i8']}) format('woff2')}}
@font-face{{font-family:'Newsreader';font-weight:400;font-display:block;src:url(data:font/woff2;base64,{FONTS['s4']}) format('woff2')}}
@font-face{{font-family:'Newsreader';font-weight:500;font-display:block;src:url(data:font/woff2;base64,{FONTS['s5']}) format('woff2')}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px}}
.card{{width:{W}px;height:{H}px;position:relative;overflow:hidden;background:{bg};
  font-family:'Inter',sans-serif;-webkit-font-smoothing:antialiased}}
.left{{position:absolute;left:80px;top:0;height:100%;width:600px;display:flex;
  flex-direction:column;justify-content:center;padding:56px 0}}
.lay-mac .left{{width:468px}}
.idrow{{display:flex;align-items:center;gap:18px;margin-bottom:28px}}
.icon{{width:76px;height:76px;border-radius:18px;box-shadow:0 12px 36px rgba(0,0,0,.40);
  {"border:1px solid rgba(0,0,0,.06)" if light else "border:1px solid rgba(255,255,255,.10)"}}}
.studio{{font-size:18px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;
  color:{hex_rgba(accent,0.95) if not light else accent}}}
.name{{font-family:{name_font};font-weight:{name_weight};letter-spacing:{name_ls};
  font-size:74px;line-height:1.02;color:{ink}}}
.tag{{font-family:{tag_font};font-size:30px;line-height:1.22;font-weight:600;
  color:{accent};margin-top:20px;max-width:560px}}
.meta{{font-size:19px;font-weight:600;color:{ink_mute};margin-top:26px;letter-spacing:.01em}}
.domain{{position:absolute;left:80px;bottom:48px;font-size:17px;font-weight:600;
  letter-spacing:.05em;color:{ink_mute}}}
.domain b{{color:{accent};font-weight:700}}
/* iPhone mockup */
.phone{{position:absolute;right:74px;top:96px;width:340px;height:736px;border-radius:52px;
  background:{framecol};padding:11px;transform:rotate(-4deg);
  box-shadow:0 40px 90px rgba(0,0,0,.55),0 0 0 1px rgba(255,255,255,.05)}}
.phone.light{{box-shadow:0 36px 80px rgba(60,50,30,.30),0 0 0 1px rgba(0,0,0,.06)}}
.phone .scr{{width:100%;height:100%;border-radius:42px;overflow:hidden;background:#000}}
.phone .scr img{{width:100%;height:100%;object-fit:cover;object-position:top center}}
.phone .island{{position:absolute;top:26px;left:50%;transform:translateX(-50%);
  width:104px;height:30px;background:#000;border-radius:16px;z-index:2}}
/* Mac window mockup */
.mac{{position:absolute;right:-22px;top:50%;transform:translateY(-50%) rotate(-2deg);
  width:606px;border-radius:14px;overflow:hidden;background:#1A1F42;
  box-shadow:0 40px 90px rgba(0,0,0,.55),0 0 0 1px rgba(255,255,255,.06)}}
.mac .bar{{height:34px;background:#232A52;display:flex;align-items:center;gap:9px;padding-left:16px}}
.mac .bar span{{width:13px;height:13px;border-radius:50%;background:rgba(255,255,255,.22)}}
.mac img{{display:block;width:100%}}
{extra_css}</style></head><body>
<div class="card {lay}">
  <div class="left">
    <div class="idrow">
      <img class="icon" src="data:image/png;base64,{icon}">
      <div class="studio">Lagerland Apps</div>
    </div>
    <div class="name">{name}</div>
    <div class="tag"{dir_attr}>{tagline}</div>
    <div class="meta"{dir_attr}>{meta}</div>
  </div>
  {mock}
  <div class="domain">{DOMAIN}</div>
</div></body></html>"""


def capture(html, out_png):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html)
        tmp_html = f.name
    tmp_png = out_png.with_suffix(".2x.png")
    subprocess.run([
        CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
        "--force-device-scale-factor=2",
        f"--window-size={W},{H}",
        "--default-background-color=ff05060f",
        "--virtual-time-budget=8000",
        "--run-all-compositor-stages-before-draw",
        f"--screenshot={tmp_png}",
        f"file://{tmp_html}",
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    img = Image.open(tmp_png).convert("RGB").resize((W, H), Image.LANCZOS)
    img.save(out_png, "PNG", optimize=True)
    Path(tmp_html).unlink(missing_ok=True)
    tmp_png.unlink(missing_ok=True)
    return out_png.stat().st_size


def parse_app(path):
    text = path.read_text(encoding="utf-8")
    m = FRONTMATTER_RE.match(text)
    return yaml.safe_load(m.group(1)) if m else {}


def localized_shot(slug, code, fm):
    """First screenshot from assets/screenshots/<slug>/<code>/ when the folder holds the master's full set."""
    files = [Path(str(s.get("src", ""))).name for s in (fm.get("screenshots") or []) if isinstance(s, dict) and s.get("src")]
    d = SHOTS_DIR / slug / code
    if not files or not all((d / f).is_file() for f in files):
        return None
    english = first_shot(slug)
    pick = d / english.name if english is not None and (d / english.name).is_file() else d / files[0]
    return pick


def lang_font_css(code, texts):
    """Extra @font-face + font stacks for --lang, or exit naming the missing font file."""
    font = SCRIPT_FONTS.get(code)
    if font is None:
        bad = sorted({ch for t in texts for ch in t if ord(ch) > 0xFF and ch not in LATIN1_EXTRA})
        if bad:
            sys.exit(f"--lang {code}: text has characters the Latin-1 fonts cannot draw ({''.join(bad)!r}). "
                     f"Add a covering font to {FONTS_DIR} and to SCRIPT_FONTS for {code!r}.")
        return ""
    path = FONTS_DIR / font
    if not path.is_file() and code in SYSTEM_FONTS and sys.platform == "darwin":
        fam = SYSTEM_FONTS[code]
        return (f".card,.tag,.meta,.name{{font-family:'Inter','{fam}',sans-serif}}\n"
                f".tag,.meta{{letter-spacing:0;word-break:auto-phrase;line-break:strict}}\n")
    if not path.is_file():
        sys.exit(f"--lang {code}: missing font file {path} (an OFL face covering this script; "
                 f"not downloaded automatically). Add it, then run again.")
    fam = "OGScript"
    return (f"@font-face{{font-family:'{fam}';font-weight:100 900;font-display:block;"
            f"src:url(data:font/woff2;base64,{b64_font(font)}) format('woff2')}}\n"
            f".card,.tag,.meta{{font-family:'Inter','{fam}',sans-serif}}\n"
            f".name{{font-family:'Inter','{fam}',sans-serif}}\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*", help="only these slugs")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--lang", choices=LANG_CODES, help="render assets/og/<code>/<slug>.png from translated pages")
    ap.add_argument("--out", help="output directory (default assets/og, or assets/og/<code> with --lang)")
    args = ap.parse_args()
    if args.lang:
        return main_lang(args)

    apps = sorted(APPS_DIR.glob("*.md"))
    if args.only:
        want = set(args.only)
        apps = [p for p in apps if p.stem in want]

    out_dir = Path(args.out) if args.out else OG_DIR
    out_dir.mkdir(parents=True, exist_ok=True)
    for path in apps:
        slug = path.stem
        fm = parse_app(path)
        if args.dry_run:
            print(f"would render {slug:14} accent={ACCENT.get(slug,'?')} "
                  f"variant={VARIANT.get(slug,'dark')} "
                  f"layout={'mac' if is_landscape(slug) else 'phone'}")
            continue
        html = render_html(slug, fm)
        size = capture(html, out_dir / f"{slug}.png")
        print(f"  ✓ {slug:14} {size//1024} KB")


def main_lang(args):
    code = args.lang
    out_dir = Path(args.out) if args.out else OG_DIR / code
    apps = sorted(APPS_DIR.glob("*.md"))
    if args.only:
        apps = [p for p in apps if p.stem in set(args.only)]
    jobs = []
    for path in apps:
        slug = path.stem
        page = REPO_ROOT / code / "apps" / slug / "index.md"
        if not page.is_file():
            page = page.with_suffix(".html")
        if not page.is_file():
            print(f"  - {slug:14} no translated page {code}/apps/{slug}/index.md, skipped")
            continue
        fm, tfm = parse_app(path), parse_app(page)
        tagline = tfm.get("og_tagline") or tfm.get("tagline")
        if not tagline:
            print(f"  ! {slug:14} {page.relative_to(REPO_ROOT)} has no tagline/og_tagline, skipped")
            continue
        jobs.append((slug, fm, str(tagline).strip(), str(tfm.get("og_meta") or "").strip(), localized_shot(slug, code, fm)))
    if not jobs:
        print(f"No translated app pages for {code}.")
        return
    extra = lang_font_css(code, [fm.get("name", "") + t + m for _, fm, t, m, _ in jobs])
    out_dir.mkdir(parents=True, exist_ok=True)
    for slug, fm, tagline, meta, shot in jobs:
        where = f"{code} screenshot" if shot else "English screenshot"
        if args.dry_run:
            print(f"would render {code}/{slug:14} tagline={tagline!r} ({where})")
            continue
        html = render_html(slug, fm, tagline=tagline, meta=meta, shot=shot, extra_css=extra,
                           text_dir="rtl" if code in RTL_LANGS else "")
        size = capture(html, out_dir / f"{slug}.png")
        print(f"  ✓ {code}/{slug:14} {size//1024} KB ({where})")


if __name__ == "__main__":
    main()
