"""Generate the NINAD_OS // CYBER HUD artwork used by README.md.

Run from the repository root:  python scripts/build_hud.py
Every SVG in assets/hud/ is rebuilt from the content defined below, so edit
text here rather than in the SVG files.
"""

from pathlib import Path
from textwrap import wrap
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets" / "hud"

BG = "#07060D"
PANEL = "#0E0B1A"
LINE = "#2A2140"
MAG = "#FF2BD6"
CYAN = "#00F0FF"
YEL = "#F9F002"
TEXT = "#E6E3FF"
DIM = "#8A84A8"
MONO = "font-family=\"'JetBrains Mono','Fira Code','SFMono-Regular',Consolas,'Liberation Mono',monospace\""

STYLE = f"""
<style>
  .blink {{ animation: blink 1s steps(1) infinite; }}
  .pulse {{ animation: pulse 2.2s ease-in-out infinite; }}
  .flick {{ animation: flick 5s linear infinite; }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  @keyframes pulse {{ 0%,100% {{ opacity: .35; }} 50% {{ opacity: 1; }} }}
  @keyframes flick {{ 0%,92%,100% {{ opacity: 1; }} 93% {{ opacity: .2; }} 95% {{ opacity: 1; }} 96% {{ opacity: .4; }} }}
</style>"""


def t(x, y, s, size=12, fill=TEXT, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" {MONO} font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def brackets(x, y, w, h, c, L=14, sw=2):
    """HUD corner brackets."""
    p = [
        f"M{x},{y+L} V{y} H{x+L}", f"M{x+w-L},{y} H{x+w} V{y+L}",
        f"M{x},{y+h-L} V{y+h} H{x+L}", f"M{x+w-L},{y+h} H{x+w} V{y+h-L}",
    ]
    return "".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}"/>' for d in p)


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>{STYLE}{body}</svg>\n')


def save(name, content):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(content, encoding="utf-8", newline="\n")
    print("wrote", name)


# ─────────────────────────────── HERO ───────────────────────────────
def hero():
    W, H = 900, 340
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    # synthwave perspective floor
    b.append('<defs><linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">'
             f'<stop offset="0" stop-color="{MAG}" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="{MAG}" stop-opacity=".55"/></linearGradient>'
             '<linearGradient id="nm" x1="0" y1="0" x2="1" y2="0">'
             f'<stop offset="0" stop-color="{TEXT}"/><stop offset=".55" stop-color="{TEXT}"/>'
             f'<stop offset="1" stop-color="{CYAN}"/></linearGradient>'
             '<radialGradient id="sweep" cx="0" cy="0" r="1">'
             f'<stop offset="0" stop-color="{CYAN}" stop-opacity=".0"/>'
             f'<stop offset="1" stop-color="{CYAN}" stop-opacity=".0"/></radialGradient></defs>')
    hz = 250
    g = ['<g stroke="url(#fade)" stroke-width="1">']
    for i in range(-12, 13):
        g.append(f'<line x1="{450 + i*18}" y1="{hz}" x2="{450 + i*110}" y2="{H}"/>')
    for k, y in enumerate([hz + 4, hz + 10, hz + 19, hz + 31, hz + 47, hz + 68, hz + 90]):
        g.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" opacity="{0.3 + k*0.1:.1f}"/>')
    g.append("</g>")
    b += g
    b.append(f'<line x1="0" y1="{hz}" x2="{W}" y2="{hz}" stroke="{MAG}" stroke-width="1.5" opacity=".9"/>')

    # top status bar
    b.append(f'<rect x="0" y="0" width="{W}" height="30" fill="{PANEL}"/>')
    b.append(f'<line x1="0" y1="30" x2="{W}" y2="30" stroke="{LINE}"/>')
    b.append(t(18, 20, "NINAD_OS v3.0", 12, MAG, 700))
    b.append(t(130, 20, "// NEURAL LINK ESTABLISHED", 12, DIM))
    b.append(f'<circle cx="{W-110}" cy="15" r="5" fill="#FF3B5C" class="blink"/>')
    b.append(t(W - 98, 20, "REC", 12, "#FF3B5C", 700))
    b.append(t(W - 18, 20, "PUNE.IN", 12, CYAN, 400, "end"))

    # glitch name: two offset coloured copies under a white top layer
    name_y = 128
    def name(fill, dx, cls):
        return (f'<text x="{40+dx}" y="{name_y}" {MONO} font-size="74" font-weight="800" '
                f'letter-spacing="4" fill="{fill}" class="{cls}">NINAD DEO</text>')
    b.append('<style>'
             '.gm{animation:gm 3.2s infinite steps(1);opacity:.85}'
             '.gc{animation:gc 3.2s infinite steps(1);opacity:.85}'
             '@keyframes gm{0%{transform:translate(-3px,0)}8%{transform:translate(4px,-2px)}9%{transform:translate(-6px,1px)}10%{transform:translate(-3px,0)}55%{transform:translate(-2px,1px)}56%{transform:translate(8px,0)}57%{transform:translate(-3px,0)}}'
             '@keyframes gc{0%{transform:translate(3px,0)}8%{transform:translate(-5px,2px)}9%{transform:translate(6px,-1px)}10%{transform:translate(3px,0)}55%{transform:translate(2px,-1px)}56%{transform:translate(-8px,0)}57%{transform:translate(3px,0)}}'
             '</style>')
    b.append(name(MAG, 0, "gm"))
    b.append(name(CYAN, 0, "gc"))
    b.append(name("url(#nm)", 0, "flick"))

    b.append(f'<text x="42" y="166" {MONO} font-size="15" font-weight="700" letter-spacing="2" fill="{CYAN}">'
             f'SECURITY RESEARCHER <tspan fill="{MAG}">//</tspan> AI BUILDER <tspan fill="{MAG}">//</tspan> SYSTEMS ENGINEER</text>')
    b.append(t(42, 200, "> breaking systems responsibly. building them securely.", 13, YEL))
    b.append(f'<rect x="452" y="189" width="9" height="14" fill="{YEL}" class="blink"/>')

    # radar
    cx, cy, r = 770, 132, 78
    rad = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{PANEL}" stroke="{CYAN}" stroke-opacity=".7"/>']
    for rr in (r * 0.66, r * 0.33):
        rad.append(f'<circle cx="{cx}" cy="{cy}" r="{rr:.0f}" fill="none" stroke="{CYAN}" stroke-opacity=".25"/>')
    rad.append(f'<line x1="{cx-r}" y1="{cy}" x2="{cx+r}" y2="{cy}" stroke="{CYAN}" stroke-opacity=".2"/>')
    rad.append(f'<line x1="{cx}" y1="{cy-r}" x2="{cx}" y2="{cy+r}" stroke="{CYAN}" stroke-opacity=".2"/>')
    rad.append(f'<g><path d="M{cx},{cy} L{cx+r},{cy} A{r},{r} 0 0,0 {cx + r*0.866:.1f},{cy - r*0.5:.1f} Z" '
               f'fill="{CYAN}" fill-opacity=".22"/>'
               f'<line x1="{cx}" y1="{cy}" x2="{cx+r}" y2="{cy}" stroke="{CYAN}" stroke-width="2"/>'
               f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" '
               f'to="-360 {cx} {cy}" dur="4s" repeatCount="indefinite"/></g>')
    for bx, by, c, d in [(cx + 30, cy - 35, MAG, "0s"), (cx - 42, cy + 20, YEL, "1.3s"), (cx + 18, cy + 46, MAG, "2.6s")]:
        rad.append(f'<circle cx="{bx}" cy="{by}" r="4" fill="{c}">'
                   f'<animate attributeName="opacity" values="0;1;0" dur="4s" begin="{d}" repeatCount="indefinite"/></circle>')
    rad.append(t(cx, cy + r + 18, "THREAT SCAN // ACTIVE", 10, CYAN, 400, "middle"))
    b += rad
    b.append(brackets(10, 40, W - 20, H - 50, MAG, 18, 2))

    # bottom ticker
    tick = "  ◆  ".join(["KAALCHKRA", "ZORA", "Q-TRACE", "DARKSENTINEL", "ACDI-ICS",
                         "SENTINEL GRID", "DIVYA-DRISHTI", "POST-QUANTUM", "ICS/SCADA", "THREAT INTEL"])
    b.append(f'<rect x="0" y="{H-26}" width="{W}" height="26" fill="{BG}" fill-opacity=".85"/>')
    b.append(f'<line x1="0" y1="{H-26}" x2="{W}" y2="{H-26}" stroke="{LINE}"/>')
    b.append(f'<g><text x="0" y="{H-9}" {MONO} font-size="11" fill="{MAG}" letter-spacing="2">'
             f'{escape(tick + "  ◆  " + tick)}</text>'
             f'<animateTransform attributeName="transform" type="translate" from="0 0" to="-1046 0" '
             f'dur="22s" repeatCount="indefinite"/></g>')
    save("hero.svg", svg(W, H, "".join(b), "Ninad Deo — Security Researcher, AI Builder, Systems Engineer"))


# ─────────────────────────── SECTION HEADERS ───────────────────────────
SECTIONS = [
    ("01", "SYSTEM IDENTITY", "SYS.IDENT"),
    ("02", "WHOAMI", "OPERATOR.PROFILE"),
    ("03", "ACTIVE MISSIONS", "RESEARCH.FOCUS"),
    ("04", "FLAGSHIP MODULES", "PROJECTS.CORE"),
    ("05", "PROJECT DIRECTORY", "INDEX.ALL"),
    ("06", "RESEARCH LOG", "PUBLICATIONS"),
    ("07", "OPERATIVE DOSSIER", "EXPERIENCE.LEADERSHIP"),
    ("08", "ACHIEVEMENTS UNLOCKED", "TROPHY.VAULT"),
    ("09", "ARSENAL", "TECH.STACK"),
    ("10", "TELEMETRY", "GITHUB.ANALYTICS"),
    ("11", "SIGNAL TRACE", "CONTRIBUTION.SNAKE"),
    ("12", "OPEN CHANNEL", "CONNECT"),
]


def headers():
    W, H = 900, 54
    for i, (num, title, tag) in enumerate(SECTIONS):
        acc = MAG if i % 2 == 0 else CYAN
        alt = CYAN if acc == MAG else MAG
        b = [f'<polygon points="0,6 14,0 {W},0 {W},{H-6} {W-14},{H} 0,{H}" fill="{PANEL}" stroke="{LINE}"/>',
             f'<rect x="0" y="6" width="5" height="{H-12}" fill="{acc}"/>',
             t(22, 35, f"[{num}]", 17, alt, 700),
             t(78, 36, title, 21, TEXT, 800, extra='letter-spacing="3"'),
             t(W - 22, 34, f"// {tag}", 11, acc, 400, "end", 'class="pulse"')]
        tw = 78 + len(title) * 15.5 + 20
        end = W - 30 - len(tag) * 7 - 24
        if end > tw:
            b.append(f'<line x1="{tw:.0f}" y1="28" x2="{end:.0f}" y2="28" stroke="{acc}" stroke-opacity=".35" stroke-dasharray="2 6"/>')
        save(f"sec-{num}.svg", svg(W, H, "".join(b), f"{num} {title}"))


# ─────────────────────────── PROJECT CARDS ───────────────────────────
def art(kind, x, y, c):
    """Small line-art emblem, 110x96, top-left at (x, y)."""
    a = []
    if kind == "graph":  # temporal threat graph
        pts = [(10, 70), (35, 30), (60, 60), (82, 18), (100, 50)]
        a.append(f'<line x1="{x}" y1="{y+88}" x2="{x+110}" y2="{y+88}" stroke="{c}" stroke-opacity=".4"/>')
        for k in range(6):
            a.append(f'<line x1="{x+k*20+5}" y1="{y+84}" x2="{x+k*20+5}" y2="{y+92}" stroke="{c}" stroke-opacity=".5"/>')
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            a.append(f'<line x1="{x+x1}" y1="{y+y1}" x2="{x+x2}" y2="{y+y2}" stroke="{c}" stroke-width="1.5"/>')
        a.append(f'<line x1="{x+35}" y1="{y+30}" x2="{x+60}" y2="{y+60}" stroke="{c}" stroke-opacity=".4"/>')
        a.append(f'<line x1="{x+60}" y1="{y+60}" x2="{x+100}" y2="{y+50}" stroke="{c}" stroke-dasharray="3 3"/>')
        for i, (px, py) in enumerate(pts):
            a.append(f'<circle cx="{x+px}" cy="{y+py}" r="{6 if i == 3 else 4}" fill="{BG}" stroke="{c}" stroke-width="2"/>')
        a.append(f'<circle cx="{x+82}" cy="{y+18}" r="10" fill="none" stroke="{c}" class="pulse"/>')
    elif kind == "road":  # curved road + eye
        a.append(f'<path d="M{x+10},{y+94} C{x+30},{y+50} {x+90},{y+60} {x+70},{y+10}" fill="none" stroke="{c}" stroke-width="2"/>')
        a.append(f'<path d="M{x+40},{y+94} C{x+60},{y+56} {x+110},{y+62} {x+92},{y+10}" fill="none" stroke="{c}" stroke-width="2"/>')
        a.append(f'<path d="M{x+25},{y+94} C{x+45},{y+53} {x+100},{y+61} {x+81},{y+10}" fill="none" stroke="{c}" stroke-dasharray="5 5" stroke-opacity=".6"/>')
        a.append(f'<path d="M{x+4},{y+30} Q{x+30},{y+6} {x+56},{y+30} Q{x+30},{y+54} {x+4},{y+30} Z" fill="none" stroke="{c}" stroke-width="1.5"/>')
        a.append(f'<circle cx="{x+30}" cy="{y+30}" r="7" fill="{c}" class="pulse"/>')
    elif kind == "shield":
        a.append(f'<path d="M{x+55},{y+4} L{x+96},{y+18} V{y+48} C{x+96},{y+72} {x+76},{y+86} {x+55},{y+94} '
                 f'C{x+34},{y+86} {x+14},{y+72} {x+14},{y+48} V{y+18} Z" fill="none" stroke="{c}" stroke-width="2"/>')
        a.append(f'<polyline points="{x+32},{y+40} {x+50},{y+56} {x+66},{y+34} {x+80},{y+62}" fill="none" stroke="{c}" stroke-width="1.5" stroke-dasharray="3 3"/>')
        for px, py in [(32, 40), (50, 56), (66, 34), (80, 62)]:
            a.append(f'<circle cx="{x+px}" cy="{y+py}" r="3.5" fill="{c}"/>')
        a.append(f'<circle cx="{x+80}" cy="{y+62}" r="8" fill="none" stroke="{c}" class="pulse"/>')
    elif kind == "web":  # threat intel graph web
        cx, cy = x + 55, y + 48
        import math
        outer = [(cx + 42 * math.cos(k * math.pi / 3), cy + 42 * math.sin(k * math.pi / 3)) for k in range(6)]
        inner = [(cx + 20 * math.cos(k * math.pi / 3 + 0.5), cy + 20 * math.sin(k * math.pi / 3 + 0.5)) for k in range(6)]
        for px, py in outer:
            a.append(f'<line x1="{cx}" y1="{cy}" x2="{px:.1f}" y2="{py:.1f}" stroke="{c}" stroke-opacity=".45"/>')
        a.append(f'<polygon points="{" ".join(f"{px:.1f},{py:.1f}" for px, py in outer)}" fill="none" stroke="{c}" stroke-width="1.5"/>')
        a.append(f'<polygon points="{" ".join(f"{px:.1f},{py:.1f}" for px, py in inner)}" fill="none" stroke="{c}" stroke-opacity=".6"/>')
        for px, py in outer:
            a.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4" fill="{BG}" stroke="{c}" stroke-width="1.5"/>')
        a.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{c}" class="pulse"/>')
    elif kind == "lattice":  # post-quantum lattice + key
        for i in range(5):
            for j in range(4):
                px, py = x + 8 + i * 22 + (j % 2) * 11, y + 10 + j * 22
                a.append(f'<circle cx="{px}" cy="{py}" r="2.5" fill="{c}" fill-opacity="{0.35 + 0.15*((i+j) % 3)}"/>')
        a.append(f'<line x1="{x+8}" y1="{y+10}" x2="{x+63}" y2="{y+76}" stroke="{c}" stroke-width="1.5"/>')
        a.append(f'<line x1="{x+8}" y1="{y+10}" x2="{x+96}" y2="{y+32}" stroke="{c}" stroke-width="1.5"/>')
        a.append(f'<circle cx="{x+72}" cy="{y+70}" r="11" fill="{BG}" stroke="{c}" stroke-width="2"/>')
        a.append(f'<path d="M{x+83},{y+70} H{x+106} M{x+98},{y+70} V{y+78} M{x+104},{y+70} V{y+76}" stroke="{c}" stroke-width="2" fill="none"/>')
    elif kind == "wave":  # ICS sensor waveform + anomaly
        a.append(f'<rect x="{x+2}" y="{y+6}" width="106" height="84" fill="none" stroke="{c}" stroke-opacity=".35"/>')
        for k in range(1, 4):
            a.append(f'<line x1="{x+2}" y1="{y+6+k*21}" x2="{x+108}" y2="{y+6+k*21}" stroke="{c}" stroke-opacity=".12"/>')
        a.append(f'<polyline points="{x+4},{y+52} {x+16},{y+44} {x+28},{y+54} {x+40},{y+42} {x+52},{y+50} {x+60},{y+16} '
                 f'{x+66},{y+82} {x+74},{y+46} {x+86},{y+52} {x+98},{y+44} {x+106},{y+50}" fill="none" stroke="{c}" stroke-width="2"/>')
        a.append(f'<rect x="{x+54}" y="{y+10}" width="18" height="76" fill="{c}" fill-opacity=".12" class="pulse"/>')
    elif kind == "cams":  # camera wall grid
        for i in range(3):
            for j in range(3):
                a.append(f'<rect x="{x+4+i*36}" y="{y+4+j*30}" width="32" height="26" fill="none" stroke="{c}" stroke-opacity=".7"/>')
        a.append(f'<rect x="{x+46}" y="{y+40}" width="16" height="12" fill="none" stroke="{c}" stroke-width="2" class="pulse"/>')
        a.append(f'<circle cx="{x+16}" cy="{y+15}" r="2.5" fill="#FF3B5C" class="blink"/>')
        a.append(f'<polyline points="{x+20},{y+75} {x+54},{y+46} {x+92},{y+20}" fill="none" stroke="{c}" stroke-dasharray="3 3"/>')
    return "".join(a)


CARDS = [
    dict(file="card-kaalchkra.svg", mod="01", name="KAALCHKRA", c="#B26BFF", art="graph", status="ACTIVE DEV",
         sub="Temporal threat graph engine",
         desc="Correlates physical access, device and network events into explainable incidents, with next-hop prediction and timeline replay.",
         tags=["FastAPI", "PostgreSQL", "NetworkX", "React"]),
    dict(file="card-zora.svg", mod="02", name="ZORA", c="#FF3B5C", art="shield", status="EDR",
         sub="AI-powered EDR + attack paths",
         desc="Nmap/OpenVAS ingestion, NVD and CISA KEV enrichment, attack-path correlation and an AI SOC Copilot with human-approved remediation.",
         tags=["TypeScript", "Fastify", "Llama 3.3", "ATT&CK"]),
    dict(file="card-darksentinel.svg", mod="03", name="DARKSENTINEL", c=CYAN, art="web", status="LIVE",
         sub="Explainable threat intelligence",
         desc="Threat-intel feeds to STIX 2.1 on Neo4j, SHAP-explained device risk, dry-run quarantine and a real-time 3D command centre.",
         tags=["Python", "STIX 2.1", "Neo4j", "SHAP"]),
    dict(file="card-qtrace.svg", mod="04", name="Q-TRACE", c="#FFB000", art="lattice", status="SIH 2026",
         sub="Post-quantum migration platform",
         desc="Finds quantum-vulnerable crypto in code, deps, SSH and TLS. Mosca risk scoring, NIST FIPS 203/204/205 advice, CycloneDX CBOM.",
         tags=["FastAPI", "Semgrep", "React", "CycloneDX"]),
    dict(file="card-acdi.svg", mod="05", name="ACDI-ICS", c="#39FF14", art="wave", status="IRAI 2026",
         sub="Adversarial diffusion for ICS",
         desc="Conditional diffusion models synthesise physics-constrained failure data, hardened with PGD guidance and TRADES training.",
         tags=["PyTorch", "DDPM", "LSTM", "SWaT"]),
    dict(file="card-sentinelgrid.svg", mod="06", name="SENTINEL GRID", c="#3B8BFF", art="cams", status="PROTOTYPE",
         sub="Video management + analytics",
         desc="Federated CCTV registry on PostGIS with YOLO11 + ByteTrack, ANPR, cross-camera tracing and chain-of-custody export.",
         tags=["YOLO11", "ByteTrack", "PostGIS", "go2rtc"]),
    dict(file="card-divyadrishti.svg", mod="07", name="DIVYA-DRISHTI", c=YEL, art="road", status="LIVE",
         sub="Road-safety intelligence",
         desc="Curvature-based bend risk and advisory speeds for rural highways, plus an in-browser YOLO11 dashcam hazard detector.",
         tags=["FastAPI", "XGBoost", "MapLibre", "ONNX"]),
]


def card(d):
    W, H, c = 440, 268, d["c"]
    b = [f'<polygon points="0,0 {W-22},0 {W},22 {W},{H} 22,{H} 0,{H-22}" fill="{PANEL}" stroke="{c}" stroke-opacity=".55"/>',
         f'<polygon points="{W-22},0 {W},22 {W},0" fill="{c}"/>',
         f'<line x1="18" y1="34" x2="{W-18}" y2="34" stroke="{LINE}"/>',
         t(18, 24, f"MODULE_{d['mod']}", 11, DIM),
         f'<rect x="{W-28-len(d["status"])*7.2-12:.0f}" y="10" width="{len(d["status"])*7.2+12:.0f}" height="18" fill="{c}" fill-opacity=".14" stroke="{c}"/>',
         t(W - 28 - (len(d["status"]) * 7.2 + 12) / 2, 23, d["status"], 11, c, 700, "middle"),
         t(18, 66, d["name"], 24, c, 800, extra='letter-spacing="2"'),
         t(18, 88, d["sub"], 12.5, TEXT, 700)]
    for i, line in enumerate(wrap(d["desc"], 37)):
        b.append(t(18, 114 + i * 18, line, 12, DIM))
    b.append(art(d["art"], 312, 48, c))
    x = 18
    for tag in d["tags"]:
        w = len(tag) * 7 + 14
        b.append(f'<rect x="{x}" y="{H-42}" width="{w}" height="20" fill="{BG}" stroke="{c}" stroke-opacity=".6"/>')
        b.append(t(x + w / 2, H - 28, tag, 11, TEXT, 400, "middle"))
        x += w + 6
    b.append(t(W - 18, H - 28, "ACCESS >", 11, c, 700, "end", 'class="blink"'))
    save(d["file"], svg(W, H, "".join(b), f"{d['name']} — {d['sub']}"))


# ─────────────────────────── RESEARCH TIMELINE ───────────────────────────
def research():
    W, H = 900, 250
    items = [
        ("PRESENTED", CYAN, "ACDI-ICS", "AI-Assisted Cyber Defense for Industrial Control Systems", "IRAI 2026 · Australia"),
        ("ACCEPTED", "#39FF14", "QSHIELD", "AI-Assisted Decision Support for Enterprise PQC Migration", "BRAINCON · Vietnam"),
        ("ONGOING", MAG, "ASFG-ICS", "Adversarial-Aware Synthetic Failure Generation for Robust ICS Predictive Maintenance", "research direction"),
        ("ONGOING", MAG, "DARKSENTINEL", "Explainable, robustness-aware AI for CTI extraction and prioritisation", "research direction"),
    ]
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>', brackets(4, 4, W - 8, H - 8, CYAN, 16, 2),
         f'<line x1="40" y1="62" x2="{W-40}" y2="62" stroke="{LINE}" stroke-width="2"/>',
         f'<line x1="40" y1="62" x2="{W/2:.0f}" y2="62" stroke="{CYAN}" stroke-width="2"/>',
         f'<line x1="{W/2:.0f}" y1="62" x2="{W-40}" y2="62" stroke="{MAG}" stroke-width="2" stroke-dasharray="4 6"/>']
    col = (W - 80) / 4
    for i, (st, c, name, title, venue) in enumerate(items):
        cx = 40 + col * i + col / 2
        b.append(f'<rect x="{cx - len(st)*3.9 - 8:.0f}" y="18" width="{len(st)*7.8+16:.0f}" height="20" fill="{c}" fill-opacity=".14" stroke="{c}"/>')
        b.append(t(cx, 32, st, 11, c, 700, "middle"))
        cls = 'class="pulse"' if st == "ONGOING" else ""
        b.append(f'<circle cx="{cx:.0f}" cy="62" r="9" fill="{BG}" stroke="{c}" stroke-width="2"/>')
        b.append(f'<circle cx="{cx:.0f}" cy="62" r="4" fill="{c}" {cls}/>')
        b.append(t(cx, 98, name, 15, TEXT, 800, "middle", 'letter-spacing="1"'))
        for k, line in enumerate(wrap(title, 27)[:4]):
            b.append(t(cx, 122 + k * 17, line, 11.5, DIM, 400, "middle"))
        b.append(t(cx, 206, venue, 11.5, c, 700, "middle"))
    save("research.svg", svg(W, H, "".join(b), "Research log: presented, accepted and ongoing work"))


# ─────────────────────────── DOSSIER ───────────────────────────
def dossier():
    W, H = 900, 330
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    # left: security experience
    b.append(f'<rect x="8" y="8" width="420" height="{H-16}" fill="{PANEL}" stroke="{LINE}"/>')
    b.append(brackets(8, 8, 420, H - 16, MAG, 14, 2))
    b.append(t(28, 40, "▸ FIELD EXPERIENCE", 13, MAG, 700, extra='letter-spacing="2"'))
    exp = [("SECURITY ASSOCIATE INTERN", "OffSecDiary",
            "VAPT · OSINT · malware analysis support · OWASP & API security · technical reporting"),
           ("SECURITY RESEARCHER INTERN", "BloggersCon Vision Pvt. Ltd.",
            "Web app VAPT · recon & attack-surface mapping · vulnerability validation · remediation reports")]
    y = 78
    for role, org, det in exp:
        b.append(f'<rect x="28" y="{y-13}" width="4" height="62" fill="{MAG}"/>')
        b.append(t(42, y, role, 13, TEXT, 800))
        b.append(t(42, y + 19, org, 12, CYAN, 700))
        for k, line in enumerate(wrap(det, 50)):
            b.append(t(42, y + 38 + k * 16, line, 11, DIM))
        y += 104
    b.append(t(28, H - 26, "CLEARANCE: OFFENSIVE + DEFENSIVE", 10, DIM, 400, extra='class="pulse"'))
    # right: leadership
    x0 = 440
    b.append(f'<rect x="{x0}" y="8" width="452" height="{H-16}" fill="{PANEL}" stroke="{LINE}"/>')
    b.append(brackets(x0, 8, 452, H - 16, CYAN, 14, 2))
    b.append(t(x0 + 20, 40, "▸ COMMAND & COMMUNITY", 13, CYAN, 700, extra='letter-spacing="2"'))
    lead = [("CYBERSECURITY LEAD", "GDG on Campus SSPU", "CURRENT"),
            ("VICE CHAIR", "IEEE SIGHT Pune Section", ""),
            ("SOCIAL MEDIA HEAD", "IEEE Pune Section SAC", ""),
            ("INTERIM CHAIR", "IEEE Student Branch SSPU", ""),
            ("STUDENT EXECUTIVE LEAD", "IEEE Eu-Reka", "2026"),
            ("PILOT COORDINATOR & AMBASSADOR", "IEEE YESIST12", "2026")]
    y = 72
    for role, org, tag in lead:
        b.append(f'<polygon points="{x0+22},{y-9} {x0+30},{y-5} {x0+22},{y-1}" fill="{CYAN}"/>')
        b.append(t(x0 + 38, y - 1, role, 12, TEXT, 800))
        b.append(t(x0 + 38, y + 15, org, 11.5, DIM))
        if tag:
            c = "#39FF14" if tag == "CURRENT" else YEL
            b.append(f'<rect x="{x0+436-len(tag)*7-14}" y="{y-14}" width="{len(tag)*7+12}" height="17" fill="{c}" fill-opacity=".12" stroke="{c}"/>')
            b.append(t(x0 + 436 - 8 - len(tag) * 3.5, y - 2, tag, 10, c, 700, "middle"))
        y += 38
    b.append(t(x0 + 20, H - 26, "SPEAKER: IEEE PRAXIS · GDG TECH HORIZON 2026", 10, DIM))
    save("dossier.svg", svg(W, H, "".join(b), "Experience and leadership"))


# ─────────────────────────── ACHIEVEMENTS ───────────────────────────
def achievements():
    W, H = 900, 190
    items = [("1ST PLACE", "#FFD700", "Cybersecurity Track", "IEEE AISYWLC 2025"),
             ("ACCEPTED", "#39FF14", "QShield paper", "BRAINCON · Vietnam"),
             ("PRESENTED", CYAN, "ACDI-ICS", "IRAI 2026 · Australia"),
             ("RECOGNISED", "#FFB000", "Q-TRACE · NTRO", "SIH 2026 (internal)"),
             ("SELECTED", MAG, "Cross-border sprint", "UNESCO × Manchester")]
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    w = (W - 16 - 4 * 10) / 5
    for i, (big, c, l1, l2) in enumerate(items):
        x = 8 + i * (w + 10)
        b.append(f'<polygon points="{x},8 {x+w-16:.0f},8 {x+w:.0f},24 {x+w:.0f},{H-8} {x+16},{H-8} {x},{H-24}" fill="{PANEL}" stroke="{c}" stroke-opacity=".6"/>')
        cx = x + w / 2
        b.append(t(cx, 34, "ACHIEVEMENT UNLOCKED", 8.5, DIM, 400, "middle", 'letter-spacing="1"'))
        # hexagon emblem
        import math
        hx = " ".join(f"{cx + 22*math.cos(math.pi/6 + k*math.pi/3):.1f},{72 + 22*math.sin(math.pi/6 + k*math.pi/3):.1f}" for k in range(6))
        b.append(f'<polygon points="{hx}" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-width="2"/>')
        b.append(f'<polygon points="{cx},{60} {cx+4},{69} {cx+13},{69} {cx+6},{75} {cx+9},{84} {cx},{79} {cx-9},{84} {cx-6},{75} {cx-13},{69} {cx-4},{69}" fill="{c}" class="pulse"/>')
        b.append(t(cx, 118, big, 14, c, 800, "middle", 'letter-spacing="1"'))
        b.append(t(cx, 140, l1, 11, TEXT, 700, "middle"))
        b.append(t(cx, 158, l2, 10.5, DIM, 400, "middle"))
    save("achievements.svg", svg(W, H, "".join(b), "Achievements"))


# ─────────────────────────── ARSENAL ───────────────────────────
def arsenal():
    W, H = 900, 340
    mods = [("LANGUAGES", MAG, ["Python", "TypeScript", "JavaScript", "SQL", "Bash"]),
            ("FRONTEND", CYAN, ["React 19", "Next.js", "Vite", "Tailwind CSS", "Three.js"]),
            ("BACKEND & DATA", YEL, ["FastAPI", "Node · Express · Fastify", "Prisma · SQLAlchemy", "PostgreSQL · PostGIS", "Supabase · Neo4j"]),
            ("AI / ML", "#39FF14", ["PyTorch", "TensorFlow · Keras", "scikit-learn · XGBoost", "YOLO11 · ByteTrack", "SHAP · diffusion models"]),
            ("SECURITY", "#FF3B5C", ["VAPT · OWASP · API sec", "Nmap · OpenVAS · Burp", "Semgrep · CycloneDX", "STIX 2.1 · MITRE ATT&CK", "PQC · ICS/SCADA"]),
            ("INFRA & OPS", "#3B8BFF", ["Docker · Compose", "GitHub Actions", "Linux · Nginx", "Prometheus · Grafana", "Vercel"])]
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    cw, ch = (W - 16 - 20) / 3, (H - 16 - 10) / 2
    for i, (name, c, items) in enumerate(mods):
        x = 8 + (i % 3) * (cw + 10)
        y = 8 + (i // 3) * (ch + 10)
        b.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{cw:.0f}" height="{ch:.0f}" fill="{PANEL}" stroke="{LINE}"/>')
        b.append(brackets(x, y, cw, ch, c, 10, 2))
        b.append(t(x + 16, y + 26, name, 12, c, 800, extra='letter-spacing="2"'))
        b.append(f'<line x1="{x+16:.0f}" y1="{y+34:.0f}" x2="{x+cw-16:.0f}" y2="{y+34:.0f}" stroke="{c}" stroke-opacity=".3"/>')
        for k, it in enumerate(items):
            b.append(f'<rect x="{x+16:.0f}" y="{y+48+k*19:.0f}" width="5" height="5" fill="{c}"/>')
            b.append(t(x + 28, y + 54 + k * 19, it, 11.5, TEXT))
    save("arsenal.svg", svg(W, H, "".join(b), "Tech stack"))


# ─────────────────────────── FOOTER ───────────────────────────
def footer():
    W, H = 900, 110
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>', brackets(4, 4, W - 8, H - 8, MAG, 16, 2),
         t(30, 42, "> TRANSMISSION END", 15, MAG, 800, extra='letter-spacing="3"'),
         t(30, 70, "channel open for research collaborations, internships and security work", 12, CYAN),
         f'<rect x="572" y="59" width="8" height="14" fill="{CYAN}" class="blink"/>',
         t(W - 30, 42, "NINAD_OS // v3.0", 11, DIM, 400, "end"),
         t(W - 30, 70, "STAY CURIOUS. STAY SECURE.", 11, YEL, 700, "end", 'class="flick"')]
    save("footer.svg", svg(W, H, "".join(b), "Transmission end — open to collaboration"))


if __name__ == "__main__":
    hero()
    headers()
    for d in CARDS:
        card(d)
    research()
    dossier()
    achievements()
    arsenal()
    footer()
