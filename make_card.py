"""Builds dark_mode.svg and light_mode.svg: a neofetch-style profile card.

Edit the ROWS below and run:  python3 make_card.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).parent
WIDTH_CHARS = 48  # right column line length

HEADER = "zidan@mahri"
ROWS = [
    ("Location", "Indonesia"),
    ("Role", "Web developer"),
    ("Uptime", "on GitHub since 2019"),
    ("Working.On", "Numerus ERP"),
    ("Side.Quest", "Discord bots for Roblox"),
    None,
    ("Languages.Code", "JavaScript, TypeScript, PHP"),
    ("Languages.Also", "Python, Lua"),
    ("Frontend", "React, Vite, Tailwind CSS"),
    ("Backend", "Laravel, Node.js, Express"),
    ("Data", "Prisma, PostgreSQL"),
    ("Deploy", "Vercel, GitHub Pages, cPanel"),
    None,
    "Contact",
    ("Instagram", "@zidanmahri"),
    ("Telegram", "@zidanmahri"),
    ("Email", "zidanmahri71@gmail.com"),
]

THEMES = {
    "dark": dict(bg="#0d1117", border="#30363d", text="#c9d1d9", key="#ffa657",
                 value="#a5d6ff", dots="#484f58", a1="#fb923c", a2="#fbbf24", prompt="#3fb950"),
    "light": dict(bg="#f6f8fa", border="#d0d7de", text="#24292f", key="#953800",
                  value="#0a3069", dots="#afb8c1", a1="#c2410c", a2="#b45309", prompt="#1a7f37"),
}
BLOCKS = ["#f85149", "#3fb950", "#d29922", "#58a6ff", "#bc8cff", "#39c5cf", "#ffa657", "#8b949e"]


def right_lines():
    """Yields one list of (css_class, text) runs per line."""
    yield [("header", HEADER)]
    yield [("dots", "-" * WIDTH_CHARS)]
    for row in ROWS:
        if row is None:
            yield []
        elif isinstance(row, str):
            title = f"- {row} "
            yield [("text", title), ("dots", "-" * (WIDTH_CHARS - len(title)))]
        else:
            key, value = row
            fill = WIDTH_CHARS - len(". ") - len(key) - len(": ") - len(value) - 1
            yield [("dots", ". "), ("key", key), ("text", ": "),
                   ("dots", "." * fill + " "), ("value", value)]


def build(theme: str) -> str:
    t = THEMES[theme]
    ascii_rows = (HERE / "ascii.txt").read_text().splitlines()
    W, H = 985, 530
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           f'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,\'Liberation Mono\',monospace">',
           "<style>",
           "text,tspan{white-space:pre}",
           f".text{{fill:{t['text']}}}.key{{fill:{t['key']}}}.value{{fill:{t['value']}}}",
           f".dots{{fill:{t['dots']}}}.header{{fill:{t['prompt']};font-weight:700}}",
           ".line{opacity:0;animation:show .35s ease-out forwards}",
           "@keyframes show{from{opacity:0;transform:translateX(-6px)}to{opacity:1;transform:none}}",
           ".art{opacity:0;animation:fade 1.2s ease-out forwards}",
           "@keyframes fade{to{opacity:1}}",
           ".cursor{animation:blink 1s steps(1) infinite}",
           "@keyframes blink{50%{opacity:0}}",
           "</style>",
           "<defs>",
           f'<linearGradient id="art" x1="0" y1="0" x2="1" y2="1">'
           f'<stop offset="0" stop-color="{t["a2"]}"/><stop offset="1" stop-color="{t["a1"]}"/></linearGradient>',
           "</defs>",
           f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="14" fill="{t["bg"]}" stroke="{t["border"]}"/>']

    # left: ASCII art of the profile picture
    out.append('<text class="art" font-size="14" fill="url(#art)">')
    for i, row in enumerate(ascii_rows):
        out.append(f'<tspan x="22" y="{36 + i * 17}">{escape(row)}</tspan>')
    out.append("</text>")

    # right: info lines, fading in one after another
    x, y, step = 505, 40, 21
    for i, runs in enumerate(right_lines()):
        if runs:
            spans = "".join(f'<tspan class="{c}">{escape(s)}</tspan>' for c, s in runs)
            out.append(f'<text class="line" style="animation-delay:{0.15 + i * 0.07:.2f}s" '
                       f'x="{x}" y="{y}" font-size="15">{spans}</text>')
        y += step

    # neofetch colour blocks
    y += 4
    delay = 0.15 + (len(ROWS) + 2) * 0.07
    for j, c in enumerate(BLOCKS):
        out.append(f'<rect class="line" style="animation-delay:{delay:.2f}s" x="{x + j * 30}" y="{y - 14}" '
                   f'width="26" height="18" rx="3" fill="{c}"/>')
    y += step + 12

    # prompt with blinking cursor
    out.append(f'<text class="line" style="animation-delay:{delay + 0.2:.2f}s" x="{x}" y="{y}" font-size="15">'
               f'<tspan class="header">zidan@mahri</tspan><tspan class="text">:</tspan>'
               f'<tspan class="value">~</tspan><tspan class="text">$ </tspan></text>')
    cursor_x = x + len("zidan@mahri:~$ ") * 9.03
    out.append(f'<rect class="cursor" x="{cursor_x:.1f}" y="{y - 13}" width="9" height="17" fill="{t["text"]}"/>')
    out.append("</svg>")
    return "\n".join(out)


for name in THEMES:
    (HERE / f"{name}_mode.svg").write_text(build(name))
    print("wrote", f"{name}_mode.svg")
