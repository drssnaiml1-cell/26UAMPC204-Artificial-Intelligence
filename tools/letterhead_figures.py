"""Shared drawing helpers for AlgoProfessor figures in the letterhead style: ivory paper, gold waves and rule,
navy text, and coloured 3D blocks in dashed panels with colour legends (the style of the AlgoLang paper figures).
Standard library only. Used by tools/make_readme_figures.py.
"""
from __future__ import annotations

from xml.sax.saxutils import escape

W = 1280
FOOTER = "AlgoProfessor AI R&amp;D Solutions · Hyderabad"
SANS = '"Segoe UI", "Helvetica Neue", Helvetica, Arial, sans-serif'
MONO = '"SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace'

# Letterhead palette: ivory paper, gold rules and waves, navy ink.
PAPER0, PAPER1, PAPER2 = "#FFFEFA", "#FCF8EE", "#F7EFDC"
WAVE1, WAVE2, RULE = "#EADBB4", "#F3E8CC", "#E4D3A6"
NAVY0, NAVY1, NAVY2 = "#0E1B33", "#14284B", "#1F3A66"
CARD, PANEL_B, PANEL_G = "#FFFFFF", "#EDF3FB", "#EEF6EA"
GOLD, GOLD2, GOLDTXT = "#C9A227", "#B8901F", "#9A7414"
INK, SOFT, MUTED = "#14284B", "#46546F", "#7A8496"
GREEN, RED, BLUE = "#3E9B54", "#C8503C", "#4A8ED6"
# Block colours, as in the AlgoLang paper figures.
C_AGENT, C_CHECK, C_CIRC, C_BACK = "#2A9D8F", "#D4567A", "#8B6CC1", "#4A8ED6"
C_MITI, C_CONF, C_HUMAN, C_GREY = "#E8915A", "#5BB55E", "#D9A520", "#9AA1A9"
CYCLE = [C_AGENT, C_BACK, C_CHECK, C_CIRC, C_MITI, C_CONF, C_HUMAN]


def x(s):
    return escape(str(s), {'"': "&quot;"})


def clip(s, n):
    s = str(s)
    return s if len(s) <= n else s[: max(1, n - 1)].rstrip() + "…"


def wrap(s, n, lines=2):
    words, out, cur = str(s).split(), [], ""
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) <= n:
            cur = f"{cur} {w}".strip()
        else:
            if cur:
                out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    if len(out) > lines:
        out = out[:lines]
        out[-1] = clip(out[-1] + " …", n)
    return out


def shade(col, f):
    """Lighten (f > 0) or darken (f < 0) a #rrggbb colour."""
    r, g, b = (int(col[i:i + 2], 16) for i in (1, 3, 5))
    if f >= 0:
        r, g, b = (round(c + (255 - c) * f) for c in (r, g, b))
    else:
        r, g, b = (round(c * (1 + f)) for c in (r, g, b))
    return f"#{r:02x}{g:02x}{b:02x}"


def block3d(x0, y0, w, h, col, d=9, front=None, dash=False):
    """A 3D block: front face, lighter top, darker side (the paper-figure style)."""
    fr = front or col
    st = ' stroke-dasharray="5 3"' if dash else ""
    return (f'<polygon points="{x0:.1f},{y0:.1f} {x0 + d:.1f},{y0 - d:.1f} {x0 + w + d:.1f},{y0 - d:.1f} {x0 + w:.1f},{y0:.1f}" '
            f'fill="{shade(col, .35)}" stroke="{shade(col, -.35)}" stroke-width=".8"/>'
            f'<polygon points="{x0 + w:.1f},{y0:.1f} {x0 + w + d:.1f},{y0 - d:.1f} {x0 + w + d:.1f},{y0 + h - d:.1f} {x0 + w:.1f},{y0 + h:.1f}" '
            f'fill="{shade(col, -.28)}" stroke="{shade(col, -.35)}" stroke-width=".8"/>'
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fr}" stroke="{shade(col, -.35)}" '
            f'stroke-width="{1.4 if dash else .8}"{st}/>')


def panel(x0, y0, w, h, fill, label=""):
    """A dashed rounded panel with an italic label, as in the paper figures."""
    lab = (f'<text x="{x0 + 14:.1f}" y="{y0 + 20:.1f}" fill="{SOFT}" font-size="13" font-style="italic">{x(label)}</text>'
           if label else "")
    return (f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" rx="12" fill="{fill}" '
            f'stroke="#8C8C8C" stroke-width="1.2" stroke-dasharray="6 4"/>{lab}')


def legend_row(items, y, x0=40):
    """Colour squares with labels, as in the paper figures' legends."""
    out = []
    for name, col in items:
        out.append(f'<rect x="{x0}" y="{y - 10}" width="14" height="14" fill="{col}" stroke="{shade(col, -.35)}" stroke-width=".6"/>'
                   f'<text x="{x0 + 20}" y="{y + 2}" fill="{SOFT}" font-size="12.5">{x(name)}</text>')
        x0 += 34 + len(name) * 7.0
    return "".join(out)


def frame(h, caption, title, subtitle="", body="", extra_css="", right="", W=W):
    sub = f'<text x="40" y="96" fill="{SOFT}" font-size="16">{x(clip(subtitle, 120))}</text>' if subtitle else ""
    # Letterhead waves along the bottom edge.
    waves = (f'<path d="M0 {h - 58} C {W * .22:.0f} {h - 92}, {W * .45:.0f} {h - 20}, {W * .7:.0f} {h - 52} '
             f'S {W - 120} {h - 84}, {W} {h - 60} L{W} {h} L0 {h} Z" fill="url(#wave)" opacity=".85"/>'
             f'<path d="M0 {h - 30} C {W * .3:.0f} {h - 58}, {W * .55:.0f} {h - 6}, {W * .8:.0f} {h - 34} '
             f'S {W - 60} {h - 40}, {W} {h - 26} L{W} {h} L0 {h} Z" fill="{WAVE1}" opacity=".55"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" data-style="algoprofessor-letterhead" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="{x(title)}">
  <title>{x(title)}</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PAPER0}"/><stop offset=".6" stop-color="{PAPER1}"/><stop offset="1" stop-color="{PAPER2}"/></linearGradient>
    <linearGradient id="wave" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{WAVE2}"/><stop offset="1" stop-color="{WAVE1}"/></linearGradient>
    <linearGradient id="gold" x1="0" x2="1"><stop offset="0" stop-color="#E2C35C"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{GOLD}" stroke-opacity=".07"/></pattern>
    <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#2F3B52"/></marker>
    <marker id="arrc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{C_CIRC}"/></marker>
    <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <filter id="lift" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="2" stdDeviation="2.5" flood-color="#8a6d1f" flood-opacity=".16"/></filter>
  </defs>
  <style>
    text {{ font-family: {SANS}; }}
    .mono {{ font-family: {MONO}; }}
    .wire {{ fill: none; stroke: #2F3B52; stroke-width: 1.6; marker-end: url(#arr); }}
    .flow {{ fill: none; stroke: {GOLD}; stroke-width: 1.6; stroke-dasharray: 6 6; animation: dash 1.1s linear infinite; }}
    .ctl {{ fill: none; stroke: {C_CIRC}; stroke-opacity: .8; stroke-width: 1.4; stroke-dasharray: 3 4; marker-end: url(#arrc); animation: dash 2.2s linear infinite; }}
    .card {{ fill: {CARD}; stroke: {RULE}; stroke-width: 1.2; filter: url(#lift); }}
    .glow {{ animation: glow 3.6s ease-in-out infinite; }}
    .rise {{ animation: rise 1.2s cubic-bezier(.2,.8,.2,1) both; }}
    .fade {{ opacity: 0; animation: fade 7s ease-in-out infinite; }}
    .pulse {{ animation: pulse 2.4s ease-in-out infinite; }}
    @keyframes dash {{ to {{ stroke-dashoffset: -24; }} }}
    @keyframes glow {{ 0%, 100% {{ stroke-opacity: .2; }} 50% {{ stroke-opacity: .9; }} }}
    @keyframes rise {{ from {{ transform: translateY(12px); }} to {{ transform: none; }} }}
    @keyframes fade {{ 0%, 6% {{ opacity: 0; }} 14%, 88% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}
    @keyframes pulse {{ 0%, 100% {{ opacity: .6; }} 50% {{ opacity: 1; }} }}
    {extra_css}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} .fade {{ opacity: 1; }} }}
  </style>
  <rect width="{W}" height="{h}" fill="url(#bg)"/>
  <rect width="{W}" height="{h}" fill="url(#grid)"/>
  {waves}
  <rect x=".75" y=".75" width="{W - 1.5}" height="{h - 1.5}" fill="none" stroke="{RULE}" stroke-width="1.5"/>
  <rect width="{W}" height="4" fill="url(#gold)"/>
  <text x="40" y="40" fill="{GOLDTXT}" font-size="13" letter-spacing="2.6" font-weight="700">{x(caption.upper())}</text>
  <text x="40" y="72" fill="{INK}" font-size="26" font-weight="700">{x(clip(title, 80))}</text>
  {sub}
  {right}
{body}
  <text x="{W - 40}" y="{h - 14}" fill="{GOLDTXT}" fill-opacity=".85" font-size="11" text-anchor="end">{FOOTER}</text>
</svg>
'''


def dot(path_id, delay=0.0, dur=1.6, color=None):
    return (f'<circle r="4.5" fill="{color or GOLD}" stroke="#fff" stroke-width="1" filter="url(#soft)"><animateMotion dur="{dur}s" '
            f'begin="{delay:.2f}s" repeatCount="indefinite"><mpath href="#{path_id}"/></animateMotion></circle>')


def badge(cx, cy, n, col=C_AGENT):
    """A small numbered 3D block."""
    return (block3d(cx - 13, cy - 11, 26, 24, col, d=6) +
            f'<text x="{cx}" y="{cy + 6}" fill="#fff" font-size="13" font-weight="800" text-anchor="middle">{x(n)}</text>')




def blk(x0, y0, w, hh, col, title, sub="", front=None, tc="#fff", size=14, d=9):
    """A labelled 3D block; sub may be a string or a list of lines."""
    out = block3d(x0, y0, w, hh, col, d=d, front=front)
    lines = sub if isinstance(sub, list) else ([sub] if sub else [])
    dy = 5 - 8 * len(lines)
    out += (f'<text x="{x0 + w / 2:.1f}" y="{y0 + hh / 2 + dy:.1f}" fill="{tc}" font-size="{size}" font-weight="700" '
            f'text-anchor="middle">{x(title)}</text>')
    for i, s in enumerate(lines):
        out += (f'<text x="{x0 + w / 2:.1f}" y="{y0 + hh / 2 + dy + 17 + i * 14:.1f}" fill="{tc}" fill-opacity=".9" '
                f'font-size="11.5" text-anchor="middle">{x(s)}</text>')
    return out


def wire(pid, d, cls="wire", delay=0.0):
    """A connector with an arrowhead and, for data wires, a moving dot."""
    return f'<path id="{pid}" d="{d}" class="{cls}"/>' + (dot(pid, delay, 1.3) if cls == "wire" else "")
