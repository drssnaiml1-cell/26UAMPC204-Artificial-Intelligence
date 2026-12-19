"""Draw the README's course figures in the AlgoProfessor letterhead style (3D blocks on ivory paper).

    python tools/make_readme_figures.py      # writes assets/course_mindmap.svg, assets/unit_flow.svg,
                                             # assets/semester_timeline.svg, assets/assessment_pie.svg,
                                             # assets/student_journey.svg
"""
from __future__ import annotations

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from letterhead_figures import (  # noqa: E402
    C_AGENT, C_BACK, C_CHECK, C_CIRC, C_CONF, C_GREY, C_HUMAN, C_MITI, INK, PANEL_B, PANEL_G, SOFT,
    blk, block3d, frame, legend_row, panel, shade, wire, x,
)

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "assets")
UNITS = [("Unit I", "Agents", C_BACK), ("Unit II", "Search", C_AGENT), ("Unit III", "Knowledge", C_CIRC),
         ("Unit IV", "Planning & Uncertainty", C_MITI), ("Unit V", "Learning & Applications", C_CHECK)]
CAPTION = "26UAMPC204 · Artificial Intelligence"


def mindmap():
    topics = [["History and Turing Test", "Foundations and applications", "PEAS and task environments",
               "Five agent architectures", "Problem formulation", "State space"],
              ["BFS · DFS · DLS · IDS", "UCS · Bidirectional", "Greedy best-first and A*", "Hill climbing · SA · GA",
               "Minimax and alpha-beta", "CSP and arc consistency"],
              ["Propositional logic", "First-order logic", "Unification and chaining", "Resolution",
               "Semantic nets and frames", "Ontologies"],
              ["STRIPS and POP", "Probability and Bayes", "Bayesian networks", "Fuzzy logic"],
              ["Supervised · unsupervised · RL", "Decision trees", "Perceptron", "Expert systems",
               "NLP · vision · robotics", "AI ethics"]]
    h = 640
    p = [panel(30, 112, 1220, 470, PANEL_B, "")]
    p.append(f'<circle cx="640" cy="170" r="46" fill="#fff" stroke="{C_HUMAN}" stroke-width="3"/>'
             f'<circle cx="640" cy="170" r="54" fill="none" stroke="{C_HUMAN}" stroke-dasharray="4 5" class="pulse"/>'
             f'<text x="640" y="164" fill="{INK}" font-size="14" font-weight="700" text-anchor="middle">Artificial</text>'
             f'<text x="640" y="181" fill="{INK}" font-size="14" font-weight="700" text-anchor="middle">Intelligence</text>')
    cw = 228
    for i, ((u, name, col), tl) in enumerate(zip(UNITS, topics)):
        x0 = 52 + i * (cw + 12)
        p.append(wire(f"m{i}", f"M640 224 C 640 250, {x0 + cw / 2} 236, {x0 + cw / 2} 262", delay=i * .3))
        p.append(blk(x0, 272, cw - 14, 52, col, u, name))
        for j, t in enumerate(tl):
            y = 344 + j * 38
            p.append(block3d(x0 + 8, y, cw - 30, 28, col, d=5, front=shade(col, .88)) +
                     f'<text x="{x0 + 8 + (cw - 30) / 2}" y="{y + 18.5}" fill="{INK}" font-size="12" text-anchor="middle">{x(t)}</text>')
    p.append(legend_row([(f"{u} · {n}", c) for u, n, c in UNITS], 604, 44))
    return frame(h, CAPTION, "Syllabus at a glance", "Five units, from intelligent agents to learning systems and AI ethics.", "\n".join(p))


def unit_flow():
    labs = [("Exp 1", ["BFS / DFS"]), ("Exp 2–5", ["A*, hill climbing,", "minimax, CSP"]),
            ("Exp 6–7", ["inference, unification", "and resolution"]), ("Exp 8", ["Bayes and", "Bayesian network"]),
            ("Exp 9–10", ["decision tree, expert", "system and chatbot"])]
    subs = ["Agents and state spaces", "Search, games and CSPs", "Logic and knowledge", "Planning and uncertainty",
            "Learning and expert systems"]
    h = 470
    p = [panel(30, 112, 1220, 300, PANEL_B, "theory units in order, each with its laboratory experiments")]
    for i, ((u, _, col), s, (e, el)) in enumerate(zip(UNITS, subs, labs)):
        x0 = 56 + i * 204
        p.append(blk(x0, 166, 176, 62, col, u, s))
        p.append(blk(x0 + 8, 300, 160, 62, C_HUMAN, e, el, front=shade(C_HUMAN, .85), tc=INK))
        p.append(wire(f"l{i}", f"M{x0 + 88} 236 L{x0 + 88} 291", cls="ctl"))
        if i < 4:
            p.append(wire(f"u{i}", f"M{x0 + 186} 197 L{x0 + 197} 197", delay=i * .3))
    p.append(blk(1076, 220, 150, 84, C_CONF, "Job-ready", ["AI skills and a", "GitHub portfolio"]))
    p.append(wire("j", "M1050 197 C 1062 197, 1060 240, 1067 250", delay=1.5))
    p.append(legend_row([("theory unit", C_BACK), ("laboratory experiments", C_HUMAN), ("outcome", C_CONF)], 432, 44))
    return frame(h, CAPTION, "From units to job-ready skills", "Every unit is practised in the lab before the next one builds on it.", "\n".join(p))


def timeline():
    rows = [("Weeks 1–3", "Unit I: agents, PEAS, state spaces", "Exp 1 BFS / DFS", "Assignment 1 released"),
            ("Weeks 4–6", "Unit II: uninformed, A*, local search, games, CSP", "Exp 2–5", "Assignment 2"),
            ("Weeks 7–8", "Unit III (first half): propositional and first-order logic", "Exp 6", "CIA-1 (Units I, II, III-a)"),
            ("Week 9", "Unit III (second half): unification, chaining, resolution", "Exp 7", "Assignment 3"),
            ("Weeks 10–12", "Unit IV: STRIPS, POP, Bayes, Bayesian networks, fuzzy", "Exp 8", "Assignment 4"),
            ("Weeks 13–15", "Unit V: decision trees, perceptron, expert systems, ethics", "Exp 9–10", "Assignment 5 and CIA-2"),
            ("After week 15", "Model practical exam", "End Laboratory Assessment", "MCQ + scenario practical")]
    cols = [UNITS[0][2], UNITS[1][2], UNITS[2][2], UNITS[2][2], UNITS[3][2], UNITS[4][2], C_GREY]
    h = 180 + len(rows) * 58 + 112
    p = [panel(30, 112, 1220, len(rows) * 58 + 92, PANEL_B, "2 lecture hours + 2 lab hours per week")]
    for k, (t, xx) in enumerate([("When", 60), ("Theory", 240), ("Lab", 770), ("Assessment", 990)]):
        p.append(f'<text x="{xx}" y="158" fill="{SOFT}" font-size="12" font-weight="700" letter-spacing="1.5">{t.upper()}</text>')
    for i, ((wk, th, lab, ass), col) in enumerate(zip(rows, cols)):
        y = 176 + i * 58
        p.append(blk(56, y, 160, 40, col, wk, front=None if col != C_GREY else "#F4F1EA", tc="#fff" if col != C_GREY else INK, size=13.5))
        p.append(block3d(236, y, 510, 40, col, d=6, front=shade(col, .88)) +
                 f'<text x="252" y="{y + 25}" fill="{INK}" font-size="13">{x(th)}</text>')
        p.append(block3d(766, y, 200, 40, C_HUMAN, d=6, front=shade(C_HUMAN, .85)) +
                 f'<text x="866" y="{y + 25}" fill="{INK}" font-size="13" text-anchor="middle">{x(lab)}</text>')
        acol = C_CHECK if "CIA" in ass or "practical" in ass.lower() else C_CONF
        p.append(block3d(986, y, 236, 40, acol, d=6, front=shade(acol, .86)) +
                 f'<text x="1104" y="{y + 25}" fill="{INK}" font-size="13" text-anchor="middle">{x(ass)}</text>')
    p.append(legend_row([("theory (colour per unit)", C_BACK), ("lab", C_HUMAN), ("assignment", C_CONF),
                         ("exam", C_CHECK)], 112 + len(rows) * 58 + 92 + 28, 44))
    return frame(h, CAPTION, "Semester at a glance", "Fifteen weeks: what is taught, practised and assessed, week by week.", "\n".join(p))


def pie():
    parts = [("Progressive theory: CIA exam (T)", 50, C_BACK), ("Progressive lab: LA", 20, C_CONF),
             ("End lab assessment: ELA", 30, C_HUMAN)]
    h = 470
    cx, cy, rx, ry, depth = 330, 270, 200, 120, 34
    p = [panel(30, 112, 1220, 300, "#FFFFFF", "")]
    a0 = -math.pi / 2
    tops, sides = [], []
    for name, v, col in parts:
        a1 = a0 + 2 * math.pi * v / 100
        pts = [(cx + rx * math.cos(a0 + (a1 - a0) * k / 40), cy + ry * math.sin(a0 + (a1 - a0) * k / 40)) for k in range(41)]
        d = f"M{cx} {cy} " + " ".join(f"L{px:.1f} {py:.1f}" for px, py in pts) + " Z"
        tops.append(f'<path d="{d}" fill="{col}" stroke="#fff" stroke-width="2"/>')
        front = [(px, py) for px, py in pts if py >= cy - 1]
        if len(front) > 1:
            sd = "M" + " L".join(f"{px:.1f} {py:.1f}" for px, py in front) + " " + \
                 " L".join(f"{px:.1f} {py + depth:.1f}" for px, py in reversed(front)) + " Z"
            sides.append(f'<path d="{sd}" fill="{shade(col, -.3)}"/>')
        mid = (a0 + a1) / 2
        tops.append(f'<text x="{cx + rx * .6 * math.cos(mid):.0f}" y="{cy + ry * .6 * math.sin(mid) + 6:.0f}" fill="#fff" '
                    f'font-size="20" font-weight="800" text-anchor="middle">{v}</text>')
        a0 = a1
    p += sides + tops
    for i, (name, v, col) in enumerate(parts):
        y = 190 + i * 70
        p.append(blk(620, y, 70, 46, col, f"{v}") +
                 f'<text x="712" y="{y + 20}" fill="{INK}" font-size="16" font-weight="700">{x(name)}</text>'
                 f'<text x="712" y="{y + 39}" fill="{SOFT}" font-size="13">{v} of 100 marks</text>')
    return frame(h, CAPTION, "Assessment scheme: 100 marks", "Seventy marks are earned during the semester; thirty in the end lab assessment.", "\n".join(p))


def journey():
    sections = [("Foundations", PANEL_B, [("Formulate problems with PEAS", 4, "Student"), ("Code BFS, DFS and A*", 5, "Student")]),
                ("Reasoning", "#F3EEF9", [("Build games and CSP solvers", 4, "Student"), ("Prove with logic and resolution", 3, "Student"),
                                          ("Reason with Bayes and fuzzy logic", 4, "Student")]),
                ("Launch", PANEL_G, [("Ship an expert system or chatbot", 5, "Student"), ("Enter a hackathon", 5, "Student, Team"),
                                     ("Start a research idea", 4, "Student, Faculty")])]
    h = 520
    p = []
    x0, k = 36, 0
    for name, fill, steps in sections:
        w = len(steps) * 140 + 12
        p.append(panel(x0, 112, w, 340, fill, name))
        for j, (t, score, who) in enumerate(steps):
            sx = x0 + 6 + j * 140
            col = {5: C_CONF, 4: C_AGENT, 3: C_HUMAN}[score]
            bh = score * 34
            p.append(block3d(sx + 40, 380 - bh, 50, bh, col, d=8) +
                     f'<text x="{sx + 65}" y="{372 - bh + 26}" fill="#fff" font-size="16" font-weight="800" text-anchor="middle">{score}</text>')
            words = t.split()
            lines, cur = [], ""
            for wd in words:
                if len(cur) + len(wd) > 18:
                    lines.append(cur)
                    cur = wd
                else:
                    cur = f"{cur} {wd}".strip()
            lines.append(cur)
            for li, ln in enumerate(lines[:3]):
                p.append(f'<text x="{sx + 65}" y="{398 + li * 15}" fill="{INK}" font-size="12" text-anchor="middle">{x(ln)}</text>')
            p.append(f'<text x="{sx + 65}" y="{444}" fill="{SOFT}" font-size="11" font-style="italic" text-anchor="middle">{x(who)}</text>')
            k += 1
        x0 += w + 18
    p.append(legend_row([("confident (5)", C_CONF), ("comfortable (4)", C_AGENT), ("challenging (3), extra support", C_HUMAN)], 478, 44))
    return frame(h, CAPTION, "Student journey through 26UAMPC204", "Expected confidence at each step, from 1 to 5; dips are planned for with extra support.", "\n".join(p))


FIGURES = {"course_mindmap": mindmap, "unit_flow": unit_flow, "semester_timeline": timeline,
           "assessment_pie": pie, "student_journey": journey}

if __name__ == "__main__":
    for name, fn in FIGURES.items():
        with open(os.path.join(OUT, f"{name}.svg"), "w", encoding="utf-8") as f:
            f.write(fn())
        print(f"wrote assets/{name}.svg")
