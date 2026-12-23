"""Write the images of the profile README: greeting, project cards, stack and numbers.

GitHub shows an SVG in a README as an image: links and hover inside one file
do not work. Each chip is therefore its own image, and the README wraps it in
a link. What moves is a short entrance on load, written into each file and
left out for readers who ask for reduced motion.

Usage, from the top of the repository:
  bash tools/numbers.sh <login> stats.json
  python3 -I -X utf8 tools/stack_svg.py stack [--stats stats.json --login <login>]
                                              [--readme README.md] [--preview preview.html]

"stack" is the folder of the images next to the README. Without --readme the
HTML blocks are printed; with it they replace what stands between the marker
comments "<!-- NAME:start -->" / "<!-- NAME:end -->", with NAME being hello,
projects, stack and numbers. The preview shows the blocks on GitHub's light and dark
page colours, at desktop and at phone width. Without --stats only the stack is
written. The workflow "Numbers" runs both commands once a day.

The logos come from Simple Icons 16.41.0 (https://github.com/simple-icons/simple-icons,
CC0-1.0), one file per brand in tools/icons/. The brands remain trademarks of
their owners. Three technologies have no logo there (ChromaDB, Whisper,
Playwright); they get a plain pictogram drawn here, not a brand logo.
"""
import argparse
import hashlib
import json
import re
import textwrap
from collections import Counter
from pathlib import Path
from urllib.parse import quote

ICONS = Path(__file__).resolve().parent / "icons" / "simple-icons-16.41.0"
ICON_FILE = re.compile(
    r'<svg role="img" viewBox="0 0 24 24" xmlns="http://www\.w3\.org/2000/svg"><title>[^<>&]+</title>'
    r'<path d="([MmZzLlHhVvCcSsQqTtAa0-9 .,\-eE]+)"/></svg>\s*'
)
# Own pictograms on the 24 x 24 grid of the logos, filled with the even-odd rule.
OWN = {
    # database: a disc and two bands
    "database": (
        "M12 3c4.4 0 8 1.3 8 3s-3.6 3-8 3-8-1.3-8-3 3.6-3 8-3z"
        "M4 8.4c0 1.7 3.6 3 8 3s8-1.3 8-3v3.4c0 1.7-3.6 3-8 3s-8-1.3-8-3z"
        "M4 14.2c0 1.7 3.6 3 8 3s8-1.3 8-3v3.4c0 1.7-3.6 3-8 3s-8-1.3-8-3z"
    ),
    # speech: five bars of a waveform
    "waveform": "M2 9.5h2.4v5H2zM6.4 6h2.4v12H6.4zM10.8 2.5h2.4v19h-2.4zM15.2 7h2.4v10h-2.4zM19.6 10h2.4v4h-2.4z",
    # browser test: a window with a play mark
    "browser": (
        "M4 3h16a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z"
        "M4 8v11h16V8zM10 10.2l5.4 3.3-5.4 3.3z"
    ),
    # the logos of my own apps, as in their img/app.svg
    "filestead-sign": (
        "M3 17.25V21h3.75L17.81 9.94l-3.75-3.75L3 17.25zM20.71 7.04a1 1 0 0 0 0-1.41l-2.34-2.34"
        "a1 1 0 0 0-1.41 0l-1.83 1.83 3.75 3.75 1.83-1.83z"
    ),
    "filestead-reader": (
        "M4 3h16a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1Zm1 4v12h14V7H5Z"
        "m4.1 2.6 1.4 1.4-1.6 1.6 1.6 1.6-1.4 1.4-3-3 3-3Zm5.8 0 3 3-3 3-1.4-1.4 1.6-1.6-1.6-1.6 1.4-1.4Z"
    ),
    # Zirpi, the bird: drawn on 64 units, see OWN_SIZE
    "zirpi": (
        "M9 59V10Q9 4 15 4H31Q44.7 4 48 15L62 22L49 29V59L42.3 54L35.7 59L29 54L22.3 59L15.7 54Z"
        "M32.2 18.5a3.8 3.8 0 1 0 7.6 0a3.8 3.8 0 1 0 -7.6 0ZM17 29H41V33.5H17ZM17 38H33V42.5H17Z"
    ),
}
OWN_SIZE = {"zirpi": 64}  # width of the drawing, where it is not 24

GH = "https://github.com/"
ROWS = [
    ("languages", [
        ("Python", "python", GH + "python/cpython"),
        ("PHP", "php", GH + "php/php-src"),
        ("TypeScript", "typescript", GH + "microsoft/TypeScript"),
        ("Go", "go", GH + "golang/go"),
        ("Bash", "gnubash", "https://savannah.gnu.org/git/?group=bash"),
    ]),
    ("backend", [
        ("FastAPI", "fastapi", GH + "fastapi/fastapi"),
        ("Nextcloud AppAPI", "nextcloud", GH + "nextcloud/app_api"),
        ("Symfony", "symfony", GH + "symfony/symfony"),
        ("pytest", "pytest", GH + "pytest-dev/pytest"),
    ]),
    ("frontend", [
        ("Vue", "vuedotjs", GH + "vuejs/core"),
        ("Svelte", "svelte", GH + "sveltejs/svelte"),
        ("Vite", "vite", GH + "vitejs/vite"),
        ("Vitest", "vitest", GH + "vitest-dev/vitest"),
        ("three.js", "threedotjs", GH + "mrdoob/three.js"),
    ]),
    ("data", [
        ("PostgreSQL", "postgresql", GH + "postgres/postgres"),
        ("SQLite", "sqlite", GH + "sqlite/sqlite"),
        ("MariaDB", "mariadb", GH + "MariaDB/server"),
        ("Redis", "redis", GH + "redis/redis"),
        ("ChromaDB", "own:database", GH + "chroma-core/chroma"),
    ]),
    ("local ai", [
        ("Ollama", "ollama", GH + "ollama/ollama"),
        ("ONNX Runtime", "onnx", GH + "microsoft/onnxruntime"),
        ("MCP", "modelcontextprotocol", GH + "modelcontextprotocol/modelcontextprotocol"),
        ("Whisper", "own:waveform", GH + "openai/whisper"),
    ]),
    ("ops", [
        ("Docker", "docker", GH + "moby/moby"),
        ("Swarm", "docker", GH + "moby/swarmkit"),
        ("Nginx", "nginx", GH + "nginx/nginx"),
        ("Forgejo", "forgejo", "https://codeberg.org/forgejo/forgejo"),
        ("Playwright", "own:browser", GH + "microsoft/playwright"),
    ]),
]

HELLO = "Hi, I'm Chris"
TYPED = "automation, local AI, self-hosted apps, small utilities"
PIXEL_R = ["11110", "10001", "10001", "11110", "10100", "10010", "10001"]
# "text" is the short form on the card, "alt" the full sentence for readers
# who do not see the image.
PROJECTS = [
    {
        "slug": "filestead-sign", "title": "Filestead Sign", "icon": "own:filestead-sign",
        "url": GH + "Razluhk/filestead-sign",
        "text": "Self-hosted e-signatures for Nextcloud. Place fields by drag and drop, invite signers, "
                "get a PAdES-sealed PDF back.",
        "tags": ["Python", "Vue", "TypeScript", "AGPL-3.0"],
        "alt": "Filestead Sign: self-hosted e-signatures for Nextcloud. Place signature fields by drag and drop, "
               "invite internal and external signers, get a PAdES-sealed PDF back next to the original. "
               "Python, Vue and TypeScript, AGPL-3.0.",
    },
    {
        "slug": "zirpi", "title": "Zirpi", "icon": "own:zirpi",
        "url": GH + "Razluhk/zirpi",
        "text": "Reads e-invoices from all over Europe right in Nextcloud Files: XRechnung, ZUGFeRD, Peppol, "
                "FatturaPA, KSeF and more.",
        "tags": ["PHP", "AGPL-3.0"],
        "alt": "Zirpi: shows e-invoices from all over Europe (XRechnung, ZUGFeRD and Factur-X PDFs, Peppol, "
               "FatturaPA, KSeF, ebInterface, Facturae) in readable form, right in Nextcloud Files. PHP, AGPL-3.0.",
    },
    {
        "slug": "filestead-reader", "title": "Filestead Reader", "icon": "own:filestead-reader",
        "url": GH + "Razluhk/filestead-reader",
        "text": "A reading view for Markdown and HTML files in Nextcloud, rendered on the server and shown "
                "without scripts.",
        "tags": ["PHP", "AGPL-3.0"],
        "alt": "Filestead Reader: a reading view for Markdown and HTML files in Nextcloud, rendered on the "
               "server and shown without scripts. PHP, AGPL-3.0.",
    },
    {
        "slug": "svelteplugin", "title": "Notepad++ Svelte Support", "icon": "svelte",
        "url": GH + "Razluhk/svelteplugin",
        "text": "A Notepad++ plugin for Svelte 5 that colors markup, script and style by their own rules, "
                "plus a UDL with autocomplete.",
        "tags": ["C++", "Svelte 5", "MIT"],
        "alt": "Notepad++ Svelte Support: a Notepad++ plugin for Svelte 5 that colors markup, script and "
               "style by their own rules, light and dark, plus a UDL with autocomplete. C++, MIT.",
    },
]

# "page" is GitHub's own background; the chips sit on it without a card.
# "ramp" colours the language bar by rank: the accent first, then fading greys.
THEMES = {
    "light": {
        "page": "#ffffff", "chip": "#f4efe6", "edge": "#d9cfbc", "text": "#1c1917", "label": "#6b645c",
        "logo": "#57504a", "ramp": ["#e4572e", "#57504a", "#8a8177", "#b5ab9e", "#d9cfbc"],
    },
    "dark": {
        "page": "#0d1117", "chip": "#26221f", "edge": "#4a443e", "text": "#f4efe6", "label": "#a8a29e",
        "logo": "#c2bbb2", "ramp": ["#e4572e", "#e7dfcf", "#a8a29e", "#78716c", "#4a443e"],
    },
}
ACCENT = "#e4572e"

FONT = 14
CHAR = FONT * 0.602  # advance of one monospace glyph
CHIP_H = 30
CHIP_PAD = 12
ICON = 16
ICON_PAD = 10  # left of the logo
ICON_GAP = 7  # between logo and name
DOT = 8  # colour mark of a language
# Transparent margin inside each image: with the space between two inline
# images it makes the gap between chips, and it sets the distance of the rows.
MX = 2
MY = 4
IMG_H = CHIP_H + MY * 2
LABEL_W = 112
BAR_W = 500
BAR_H = 10
LANGUAGES = 4  # named in the bar, the rest is "other"
STEP = 30  # milliseconds between two chips coming in
MONO = 0.602  # advance of one monospace glyph, as a share of the font size
CARD_W = 408  # two fit side by side in the profile README, 831 to 846 px wide on a desktop
CARD_H = 130
CARD_PAD = 16
CARD_ICON = 24
CARD_TEXT = 12.5
CARD_CHARS = int((CARD_W - MX * 2 - CARD_PAD * 2) / (CARD_TEXT * MONO))
CARD_STEP = 80
FAMILY = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'DejaVu Sans Mono', monospace"
BASE = MY + CHIP_H / 2 + FONT * 0.36
EASE = "cubic-bezier(.2,.7,.2,1)"


def slug(name: str) -> str:
    return "".join(c if c.isalnum() else "-" for c in name.lower()).strip("-").replace("three-js", "threejs")


def esc(value: str) -> str:
    return value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def text(x: float, value: str, fill: str, weight: int) -> str:
    # textLength pins the width, so the layout holds with any monospace font.
    return (
        f'<text x="{x:.1f}" y="{BASE:.1f}" fill="{fill}" font-weight="{weight}" '
        f'textLength="{len(value) * CHAR:.1f}" lengthAdjust="spacingAndGlyphs">{esc(value)}</text>'
    )


def line(x: float, y: float, value: str, fill: str, weight: int, size: float) -> str:
    """Like text(), for the sizes and baselines the chips do not use."""
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size:g}" fill="{fill}" font-weight="{weight}" '
        f'textLength="{len(value) * size * MONO:.1f}" lengthAdjust="spacingAndGlyphs">{esc(value)}</text>'
    )


def rise(delay: int) -> str:
    """Entrance of a chip: it fades in and settles from a few pixels below."""
    return f".m{{animation:in .45s {EASE} {delay}ms both}}@keyframes in{{from{{opacity:0;transform:translateY(4px)}}}}"


def svg(width: float, name: str, body: list[str], css: str = "", height: int = IMG_H) -> str:
    w = f"{width:.0f}"
    head = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{height}" viewBox="0 0 {w} {height}" '
        f'role="img" aria-label="{esc(name)}" font-family="{FAMILY}" font-size="{FONT}">'
    )
    # Without the media query nothing moves: the file then shows its final state.
    style = [f"<style>@media (prefers-reduced-motion:no-preference){{{css}}}</style>"] if css else []
    return "\n".join([head, *style, '<g class="m">', *body, "</g>", "</svg>"]) + "\n"


def plate(inner: int, theme: dict) -> str:
    return (
        f'<rect x="{MX + 0.5}" y="{MY + 0.5}" width="{inner - 1}" height="{CHIP_H - 1}" rx="7.5" '
        f'fill="{theme["chip"]}" stroke="{theme["edge"]}"/>'
    )


def icon_path(icon: str) -> tuple[str, str]:
    """Path data of a logo and the fill rule it needs."""
    if icon.startswith("own:"):
        return OWN[icon[4:]], ' fill-rule="evenodd"'
    match = ICON_FILE.fullmatch((ICONS / f"{icon}.svg").read_text(encoding="utf-8"))
    if not match:
        raise SystemExit(f"{icon}.svg is not a plain one-path icon, look at it before using it")
    return match.group(1), ""


def chip(name: str, icon: str, theme: dict, delay: int) -> str:
    start = ICON_PAD + ICON + ICON_GAP
    inner = round(start + len(name) * CHAR + CHIP_PAD)
    data, rule = icon_path(icon)
    top = MY + (CHIP_H - ICON) / 2
    return svg(inner + MX * 2, name, [
        plate(inner, theme),
        f'<path transform="translate({MX + ICON_PAD} {top:g}) scale({ICON / 24:.4f})" '
        f'fill="{theme["logo"]}"{rule} d="{data}"/>',
        text(MX + start, name, theme["text"], 600),
    ], rise(delay))


def figure(number: str, word: str, theme: dict, delay: int) -> str:
    """A chip that reads "4 projects": the number strong, the word quiet."""
    inner = round(CHIP_PAD * 2 + (len(number) + 1 + len(word)) * CHAR)
    return svg(inner + MX * 2, f"{number} {word}", [
        plate(inner, theme),
        text(MX + CHIP_PAD, number, theme["text"], 600),
        text(MX + CHIP_PAD + (len(number) + 1) * CHAR, word, theme["logo"], 400),
    ], rise(delay))


def legend(name: str, share: str, colour: str, theme: dict, delay: int) -> str:
    """A chip that reads "PHP 65%" behind the colour the bar gives that language."""
    start = ICON_PAD + DOT + ICON_GAP
    inner = round(start + (len(name) + 1 + len(share)) * CHAR + CHIP_PAD)
    return svg(inner + MX * 2, f"{name} {share}", [
        plate(inner, theme),
        f'<rect x="{MX + ICON_PAD}" y="{MY + (CHIP_H - DOT) / 2:g}" width="{DOT}" height="{DOT}" rx="2" fill="{colour}"/>',
        text(MX + start, name, theme["text"], 600),
        text(MX + start + (len(name) + 1) * CHAR, share, theme["logo"], 400),
    ], rise(delay))


def bar(parts: list[tuple[str, int]], theme: dict, delay: int) -> str:
    """One rounded bar, split by percent. It grows from the left on load."""
    width, gap = BAR_W - MX * 2, 2
    # Rounded percents need not add up to 100.
    usable = (width - gap * (len(parts) - 1)) / sum(percent for _, percent in parts)
    y = MY + (CHIP_H - BAR_H) / 2
    body = [
        f'<clipPath id="c"><rect x="{MX}" y="{y:g}" width="{width}" height="{BAR_H}" rx="{BAR_H / 2:g}"/></clipPath>',
        '<g clip-path="url(#c)">',
    ]
    x = float(MX)
    for i, (_, percent) in enumerate(parts):
        w = usable * percent
        body.append(f'<rect x="{x:.1f}" y="{y:g}" width="{w:.1f}" height="{BAR_H}" fill="{theme["ramp"][i]}"/>')
        x += w + gap
    body.append("</g>")
    css = (
        f".m{{transform-box:fill-box;transform-origin:left center;animation:grow .9s {EASE} {delay}ms both}}"
        "@keyframes grow{from{transform:scaleX(0)}}"
    )
    return svg(BAR_W, "Public code by language", body, css)


def label(name: str, theme: dict, delay: int) -> str:
    return svg(LABEL_W, name, [
        f'<rect x="{MX}" y="{MY + CHIP_H / 2 - 4:.1f}" width="8" height="8" rx="1.5" fill="{ACCENT}"/>',
        text(MX + 18, name, theme["label"], 400),
    ], rise(delay))


def hello(theme: dict) -> str:
    """The greeting: a pixel R, the name, and a line that types itself once."""
    cell, step, top = 8, 10, 12
    body, n = [], 0
    for r, row in enumerate(PIXEL_R):
        for c, bit in enumerate(row):
            if bit == "1":
                fill = ACCENT if (r, c) == (6, 4) else theme["text"]
                body.append(
                    f'<rect class="p" style="animation-delay:{n * 18}ms" x="{MX + c * step}" y="{top + r * step}" '
                    f'width="{cell}" height="{cell}" rx="1.5" fill="{fill}"/>'
                )
                n += 1
    x = MX + 5 * step + 18
    size = 15
    typed_x = x + 2 * size * MONO
    width = len(TYPED) * size * MONO
    body += [
        line(x, top + 30, HELLO, theme["text"], 700, 30),
        line(x, top + 62, ">", ACCENT, 700, size),
        f'<clipPath id="t"><rect class="t" x="{typed_x:.1f}" y="{top + 46}" width="{width:.1f}" height="22"/></clipPath>',
        f'<g clip-path="url(#t)">{line(typed_x, top + 62, TYPED, theme["label"], 400, size)}</g>',
        f'<rect class="k" x="{typed_x + width + 4:.1f}" y="{top + 49}" width="8" height="16" rx="1" fill="{ACCENT}"/>',
    ]
    typing = f"1.3s steps({len(TYPED)}) .6s both"
    css = (
        f".p{{transform-box:fill-box;transform-origin:center;animation:pop .3s {EASE} both}}"
        "@keyframes pop{from{opacity:0;transform:scale(.4)}}"
        f".t{{transform-box:fill-box;transform-origin:left center;animation:type {typing}}}"
        "@keyframes type{from{transform:scaleX(0)}}"
        # The cursor runs ahead of the text, then blinks a few times and stays.
        f".k{{animation:run {typing},blink 1s steps(1) 2s 4}}"
        f"@keyframes run{{from{{transform:translateX(-{width:.1f}px)}}}}@keyframes blink{{50%{{opacity:0}}}}"
    )
    return svg(typed_x + width + 4 + 8 + MX, HELLO, body, css, top + 7 * step + 10)


def card(project: dict, theme: dict, delay: int) -> str:
    """A project: its own logo, title, up to three lines of text, tags."""
    inner = CARD_W - MX * 2
    left = MX + CARD_PAD
    rows = textwrap.wrap(project["text"], CARD_CHARS)
    if len(rows) > 3:
        raise SystemExit(f'{project["title"]}: the card text needs {len(rows)} lines, three fit')
    data, rule = icon_path(project["icon"])
    scale = CARD_ICON / OWN_SIZE.get(project["icon"].removeprefix("own:"), 24)
    body = [
        f'<rect x="{MX + 0.5}" y="{MY + 0.5}" width="{inner - 1}" height="{CARD_H - 1}" rx="10" '
        f'fill="{theme["chip"]}" stroke="{theme["edge"]}"/>',
        f'<path transform="translate({left - 2} {MY + 11}) scale({scale:.4f})" fill="{ACCENT}"{rule} d="{data}"/>',
        line(left + 32, MY + 28, project["title"], theme["text"], 600, 15),
        # arrow to the top right: the card leads somewhere
        f'<path transform="translate({MX + inner - CARD_PAD - 10} {MY + 18})" d="M0 10 10 0M2.5 0H10v7.5" fill="none" '
        f'stroke="{theme["label"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',
    ]
    for i, row in enumerate(rows):
        body.append(line(left, MY + 54 + i * 18, row, theme["logo"], 400, CARD_TEXT))
    body.append(line(left, MY + CARD_H - 14, " \u00b7 ".join(project["tags"]), theme["label"], 400, 12))
    return svg(CARD_W, project["title"], body, rise(delay), CARD_H + MY * 2)


def numbers(stats: dict, login: str) -> dict:
    """What the numbers block shows, worked out from the GraphQL answer."""
    data = stats["data"]
    repos = [r for r in data["user"]["repositories"]["nodes"] if r["name"].lower() != login.lower()]
    sizes: Counter = Counter()
    for repo in repos:
        for edge in repo["languages"]["edges"]:
            sizes[edge["node"]["name"]] += int(edge["size"])
    total = sum(sizes.values())
    # Whole percent only: the images then change when a shown number changes,
    # not with every pushed line.
    parts = [(name, round(size * 100 / total)) for name, size in sizes.most_common(LANGUAGES)] if total else []
    parts = [(name, percent) for name, percent in parts if percent > 0]
    rest = 100 - sum(percent for _, percent in parts)
    if parts and rest > 0:
        parts.append(("other", rest))
    profile = GH + login
    search = GH + "search?type=pullrequests&q=" + quote(f"is:pr is:public author:{login} -user:{login}")
    upstream, merged = int(data["upstream"]["issueCount"]), int(data["merged"]["issueCount"])
    figures = [(str(len(repos)), "projects" if len(repos) != 1 else "project", profile + "?tab=repositories")]
    if upstream:
        figures.append((str(upstream), "upstream PRs" if upstream != 1 else "upstream PR", search))
    if merged:
        figures.append((str(merged), "merged", search + quote(" is:merged")))
    languages = [
        (name, f"{percent}%", percent, profile + "?tab=repositories" + ("" if name == "other" else "&language=" + quote(name.lower())))
        for name, percent in parts
    ]
    return {"figures": figures, "languages": languages}


# Content stamp of every image written in this run, by file name without ".svg".
STAMPS: dict[str, str] = {}


def write_files(out: Path, shown: dict | None) -> int:
    """Write every image for both themes, return how many."""
    count = 0
    if shown:
        # Their number depends on the data: drop the ones of the last run.
        for old in [*out.glob("figure-*.svg"), *out.glob("code-*.svg")]:
            old.unlink()
    for theme_name, theme in THEMES.items():
        files: dict[str, str] = {"hello": hello(theme)}
        for i, project in enumerate(PROJECTS):
            files[f'project-{project["slug"]}'] = card(project, theme, i * CARD_STEP)
        delay = 0
        for row, items in ROWS:
            files[f"label-{slug(row)}"] = label(row, theme, delay)
            for item, icon, _ in items:
                files[slug(item)] = chip(item, icon, theme, delay)
                delay += STEP
        if shown:
            delay = 0
            files["label-github"] = label("github", theme, delay)
            for i, (number, word, _) in enumerate(shown["figures"]):
                files[f"figure-{i + 1}"] = figure(number, word, theme, delay)
                delay += STEP
            files["label-code"] = label("code", theme, delay)
            files["code-bar"] = bar([(n, percent) for n, _, percent, _ in shown["languages"]], theme, delay)
            for i, (name, share, _, _) in enumerate(shown["languages"]):
                files[f"code-{i + 1}"] = legend(name, share, theme["ramp"][i], theme, delay)
                delay += STEP
        for name, content in files.items():
            put_image(out, f"{name}-{theme_name}", content)
        count += len(files)
    if shown:
        put_image(
            out, "spacer",
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{LABEL_W}" height="{IMG_H}" viewBox="0 0 {LABEL_W} {IMG_H}"/>\n',
        )
        count += 1
        # A full run wrote every image the README uses: whatever else is in
        # the folder belongs to a chip or card that is gone.
        current = {f"{name}-{stamp}.svg" for name, stamp in STAMPS.items()}
        for old in out.glob("*.svg"):
            if old.name not in current:
                old.unlink()
    return count


def put_image(out: Path, name: str, content: str) -> None:
    """Write one image under a name that carries a stamp of its content.

    Earlier forms of the same image are removed, so the folder holds one file
    per image.
    """
    stamp = hashlib.sha256(content.encode("utf-8")).hexdigest()[:8]
    for old in [out / f"{name}.svg", *out.glob(f"{name}-{'[0-9a-f]' * 8}.svg")]:
        if old.name != f"{name}-{stamp}.svg":
            old.unlink(missing_ok=True)
    (out / f"{name}-{stamp}.svg").write_text(content, encoding="utf-8", newline="\n")
    STAMPS[name] = stamp


def src(folder: str, name: str) -> str:
    """Address of an image written in this run.

    GitHub serves raw files with a cache time of five minutes and browsers keep
    images longer still, so a changed image under the same address can show in
    its old form. The stamp of its content is therefore part of the file name.
    A query string would not do: GitHub's redirect to the raw file drops it.
    """
    return f"{folder}/{name}-{STAMPS[name]}.svg"


def picture(file: str, alt: str, folder: str, only: str | None = None) -> str:
    if only:
        return f'<img src="{src(folder, f"{file}-{only}")}" alt="{esc(alt)}">'
    return (
        f'<picture><source media="(prefers-color-scheme: dark)" srcset="{src(folder, f"{file}-dark")}">'
        f'<img src="{src(folder, f"{file}-light")}" alt="{esc(alt)}"></picture>'
    )


def linked(url: str, inner: str) -> str:
    return f'  <a href="{esc(url)}">{inner}</a>'


def hello_block(folder: str, only: str | None = None) -> str:
    # Stays the page's first heading; the alt text is what a screen reader says.
    return f'<h1><a href="#projects">{picture("hello", HELLO, folder, only)}</a></h1>'


def projects_block(folder: str, only: str | None = None) -> str:
    lines = ["<p>"]
    for project in PROJECTS:
        lines.append(linked(project["url"], picture(f'project-{project["slug"]}', project["alt"], folder, only)))
    lines.append("</p>")
    return "\n".join(lines)


def stack_block(folder: str, only: str | None = None) -> str:
    """The stack as HTML for the README; `only` pins one theme for the preview."""
    lines = ["<p>"]
    for i, (name, items) in enumerate(ROWS):
        if i:
            lines.append("  <br>")
        # Linked to the heading, or GitHub links the image to its own file.
        lines.append(linked("#stack", picture("label-" + slug(name), name + ":", folder, only)))
        for item, _, url in items:
            lines.append(linked(url, picture(slug(item), item, folder, only)))
    lines.append("</p>")
    return "\n".join(lines)


def numbers_block(shown: dict, folder: str, only: str | None = None) -> str:
    here = "#in-numbers"
    lines = ["<p>", linked(here, picture("label-github", "github:", folder, only))]
    for i, (number, word, url) in enumerate(shown["figures"]):
        lines.append(linked(url, picture(f"figure-{i + 1}", f"{number} {word}", folder, only)))
    if shown["languages"]:
        repos = shown["figures"][0][2]
        lines += [
            "  <br>",
            linked(here, picture("label-code", "code:", folder, only)),
            linked(repos, picture("code-bar", "Public code by language", folder, only)),
            "  <br>",
            linked(here, f'<img src="{src(folder, "spacer")}" alt="">'),
        ]
        for i, (name, share, _, url) in enumerate(shown["languages"]):
            lines.append(linked(url, picture(f"code-{i + 1}", f"{name} {share}", folder, only)))
    lines.append("</p>")
    return "\n".join(lines)


def luminance(colour: str) -> float:
    parts = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in parts]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a: str, b: str) -> float:
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def preview(folder: str, shown: dict | None) -> str:
    css = (
        "body{margin:0;font:14px/1.5 -apple-system,'Segoe UI',Helvetica,Arial,sans-serif}"
        "section{padding:24px}div{padding:16px 24px}"
        "h1{font-size:32px;margin:0 0 16px;padding-bottom:.3em;border-bottom:1px solid #8884}"
        "h2{font-size:24px;font-weight:600;margin:24px 0 16px;padding-bottom:.3em;border-bottom:1px solid #8884}"
        "p{margin:0 0 16px}img{max-width:100%;vertical-align:baseline;border:0}a{text-decoration:none}"
    )
    parts = [f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Profile preview</title><style>{css}</style>']
    for name, theme in THEMES.items():
        ink = "#1f2328" if name == "light" else "#f0f6fc"
        for width in (846, 343):
            inner = (
                f"{hello_block(folder, name)}\n<p>I turn current technology into tools that save people time: "
                "automation, local AI, self-hosted apps and small utilities. I design the systems, make the decisions and stay "
                "close to the result.</p>\n"
                f'<h2 id="projects">Projects</h2>\n{projects_block(folder, name)}\n'
                f"<h2>Stack</h2>\n{stack_block(folder, name)}"
            )
            if shown:
                inner += f"\n<h2>In numbers</h2>\n{numbers_block(shown, folder, name)}"
            parts.append(
                f'<section style="background:{theme["page"]};color:{ink}"><div style="width:{width}px;'
                f'outline:1px dashed #8886" data-theme="{name}" data-width="{width}">{inner}\n</div></section>'
            )
    return "\n".join(parts) + "\n"


def put(readme: str, marker: str, block: str) -> str:
    start, end = f"<!-- {marker}:start -->", f"<!-- {marker}:end -->"
    if readme.count(start) != 1 or readme.count(end) != 1:
        raise SystemExit(f"README needs exactly one {start} and one {end}")
    head, rest = readme.split(start)
    return head + start + "\n" + block + "\n" + end + rest.split(end)[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("out", type=Path)
    parser.add_argument("--stats", type=Path)
    parser.add_argument("--login")
    parser.add_argument("--readme", type=Path)
    parser.add_argument("--preview", type=Path)
    args = parser.parse_args()
    if args.stats and not args.login:
        parser.error("--stats needs --login")

    shown = numbers(json.loads(args.stats.read_text(encoding="utf-8-sig")), args.login) if args.stats else None
    args.out.mkdir(parents=True, exist_ok=True)
    print(f"{write_files(args.out, shown)} files in {args.out}")
    for name, theme in THEMES.items():
        print(
            f"{name}: chip text {contrast(theme['text'], theme['chip']):.1f}:1, "
            f"quiet text and logo on chip {contrast(theme['logo'], theme['chip']):.1f}:1, "
            f"label on page {contrast(theme['label'], theme['page']):.1f}:1"
        )
    if shown:
        print("numbers:", ", ".join(f"{n} {w}" for n, w, _ in shown["figures"]),
              "|", ", ".join(f"{n} {s}" for n, s, _, _ in shown["languages"]))
    if args.preview:
        args.preview.write_text(preview(args.out.name, shown), encoding="utf-8", newline="\n")
    blocks = {
        "hello": hello_block(args.out.name),
        "projects": projects_block(args.out.name),
        "stack": stack_block(args.out.name),
    }
    if shown:
        blocks["numbers"] = numbers_block(shown, args.out.name)
    if args.readme:
        readme = args.readme.read_bytes().decode("utf-8")
        for marker, block in blocks.items():
            readme = put(readme, marker, block)
        args.readme.write_bytes(readme.encode("utf-8"))
        print(f"updated {args.readme}")
    else:
        print("\n\n".join(blocks.values()))


if __name__ == "__main__":
    main()
