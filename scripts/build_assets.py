#!/usr/bin/env python3
"""Generate every profile SVG in ./assets from one design system.

    python scripts/build_assets.py                 # defaults for live metrics
    PROFILE_VIEWS=100 FOLLOWERS=10 STAR_COUNT=5 python scripts/build_assets.py
"""
import os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from svgkit import *

OUT = Path(__file__).resolve().parent.parent / "assets"
TOTAL = 8


def _beacon(s, cx, cy, col=CYA, r0=4, r1=15, dur="2.2s"):
    """Expanding radar ping ring around a status dot."""
    s.circle(cx, cy, r0, col)
    s.add(
        f'<circle cx="{cx}" cy="{cy}" r="{r0}" fill="none" stroke="{col}" stroke-width="1.5" class="pulse">'
        f'<animate attributeName="r" values="{r0};{r1}" dur="{dur}" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0.75;0" dur="{dur}" repeatCount="indefinite"/>'
        f'</circle>'
    )


def _packet(s, path_d, col=CYA, dur="5s", begin="0s", r=4):
    """Glowing signal packet traveling along an SVG path."""
    s.add(
        f'<g class="pulse">'
        f'<circle r="{r*2}" fill="{col}" opacity="0.22">'
        f'<animateMotion dur="{dur}" begin="{begin}" repeatCount="indefinite" path="{path_d}"/>'
        f'<animate attributeName="opacity" values="0;0.28;0.28;0" keyTimes="0;.08;.92;1" dur="{dur}" begin="{begin}" repeatCount="indefinite"/>'
        f'</circle>'
        f'<circle r="{r}" fill="{col}">'
        f'<animateMotion dur="{dur}" begin="{begin}" repeatCount="indefinite" path="{path_d}"/>'
        f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.08;.92;1" dur="{dur}" begin="{begin}" repeatCount="indefinite"/>'
        f'</circle>'
        f'</g>'
    )


# ═════════════════════════════ header ═══════════════════════════════════
def header():
    views = os.environ.get("PROFILE_VIEWS") or "—"
    followers = os.environ.get("FOLLOWERS") or "—"
    stars = os.environ.get("STAR_COUNT") or "—"
    s = Svg(1200, 590, "Prasad Jagdale, AI & ML engineering",
            "Header: name, role, system spec, system path from data to product, live GitHub metrics.")
    s.defs.append(f'<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">'
                  f'<path d="M32 0H0V32" fill="none" stroke="#141A28" stroke-width="1"/></pattern>')
    s.rect(.5, .5, 1199, 589, INK0, LINE, rx=16)
    s.rect(1, 1, 1198, 588, "url(#grid)", rx=15)
    for (cx, cy, sx, sy) in ((22, 22, 1, 1), (1178, 22, -1, 1), (22, 568, 1, -1), (1178, 568, -1, -1)):
        s.path(f"M{cx} {cy+sy*9}V{cy}H{cx+sx*9}", stroke=LINE2)

    # subtle animated top scanline
    s.add(
        f'<rect x="56" y="1" width="180" height="2" fill="url(#sig)" class="pulse">'
        f'<animate attributeName="x" values="56;964;56" dur="8s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0.2;0.9;0.2" dur="8s" repeatCount="indefinite"/>'
        f'</rect>'
    )

    # live status beacon
    _beacon(s, 60, 62, CYA, r0=4, r1=15, dur="2.2s")
    s.text(80, 66, "Open to connect", 12.5, 500, MID, mono=True)
    s.rect(200, 55, 7, 13, CYA, rx=1, extra='class="blink"')

    # identity
    s.text(52, 168, "Prasad Jagdale", 80, 700, HI, ls=-3.0)
    s.text(56, 224, "Engineering intelligent systems.", 28, 500, HI, ls=-.4)
    s.text(56, 258, "PGCP-AI fellow at C-DAC and Computer Engineering graduate", 16.5, 400, MID)
    s.text(56, 282, "building multimodal AI, NLP, and FastAPI backend systems.", 16.5, 400, MID)

    # system spec panel
    px, py, pw, ph = 716, 48, 428, 238
    s.rect(px + .5, py + .5, pw - 1, ph - 1, INK1, LINE2, rx=10)
    s.text(px + 24, py + 32, "system spec", 11.5, 500, LO, mono=True)
    s.circle(px + pw - 28, py + 28, 3.5, CYA, extra='class="glow"')
    rows = [("program", "PGCP-AI @ C-DAC Kharghar"),
            ("focus", "Multimodal AI, NLP, ML"),
            ("measured by", "Accuracy, recall, test suites"),
            ("foundation", "Python, Gemini, Groq, FastAPI")]
    for i, (k, v) in enumerate(rows):
        y = py + 46 + i * 46
        s.line(px + 24, y, px + pw - 24, y, LINE)
        s.text(px + 24, y + 29, k, 12, 400, LO, mono=True)
        s.text(px + 144, y + 29, v, 14.5, 500, HI)

    # system path
    s.text(56, 340, "system path", 11.5, 500, LO, mono=True)
    nodes = [("Data", "pandas, NumPy"), ("Features", "TF-IDF, MiniLM"),
             ("Models", "scikit-learn, CV"), ("Runtime", "ONNX, FastAPI"),
             ("Product", "APIs, web UI")]
    nw, nh, ny = 176, 62, 358
    gap = (1088 - 5 * nw) / 4
    cy = ny + nh / 2
    xs = [56 + i * (nw + gap) for i in range(5)]
    s.line(xs[0] + nw, cy, xs[-1], cy, LINE2, 1.25)
    s.line(xs[0] + nw, cy, xs[-1], cy, CYA, 1.25, extra='class="flow" opacity="0.45"')
    for i in range(4):
        x2 = xs[i + 1]
        s.path(f"M{x2-8} {cy-4.5}L{x2-1} {cy}L{x2-8} {cy+4.5}", stroke=LINE2, sw=1.25)
    pth = f"M{xs[0]} {cy}H{xs[-1]+nw}"
    _packet(s, pth, CYA, dur="5.5s", begin="0s", r=4)
    _packet(s, pth, VIO, dur="5.5s", begin="2.75s", r=3.5)

    for i, (lab, sub) in enumerate(nodes):
        x = xs[i]
        last = i == 4
        s.rect(x + .5, ny + .5, nw - 1, nh - 1, INK1, (CYA if last else LINE2), rx=8)
        s.text(x + 18, ny + 28, lab, 17, 650, HI, ls=-.2)
        s.text(x + 18, ny + 48, sub, 11.5, 400, LO, mono=True)
        s.circle(x, cy, 3.5, INK0, LINE2, 1.25)
        s.circle(x + nw, cy, 3.5, INK0, CYA if last else LINE2, 1.25)

    # metrics
    my = 466
    s.line(56, my, 1144, my, LINE2)
    cw = 1088 / 3
    for i, (lab, val) in enumerate([("profile views", views), ("followers", followers),
                                    ("repository stars", stars)]):
        x = 56 + i * cw
        if i: s.line(x, my + 20, x, my + 96, LINE)
        x0 = x + (24 if i else 0)
        s.text(x0, my + 40, lab, 12, 400, LO, mono=True)
        s.text(x0, my + 86, val, 40, 700, HI, ls=-1.2)
        col = VIO if i != 1 else CYA
        s.rect(x0, my + 100, 28, 2, col, extra='class="glow"')
        s.add(f'<rect x="{x0}" y="{my+100}" width="10" height="2" fill="{col}" class="pulse">'
              f'<animate attributeName="width" values="12;48;12" dur="3.6s" begin="{i*0.6}s" repeatCount="indefinite"/>'
              f'</rect>')
    s.line(56, my + 124, 1144, my + 124, LINE)
    return s


# ═════════════════════════════ 01 about ═════════════════════════════════
def about():
    s = Svg(1200, 520, "About Prasad Jagdale",
            "Profile summary: applied ML, NLP embeddings, FastAPI platforms and automated testing.")
    s.frame("about", 1, TOTAL, "Applied ML systems built to be evaluated.",
            "NLP embeddings, classical machine learning, FastAPI services and automated testing.")
    for i, ln in enumerate(["Turning machine learning models into reliable",
                            "applications. I focus on clean data pipelines,",
                            "reproducible evaluation, fast inference runtimes",
                            "and role-based backend APIs."]):
        s.text(56, 184 + i * 27, ln, 17, 400, MID)
    s.line(56, 316, 568, 316, LINE)
    _beacon(s, 62, 342, CYA, r0=3, r1=10, dur="2.4s")
    s.text(78, 346, "current program", 11.5, 500, LO, mono=True)
    s.text(56, 380, "PGCP-AI @ C-DAC Kharghar", 22, 650, HI, ls=-.4)
    s.text(56, 406, "Post Graduate Certificate Programme in Artificial", 14.5, 400, MID)
    s.text(56, 428, "Intelligence (Aug 2026 - Present) · B.E. Comp. Eng.", 14.5, 400, MID)
    s.line(620, 152, 620, 428, LINE)
    X = 668
    s.text(X, 170, "scope", 11.5, 500, LO, mono=True)
    scope = [("Multimodal AI", "Gemini, Groq, Ollama, FFmpeg, Pillow"),
             ("NLP & ML", "MiniLM, ONNX, scikit-learn, CV"),
             ("Backend & Web", "FastAPI, Vercel, ES Modules, PDF")]
    for i, (k, v) in enumerate(scope):
        y = 184 + i * 50
        s.line(X, y, 1144, y, LINE)
        s.text(X, y + 31, k, 17, 650, HI, ls=-.2)
        s.text(X + 190, y + 31, v, 14.5, 400, MID)
    s.line(X, 334, 1144, 334, LINE)
    s.text(X, 366, "currently building", 11.5, 500, LO, mono=True)
    items = ["Multimodal AI apps", "Diagram generation", "Sentence embeddings", "Automated testing"]
    for i, it in enumerate(items):
        cx = X + (i % 2) * 240
        cy = 392 + (i // 2) * 30
        col = CYA if i % 2 else VIO
        s.rect(cx, cy - 8, 8, 8, "none", col, rx=2, sw=1.5, extra='class="glow"')
        s.add(f'<rect x="{cx}" y="{cy-8}" width="8" height="8" rx="2" fill="{col}" opacity="0.3" class="pulse">'
              f'<animate attributeName="opacity" values="0.15;0.75;0.15" dur="2.4s" begin="{i*0.4}s" repeatCount="indefinite"/>'
              f'</rect>')
        s.text(cx + 20, cy, it, 15, 500, HI)
    return s


# ═════════════════════════════ 02 experience ════════════════════════════
def experience():
    s = Svg(1200, 640, "Education and Engineering", "Background: PGCP-AI at C-DAC Kharghar and B.E. in Computer Engineering.")
    s.frame("background", 2, TOTAL, "From Computer Engineering to Applied AI.",
            "Academic foundation in Computer Engineering layered with specialized AI training.")
    s.line(70, 196, 70, 408, LINE2, 1.5)
    s.rect(69, 196, 2, 212, "url(#sig)")
    _packet(s, "M70 408V196", CYA, dur="3.6s", begin="0s", r=3.5)
    # entry 1
    _beacon(s, 70, 196, CYA, r0=4, r1=15, dur="2.4s")
    s.circle(70, 196, 9, "none", CYA, 2)
    s.text(110, 204, "C-DAC Kharghar", 25, 700, HI, ls=-.6)
    s.tag(110, 220, "Aug 2026 - Present", "amber", mono=True, size=11.5, h=24)
    s.text(110, 272, "Post Graduate Certificate Programme", 14.5, 400, MID)
    s.text(110, 294, "in Artificial Intelligence (PGCP-AI).", 14.5, 400, MID)
    cols = [("NLP & Embeddings", ["MiniLM, TF-IDF", "Cosine similarity"]),
            ("Model Runtime", ["ONNX Runtime", "Fast inference"]),
            ("Classical ML", ["scikit-learn, CV", "GridSearchCV"]),
            ("Verification", ["Automated tests", "Holdout metrics"])]
    X0, CW = 470, 169
    s.line(X0, 168, 1144, 168, LINE2)
    for i, (h, ls) in enumerate(cols):
        x = X0 + i * CW
        if i: s.line(x, 180, x, 300, LINE)
        x0 = x + (18 if i else 0)
        s.text(x0, 202, h, 16, 650, HI, ls=-.2)
        for j, l in enumerate(ls):
            s.text(x0, 232 + j * 22, l, 13.5, 400, MID)
    s.line(X0, 316, 1144, 316, LINE)
    # entry 2
    s.circle(70, 408, 9, INK0, VIO, 2); s.circle(70, 408, 3.5, VIO)
    s.text(110, 416, "SPPU Pune", 25, 700, HI, ls=-.6)
    s.text(110, 446, "B.E. Computer Engineering · CGPA 7.57/10", 14.5, 400, MID)
    chain = ["Dataset", "Baseline", "Cross-Val", "ONNX", "FastAPI", "Tested"]
    cw_, gap = 92, 24.4
    s.line(X0, 384, 1144, 384, LINE2)
    s.text(X0, 408, "delivery path", 11.5, 500, LO, mono=True)
    _packet(s, f"M{X0} 439H1144", VIO, dur="4.4s", begin="0.5s", r=3.5)
    for i, c in enumerate(chain):
        x = X0 + i * (cw_ + gap)
        last = i == len(chain) - 1
        s.rect(x + .5, 422.5, cw_ - 1, 33, INK1, CYA if last else LINE2, rx=6)
        s.text(x + cw_ / 2, 443, c, 13, 600, HI, anchor="middle")
        if not last: s.arrow(x + cw_ + 3, 439, x + cw_ + gap - 3)
    s.text(X0, 496, "foundation", 11.5, 500, LO, mono=True)
    s.text(X0, 520, "Python, Java, data structures,", 14.5, 400, MID)
    s.text(X0, 542, "algorithms and web fundamentals", 14.5, 400, MID)
    s.text(X0 + 340, 496, "domain projects", 11.5, 500, LO, mono=True)
    s.text(X0 + 340, 520, "Automated ed-tech grading,", 14.5, 400, MID)
    s.text(X0 + 340, 542, "clinical tumor classification", 14.5, 400, MID)
    return s


# ═════════════════════════════ 03 focus ═════════════════════════════════
def _glyph(s, kind, x, y, col):
    k = dict(stroke=col, sw=1.6)
    s.add(f'<g class="float">')
    if kind == "agent":
        s.circle(x + 20, y + 20, 7, "none", col, 1.6)
        for (dx, dy) in ((20, 2), (3, 34), (37, 34)):
            s.line(x + 20, y + 20, x + dx, y + dy, LINE2)
            s.circle(x + dx, y + dy, 3.5, INK0, col, 1.6)
    elif kind == "graph":
        pts = [(6, 10), (32, 6), (14, 32), (36, 30)]
        for a, b in ((0, 1), (0, 2), (1, 3), (2, 3), (1, 2)):
            s.line(x + pts[a][0], y + pts[a][1], x + pts[b][0], y + pts[b][1], LINE2)
        for (dx, dy) in pts: s.circle(x + dx, y + dy, 4, INK0, col, 1.6)
    elif kind == "doc":
        s.path(f"M{x+8} {y+2}H{x+26}L{x+34} {y+10}V{y+38}H{x+8}Z", **k)
        s.path(f"M{x+26} {y+2}V{y+10}H{x+34}", **k)
        for i in range(3): s.line(x + 14, y + 20 + i * 6, x + 28, y + 20 + i * 6, LINE2, 1.6)
    else:
        for i, hh in enumerate((12, 22, 32)):
            bx, by = x + 6 + i * 11, y + 38 - hh
            s.add(
                f'<rect x="{bx}" y="{by}" width="7" height="{hh}" rx="1.5" fill="none" stroke="{col}" stroke-width="1.6">'
                f'<animate attributeName="height" values="{hh};{max(8, hh-8)};{hh}" dur="{1.8+i*0.4}s" repeatCount="indefinite"/>'
                f'<animate attributeName="y" values="{by};{by+(hh-max(8,hh-8))};{by}" dur="{1.8+i*0.4}s" repeatCount="indefinite"/>'
                f'</rect>'
            )
        s.line(x + 2, y + 39, x + 38, y + 39, LINE2)
    s.add('</g>')


def focus():
    s = Svg(1200, 600, "Current focus", "Four focus areas and the engineering loop from exploration to tested system.")
    s.frame("focus", 3, TOTAL, "What I'm building toward.",
            "Exploring the systems layer where models become reliable software.")
    items = [("agent", "Semantic NLP", ["Sentence embeddings,", "similarity & scoring."], VIO),
             ("graph", "Classical ML", ["Cross-validation, tuning", "and interpretable models."], CYA),
             ("doc", "FastAPI Backends", ["Timed workflows, autosave", "and role-based access."], VIO),
             ("bars", "Evaluation", ["Baselines, recall metrics", "and automated test suites."], CYA)]
    s.line(56, 160, 1144, 160, LINE2)
    for i, (g, t, d, c) in enumerate(items):
        x = 56 + i * 272
        if i: s.line(x, 176, x, 330, LINE)
        x0 = x + (26 if i else 0)
        _glyph(s, g, x0, 184, c)
        s.text(x0, 262, t, 21, 700, HI, ls=-.5)
        s.text(x0, 290, d[0], 14, 400, MID); s.text(x0, 310, d[1], 14, 400, MID)
    s.line(56, 336, 1144, 336, LINE)
    s.text(56, 380, "engineering loop", 11.5, 500, LO, mono=True)
    s.text(56, 408, "From baseline to tested system", 19, 650, HI, ls=-.3)
    stages = ["Explore", "Baseline", "Validate", "Optimize", "Test"]
    x1, x2, y = 120, 1080, 460
    s.line(x1, y, x2, y, LINE2, 1.5)
    s.rect(x1, y - 1, x2 - x1, 2, "url(#sig)")
    loop_path = f"M{x1} {y}H{x2}C{x2} {y+58} {x1} {y+58} {x1} {y}"
    _packet(s, loop_path, CYA, dur="6s", begin="0s", r=4)
    _packet(s, loop_path, VIO, dur="6s", begin="3s", r=3.5)
    for i, st in enumerate(stages):
        x = x1 + i * (x2 - x1) / 4
        s.circle(x, y, 8, INK0, VIO if i < 2 else CYA, 2)
        s.text(x, y - 22, st, 14.5, 600, HI, anchor="middle")
    s.path(f"M{x2} {y+12}C{x2} {y+58} {x1} {y+58} {x1} {y+14}", stroke=LINE2, sw=1.25, extra='class="flow"')
    s.path(f"M{x1-4.5} {y+21}L{x1} {y+13}L{x1+4.5} {y+21}", stroke=LINE2, sw=1.25)
    s.text(600, y + 64, "feedback into the next iteration", 11.5, 400, LO, mono=True, anchor="middle")
    return s


# ═════════════════════════════ 04 ai engineering ════════════════════════
def ai_engineering():
    s = Svg(1200, 640, "AI engineering capability map",
            "AI engineering as three layers: applied ML & NLP, modeling & inference, data & backend engineering.")
    s.frame("ai engineering", 4, TOTAL, "Intelligence, engineered into systems.",
            "The ML layer across embeddings, classical models, runtimes and evaluation.")
    layers = [
        ("L3", "Applied ML and NLP", "Turning embeddings and classifiers into practical evaluation workflows.",
         ["Sentence embeddings", "Semantic grading", "Tumor classification", "TF-IDF baseline", "Cosine similarity", "Recall optimization"], "cya"),
        ("L2", "Modeling and inference", "Selecting, tuning and serving models with reproducible performance.",
         ["MiniLM", "ONNX Runtime", "scikit-learn", "Logistic regression", "Decision trees", "GridSearchCV"], "vio"),
        ("L1", "Data and backend", "The layer that prepares datasets, serves APIs and verifies behavior.",
         ["pandas", "NumPy", "Matplotlib", "FastAPI", "Role-based access", "Automated tests"], "core"),
    ]
    y = 156
    for i, (lid, name, desc, tags, tone) in enumerate(layers):
        s.line(56, y, 1144, y, LINE2)
        s.text(56, y + 34, lid, 12, 500, LO, mono=True)
        col = CYA if tone == "cya" else (VIO if tone == "vio" else MID)
        s.circle(82, y + 30, 3, col, extra='class="glow"')
        s.text(96, y + 36, name, 20, 700, HI, ls=-.4)
        words, lines, cur = desc.split(), [], ""
        for w_ in words:
            if tw(cur + " " + w_, 13.5) > 270 and cur: lines.append(cur); cur = w_
            else: cur = (cur + " " + w_).strip()
        lines.append(cur)
        for j, l in enumerate(lines): s.text(96, y + 62 + j * 20, l, 13.5, 400, MID)
        s.tag_row(430, y + 26, tags, tone, maxw=714, gap=8, h=30, size=13.5)
        y += 112
    s.line(56, y, 1144, y, LINE2)
    s.text(56, y + 40, "currently exploring", 11.5, 500, LO, mono=True)
    for i, t in enumerate(["Deep learning architectures", "LLM & RAG pipelines", "Production ML APIs"]):
        x = 296 + i * 280
        _beacon(s, x, y + 36, CYA, r0=3.5, r1=10, dur=f"{2.2+i*0.3}s")
        s.text(x + 14, y + 41, t, 14.5, 500, HI)
    return s


# ═════════════════════════════ 05 tech stack ════════════════════════════
STACK = [
    ("L5", "AI, ML and multimodal", "LLMs, vision/audio pipelines, embeddings and data libraries.",
     ["Python", "Gemini API", "Groq", "Ollama", "MiniLM", "ONNX Runtime", "scikit-learn"],
     ["Pillow", "yt-dlp", "FFmpeg", "pandas", "NumPy", "Matplotlib"], "vio"),
    ("L4", "Backend and web", "APIs, serverless deployments and interactive frontend interfaces.",
     ["FastAPI", "Vercel", "JavaScript (ES6)", "HTML5 / CSS3"],
     ["REST APIs", "A4 Canvas PDF", "Role-based access"], "core"),
    ("L3", "Languages", "Core programming languages used across ML and software.",
     ["Python", "Java", "JavaScript"], [], "core"),
    ("L2", "Developer tooling", "Version control, interactive notebooks and automated verification.",
     ["Git", "GitHub", "Jupyter Notebook", "46+ Automated Tests"], [], "core"),
    ("L1", "Core CS and education", "Engineering foundations from B.E. Computer Engineering & C-DAC PGCP-AI.",
     ["DSA", "OOP", "DBMS", "Machine Learning", "Artificial Intelligence"], [], "core"),
]


def _stack(h):
    s = Svg(1200, h, "Technology stack", "Five-layer technology stack from core CS up to AI, ML and web interfaces.")
    s.frame("tech stack", 5, TOTAL, "Tools for building intelligent systems.",
            "A five-layer stack, from CS fundamentals up to ML and APIs.")
    y = 156
    for i, (lid, name, desc, core, sup, tone) in enumerate(STACK):
        s.line(56, y, 1144, y, LINE2)
        s.text(56, y + 36, lid, 12, 500, LO, mono=True)
        col = VIO if tone == "vio" else CYA
        s.circle(82, y + 32, 3, col, extra='class="glow"')
        s.text(96, y + 38, name, 18, 700, HI, ls=-.3)
        words, lines, cur = desc.split(), [], ""
        for w_ in words:
            if tw(cur + " " + w_, 13) > 250 and cur: lines.append(cur); cur = w_
            else: cur = (cur + " " + w_).strip()
        lines.append(cur)
        for j, l in enumerate(lines): s.text(96, y + 62 + j * 19, l, 13, 400, MID)
        b = s.tag_row(380, y + 22, core, tone, maxw=764, gap=8, h=28, size=13)
        if sup:
            b = s.tag_row(380, b + 8, sup, "sup", maxw=764, gap=8, h=28, size=13)
        y = max(b + 26, y + 62 + (len(lines) - 1) * 19 + 34)
    s.line(56, y, 1144, y, LINE2)
    return s, y


def tech_stack():
    _, y = _stack(2000)
    s, _ = _stack(y + 110)
    return s


# ═════════════════════════════ 06 projects ══════════════════════════════
def _pipeline(s, x, y, steps, col, delay="0s"):
    cx = x
    start_x = x
    for i, st in enumerate(steps):
        w = round(tw(st, 12.5, 600) + 22)
        s.rect(cx + .5, y + .5, w - 1, 27, INK2, LINE2, rx=5)
        s.text(cx + w / 2, y + 19, st, 12.5, 600, HI, anchor="middle")
        cx += w
        if i < len(steps) - 1:
            s.arrow(cx + 4, y + 14, cx + 26, col); cx += 30
    _packet(s, f"M{start_x} {y+14}H{cx}", col, dur="3.8s", begin=delay, r=3)


def projects():
    s = Svg(1200, 910, "Featured projects", "Two flagship AI systems and additional ML & academic highlights.")
    s.frame("projects", 6, TOTAL, "Systems I've built.",
            "Multimodal AI, NLP, machine learning pipelines and tested backend platforms.")
    s.text(56, 166, "ai and ml: flagship", 11.5, 500, LO, mono=True)
    feat = [("LectureLens", "Multimodal AI video-to-notes & diagram generator.",
             ["Dual-modality vision/audio pipeline with Gemini, Groq,", "Ollama failover, FFmpeg keyframes, Pillow & A4 PDFs."],
             ["FFmpeg", "Gemini / Groq", "Pillow", "A4 PDF"], CYA),
            ("Answer Evaluation (SAE)", "Semantic grading & timed assignment platform.",
             ["MiniLM embeddings via ONNX Runtime with FastAPI", "autosave, role-based access, and 11 automated tests."],
             ["MiniLM", "ONNX", "Cosine Sim", "FastAPI"], VIO)]
    for i, (t, d1, d2, steps, col) in enumerate(feat):
        x, y, w, h = 56 + i * 558, 182, 530, 232
        s.rect(x + .5, y + .5, w - 1, h - 1, INK1, LINE, rx=10)
        s.rect(x, y + 10, 3, 56, col, extra='class="glow"')
        _beacon(s, x + w - 28, y + 32, col, r0=3.5, r1=10, dur="2.6s")
        s.text(x + 28, y + 50, t, 24, 700, HI, ls=-.6)
        s.text(x + 28, y + 80, d1, 15, 500, HI)
        s.text(x + 28, y + 106, d2[0], 13.5, 400, MID); s.text(x + 28, y + 126, d2[1], 13.5, 400, MID)
        s.line(x + 28, y + 150, x + w - 28, y + 150, LINE)
        s.text(x + 28, y + 174, "pipeline", 11.5, 500, LO, mono=True)
        _pipeline(s, x + 28, y + 186, steps, col, delay=f"{i*1.2}s")
    ledger = [("ai and ml: also built", [
        ("Breast Tumor Classifier", "569 Wisconsin samples; 5-fold CV & GridSearchCV (90.4% acc).", ["scikit-learn", "pandas"]),
        ("LectureLens Engine", "1200x675 Pillow diagrams, multi-LLM failover & 46 tests.", ["Python", "Vercel"])]),
        ("academic background", [
        ("C-DAC Kharghar", "PGCP-AI · Post Graduate Certificate Programme in AI.", ["Aug 2026–Now"]),
        ("SPPU Pune", "B.E. in Computer Engineering · CGPA 7.57 / 10.00.", ["2021–2025"])])]
    y = 452
    for label, rows in ledger:
        s.text(56, y, label, 11.5, 500, LO, mono=True)
        y += 14
        for (n, d, tg) in rows:
            s.line(56, y, 1144, y, LINE)
            s.text(56, y + 38, n, 18, 700, HI, ls=-.3)
            s.text(320, y + 38, d, 14, 400, MID)
            s.tag_row(945, y + 20, tg, "sup", gap=6, h=26, size=12)
            y += 62
        s.line(56, y, 1144, y, LINE)
        y += 34
    s.text(56, y + 6, "More repositories and code at github.com/PrasadJagdale1939", 13, 400, LO, mono=True)
    return s


# ═════════════════════════════ 07 achievements ══════════════════════════
def _tile(s, x, y, label, col):
    s.rect(x + .5, y + .5, 43, 43, INK2, LINE2, rx=9)
    s.add('<g class="glow">')
    s.text(x + 22, y + 28, label, 14 if len(label) < 3 else 12, 700, col, anchor="middle")
    s.add('</g>')


def achievements():
    s = Svg(1200, 560, "Education and certifications",
            "Academic degrees, AI specialization and technical certifications.")
    s.frame("credentials", 7, TOTAL, "Education and certifications.",
            "Computer Engineering degree, C-DAC AI specialization and NPTEL certification.")
    s.text(56, 166, "education", 11.5, 500, LO, mono=True)
    edu = [("2026 - Present", "C-DAC Kharghar", "PGCP-AI"),
           ("2021 - 2025", "SPPU Pune", "B.E. Comp. Eng."),
           ("2018 - 2021", "Maharashtra Board", "HSC & SSC")]
    for i, (yr, n, tag_txt) in enumerate(edu):
        x, y, w, h = 56 + i * 372, 182, 344, 112
        s.rect(x + .5, y + .5, w - 1, h - 1, INK1, LINE, rx=10)
        s.rect(x + 20, y, w - 40, 2, AMB, extra='class="glow"')
        s.text(x + 24, y + 38, yr, 13, 500, AMB, mono=True)
        s.text(x + 24, y + 66, n, 21, 700, HI, ls=-.4)
        s.tag(x + 24, y + 78, tag_txt, "amber", size=12, h=24)
    s.text(56, 344, "certifications and milestones", 11.5, 500, LO, mono=True)
    certs = [("PY", "Python for Data Science", "SWAYAM-NPTEL", VIO),
             ("AI", "PGCP-AI Fellow", "C-DAC Kharghar", CYA),
             ("BE", "CGPA 7.57 / 10.00", "Savitribai Phule Pune Univ.", AMB)]
    for i, (g, r, d, c) in enumerate(certs):
        x = 56 + i * 372
        s.line(x, 360, x + 344, 360, LINE2)
        _tile(s, x, 380, g, c)
        s.text(x + 60, 400, r, 17, 700, HI, ls=-.3)
        s.text(x + 60, 422, d, 13, 400, MID)
    return s


# ═════════════════════════════ 08 connect ═══════════════════════════════
def connect():
    s = Svg(1200, 390, "Connect with Prasad Jagdale", "Contact channels: GitHub, LinkedIn, Email and Location.")
    s.frame("connect", 8, TOTAL, "Let's build something intelligent.",
            "Applied ML, NLP, FastAPI backends and engineering collaboration.")
    chans = [("GitHub", "PrasadJagdale1939", "globe"),
             ("LinkedIn", "in/prasad-jagdale-b5a221323", "in"),
             ("Email", "prasadjagdaleofficial@gmail.com", "mail"),
             ("Location", "Navi Mumbai, India", "pin")]
    for i, (n, v, ic) in enumerate(chans):
        x = 56 + i * 278
        s.line(x, 164, x + 252, 164, LINE2)
        s.add(f'<g class="float">')
        ix, iy = x, 184
        if ic == "globe":
            s.circle(ix + 12, iy + 12, 11, "none", CYA, 1.5)
            s.path(f"M{ix+12} {iy+1}C{ix+4} {iy+8} {ix+4} {iy+16} {ix+12} {iy+23}C{ix+20} {iy+16} {ix+20} {iy+8} {ix+12} {iy+1}", stroke=CYA, sw=1.5)
            s.line(ix + 1, iy + 12, ix + 23, iy + 12, CYA, 1.5)
        elif ic == "in":
            s.text(ix + 12, iy + 20, "in", 20, 800, CYA, anchor="middle")
        elif ic == "mail":
            s.rect(ix + 1, iy + 4, 22, 16, "none", VIO, rx=3, sw=1.5)
            s.path(f"M{ix+2} {iy+6}L{ix+12} {iy+14}L{ix+22} {iy+6}", stroke=VIO, sw=1.5)
        else:
            s.circle(ix + 12, iy + 10, 6, "none", CYA, 1.5)
            s.path(f"M{ix+12} {iy+23}L{ix+6} {iy+13}M{ix+12} {iy+23}L{ix+18} {iy+13}", stroke=CYA, sw=1.5)
        s.add('</g>')
        s.text(x, 244, n, 17, 700, HI, ls=-.3)
        s.text(x, 266, v, 12, 400, MID, mono=True)
    _beacon(s, 62, 334, CYA, r0=4, r1=12, dur="2.2s")
    s.text(80, 340, "Explore the data. Validate the model. Test the system.", 21, 650, HI, ls=-.4)
    return s


SECTIONS = {
    "header": header,
    "about": about,
    "experience": experience,
    "focus": focus,
    "ai-engineering": ai_engineering,
    "tech-stack": tech_stack,
    "projects": projects,
    "achievements": achievements,
    "connect": connect,
}

if __name__ == "__main__":
    only = set(sys.argv[1:])
    OUT.mkdir(exist_ok=True)
    for name, fn in SECTIONS.items():
        if only and name not in only:
            continue
        (OUT / f"{name}.svg").write_text(fn().render(), encoding="utf-8")
        print("wrote", f"assets/{name}.svg")
