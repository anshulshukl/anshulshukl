"""Generates the animated SVGs used in the profile README.

Run:  python tools/build_assets.py   (writes into ./assets)
Everything is pure SVG + SMIL so it animates inside GitHub's <img> sandbox.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

BG = "#0a0b14"
CYAN = "#22d3ee"
VIOLET = "#a855f7"
PINK = "#f472b6"
TEXT = "#eef2ff"
MUTED = "#8b93a7"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def fmt(x):
    return f"{x:.4f}".rstrip("0").rstrip(".")


def card(w, h, extra_defs=""):
    return f"""<defs>
    <linearGradient id="edge" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{VIOLET}"/>
    </linearGradient>
    <clipPath id="cardclip"><rect width="{w}" height="{h}" rx="18"/></clipPath>
    {extra_defs}
  </defs>
  <rect width="{w}" height="{h}" rx="18" fill="{BG}"/>"""


def border(w, h, opacity=0.35):
    return f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="18" fill="none" stroke="url(#edge)" stroke-opacity="{opacity}"/>'


# ---------------------------------------------------------------- header
def header():
    W, H = 840, 230
    phrases = ["Anshul Shukla.", "building websites.", "automating work.",
               "making AI UGC ads.", "running paid ads."]
    size = 44
    char_w = size * 0.555
    x0 = 222
    seg = 4.0
    dur = seg * len(phrases)
    clips, texts = [], []
    caret_vals, caret_keys = [str(x0 + 4)], [0.0]
    for i, p in enumerate(phrases):
        w = round(len(p) * char_w)
        a = i * seg / dur
        t_in = (i * seg + 0.9) / dur      # typed
        t_hold = (i * seg + 3.1) / dur    # start erasing
        t_out = (i * seg + 3.6) / dur     # erased
        vals = ["0", "0", str(w), str(w), "0", "0"]
        keys = [0, a, t_in, t_hold, t_out, 1]
        if i == 0:
            vals, keys = vals[1:], keys[1:]
        clips.append(
            f'<clipPath id="c{i}"><rect x="{x0}" y="60" width="0" height="80">'
            f'<animate attributeName="width" dur="{dur}s" repeatCount="indefinite" '
            f'values="{";".join(vals)}" keyTimes="{";".join(fmt(k) for k in keys)}"/></rect></clipPath>')
        texts.append(
            f'<text x="{x0}" y="118" textLength="{w-4}" fill="url(#shine)" clip-path="url(#c{i})">{p}</text>')
        for v, k in ((0, a), (w, t_in), (w, t_hold), (0, t_out)):
            caret_vals.append(str(x0 + 4 + v))
            caret_keys.append(k)
    caret_vals.append(str(x0 + 4))
    caret_keys.append(1.0)
    # drop duplicate key times (keep last) so keyTimes is strictly ascending
    pairs = []
    for v, k in zip(caret_vals, caret_keys):
        if pairs and abs(pairs[-1][1] - k) < 1e-9:
            pairs[-1] = (v, k)
        else:
            pairs.append((v, k))
    assert all(b[1] > a[1] for a, b in zip(pairs, pairs[1:]))
    caret = (f'<rect y="78" width="3" height="48" rx="1.5" fill="{CYAN}">'
             f'<animate attributeName="x" dur="{dur}s" repeatCount="indefinite" '
             f'values="{";".join(p[0] for p in pairs)}" keyTimes="{";".join(fmt(p[1]) for p in pairs)}"/>'
             f'<animate attributeName="opacity" dur="0.9s" repeatCount="indefinite" values="1;1;0;0" keyTimes="0;0.5;0.5;1"/></rect>')

    grid = "".join(
        f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{CYAN}" stroke-opacity="0.05"/>' for x in range(0, W, 40)
    ) + "".join(
        f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{CYAN}" stroke-opacity="0.05"/>' for y in range(0, H, 40)
    )
    stars = ""
    import random
    random.seed(7)
    for _ in range(28):
        sx, sy = random.randint(10, W - 10), random.randint(10, H - 10)
        d = round(random.uniform(2, 5), 1)
        b = round(random.uniform(0, 4), 1)
        stars += (f'<circle cx="{sx}" cy="{sy}" r="{random.choice([0.8,1,1.3])}" fill="{TEXT}">'
                  f'<animate attributeName="opacity" dur="{d}s" begin="{b}s" repeatCount="indefinite" values="0.1;0.9;0.1"/></circle>')

    defs = f"""<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="55"/></filter>
    <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0" gradientUnits="objectBoundingBox">
      <stop offset="0" stop-color="{CYAN}"/>
      <stop offset="0.5" stop-color="{VIOLET}"/>
      <stop offset="1" stop-color="{PINK}"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="-0.4 0;0.4 0;-0.4 0" dur="6s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="scan" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset="0.5" stop-color="{CYAN}" stop-opacity="0.12"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/>
    </linearGradient>
    {''.join(clips)}"""

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Hi, I'm Anshul Shukla. I build websites, automate work, make AI UGC ads and run paid ads.">
  {card(W, H, defs)}
  <g clip-path="url(#cardclip)">
    {grid}
    <circle cx="690" cy="40" r="140" fill="{VIOLET}" opacity="0.45" filter="url(#blur)">
      <animate attributeName="cx" dur="13s" repeatCount="indefinite" values="690;560;690" calcMode="spline" keySplines="0.4 0 0.6 1;0.4 0 0.6 1"/>
      <animate attributeName="cy" dur="9s" repeatCount="indefinite" values="40;120;40" calcMode="spline" keySplines="0.4 0 0.6 1;0.4 0 0.6 1"/>
    </circle>
    <circle cx="140" cy="230" r="120" fill="{CYAN}" opacity="0.30" filter="url(#blur)">
      <animate attributeName="cx" dur="16s" repeatCount="indefinite" values="140;300;140" calcMode="spline" keySplines="0.4 0 0.6 1;0.4 0 0.6 1"/>
    </circle>
    {stars}
    <rect x="0" y="-60" width="{W}" height="60" fill="url(#scan)">
      <animate attributeName="y" dur="5s" repeatCount="indefinite" values="-60;{H}"/>
    </rect>
  </g>
  {border(W, H)}
  <g transform="translate(640 26)">
    <rect width="174" height="28" rx="14" fill="{CYAN}" fill-opacity="0.08" stroke="{CYAN}" stroke-opacity="0.35"/>
    <circle cx="18" cy="14" r="4" fill="#4ade80"><animate attributeName="opacity" dur="1.6s" repeatCount="indefinite" values="1;0.3;1"/></circle>
    <circle cx="18" cy="14" r="4" fill="none" stroke="#4ade80"><animate attributeName="r" dur="1.6s" repeatCount="indefinite" values="4;10"/><animate attributeName="opacity" dur="1.6s" repeatCount="indefinite" values="0.8;0"/></circle>
    <text x="32" y="18.5" font-family="{MONO}" font-size="11.5" letter-spacing="0.6" fill="{TEXT}">open for projects</text>
  </g>
  <g font-family="{SANS}" font-size="{size}" font-weight="800">
    <text x="56" y="118" fill="{TEXT}">Hi, I'm</text>
    {''.join(texts)}
    {caret}
  </g>
  <text x="58" y="170" font-family="{MONO}" font-size="14" letter-spacing="2" fill="{MUTED}">WEBSITES  ·  AUTOMATIONS  ·  AI UGC ADS  ·  PAID ADS</text>
  <rect x="58" y="188" width="0" height="2" rx="1" fill="url(#edge)">
    <animate attributeName="width" dur="{dur}s" repeatCount="indefinite" values="0;440;440;0" keyTimes="0;0.15;0.9;1"/>
  </rect>
</svg>"""
    (OUT / "header.svg").write_text(svg, encoding="utf-8")


# ---------------------------------------------------------------- pipeline
def pipeline():
    W, H = 840, 200
    stages = [
        ("Website", "Sites that convert", "M-9 -7h18v14h-18z M-9 -3h18"),
        ("Automation", "AI agents &amp; workflows", "M0 -9l2.5 5.5 6 .5-4.5 4 1.5 6-5.5-3.2-5.5 3.2 1.5-6-4.5-4 6-.5z"),
        ("AI UGC Ads", "Creator-style videos", "M-8 -7h12v14h-12z M4 -3l6 -4v14l-6 -4z"),
        ("Paid Ads", "Meta campaigns", "M-9 7l6-7 4 4 8-10 M3 -6h6v6"),
    ]
    xs = [105, 315, 525, 735]
    cy = 78
    dur = 8.0
    path = f"M{xs[0]} {cy} C 210 {cy-55}, 210 {cy+55}, {xs[1]} {cy} S 420 {cy+55}, {xs[2]} {cy} S 630 {cy-55}, {xs[3]} {cy}"
    nodes = ""
    for i, ((title, sub, icon), x) in enumerate(zip(stages, xs)):
        hit = i / (len(xs) - 1) * 0.85
        k = [0, max(hit - 0.001, 0), hit, min(hit + 0.12, 0.999), 1]
        nodes += f"""
  <g>
    <circle cx="{x}" cy="{cy}" r="30" fill="none" stroke="url(#edge)" stroke-opacity="0.25" stroke-dasharray="4 6">
      <animateTransform attributeName="transform" type="rotate" from="0 {x} {cy}" to="{360 if i % 2 == 0 else -360} {x} {cy}" dur="18s" repeatCount="indefinite"/>
    </circle>
    <circle cx="{x}" cy="{cy}" r="22" fill="{BG}" stroke="{CYAN}" stroke-width="2">
      <animate attributeName="fill" dur="{dur}s" repeatCount="indefinite" values="{BG};{BG};#123a46;{BG};{BG}" keyTimes="{';'.join(fmt(v) for v in k)}"/>
      <animate attributeName="r" dur="{dur}s" repeatCount="indefinite" values="22;22;27;22;22" keyTimes="{';'.join(fmt(v) for v in k)}"/>
    </circle>
    <path d="{icon}" transform="translate({x} {cy})" fill="none" stroke="{TEXT}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
    <text x="{x}" y="34" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{VIOLET}">0{i+1}</text>
    <text x="{x}" y="138" text-anchor="middle" font-family="{SANS}" font-size="18" font-weight="700" fill="{TEXT}">{title}</text>
    <text x="{x}" y="162" text-anchor="middle" font-family="{SANS}" font-size="13" fill="{MUTED}">{sub}</text>
  </g>"""
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="What I do: Website, Automation, AI UGC Ads, Paid Ads.">
  {card(W, H, '<filter id="glow" x="-300%" y="-300%" width="700%" height="700%"><feGaussianBlur stdDeviation="4"/></filter>')}
  {border(W, H)}
  <path id="flow" d="{path}" fill="none" stroke="{CYAN}" stroke-opacity="0.18" stroke-width="2" stroke-dasharray="3 7" stroke-linecap="round"/>
  <path d="{path}" fill="none" stroke="url(#edge)" stroke-width="2.5" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1">
    <animate attributeName="stroke-dashoffset" dur="{dur}s" repeatCount="indefinite" values="1;0;0" keyTimes="0;0.85;1"/>
    <animate attributeName="opacity" dur="{dur}s" repeatCount="indefinite" values="1;1;0" keyTimes="0;0.92;1"/>
  </path>
  {nodes}
  <g>
    <circle r="10" fill="{CYAN}" filter="url(#glow)"/>
    <circle r="4" fill="#ffffff"/>
    <animateMotion dur="{dur}s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;0.85;1" calcMode="linear" path="{path}"/>
    <animate attributeName="opacity" dur="{dur}s" repeatCount="indefinite" values="1;1;0" keyTimes="0;0.9;1"/>
  </g>
  <text x="{W-24}" y="{H-14}" text-anchor="end" font-family="{MONO}" font-size="10.5" letter-spacing="1.5" fill="{MUTED}" opacity="0.7">CLICK → CUSTOMER</text>
</svg>"""
    (OUT / "pipeline.svg").write_text(svg, encoding="utf-8")


# ---------------------------------------------------------------- project cards
def project(slug, title, lines, chips, accent, delay):
    W, H = 410, 190
    chip_svg, cx = "", 24
    for c in chips:
        w = round(len(c) * 7.2 + 20)
        chip_svg += (f'<rect x="{cx}" y="146" width="{w}" height="24" rx="12" fill="{accent}" fill-opacity="0.1" stroke="{accent}" stroke-opacity="0.45"/>'
                     f'<text x="{cx + w/2}" y="162" text-anchor="middle" font-family="{MONO}" font-size="11.5" fill="{TEXT}">{c}</text>')
        cx += w + 8
    body = "".join(
        f'<text x="24" y="{86 + i*20}" font-family="{SANS}" font-size="13.5" fill="{MUTED}">{ln}</text>' for i, ln in enumerate(lines))
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{title}: {' '.join(lines)}">
  {card(W, H, f'<filter id="b" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>')}
  <g clip-path="url(#cardclip)">
    <circle cx="{W}" cy="0" r="90" fill="{accent}" opacity="0.28" filter="url(#b)">
      <animate attributeName="opacity" dur="5s" begin="{delay}s" repeatCount="indefinite" values="0.18;0.4;0.18"/>
    </circle>
  </g>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" fill="none" stroke="{accent}" stroke-opacity="0.18"/>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="17.5" fill="none" stroke="url(#edge)" stroke-width="2" pathLength="100" stroke-dasharray="22 78" stroke-linecap="round">
    <animate attributeName="stroke-dashoffset" dur="6s" begin="{delay}s" repeatCount="indefinite" values="0;-100"/>
  </rect>
  <text x="24" y="38" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{accent}">{slug}</text>
  <text x="24" y="62" font-family="{SANS}" font-size="21" font-weight="800" fill="{TEXT}">{title}</text>
  <text x="{W-24}" y="40" text-anchor="end" font-family="{SANS}" font-size="18" fill="{accent}">↗
    <animate attributeName="opacity" dur="2s" begin="{delay}s" repeatCount="indefinite" values="0.4;1;0.4"/>
  </text>
  {body}
  {chip_svg}
</svg>"""
    (OUT / f"project-{slug.lower()}.svg").write_text(svg, encoding="utf-8")


# ---------------------------------------------------------------- stack
def stack():
    W = 840
    rows = [
        ("AI", ["LangGraph", "LLM Agents", "YOLOv8", "Transformers", "Streamlit"]),
        ("BACKEND", ["Python", "FastAPI", "PostgreSQL", "Redis", "RabbitMQ", "Docker"]),
        ("GROWTH", ["Websites", "HTML / JS", "Meta Ads", "AI UGC Video"]),
    ]
    H = 60 + len(rows) * 52
    total = sum(len(r[1]) for r in rows)
    step = 0.7
    dur = round(total * step + 2, 1)
    out, n = "", 0
    for ri, (label, items) in enumerate(rows):
        y = 40 + ri * 52
        out += f'<text x="48" y="{y + 23}" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{VIOLET}">{label}</text>'
        x = 170
        for it in items:
            w = round(len(it) * 8.6 + 30)
            a = n * step / dur
            k = [0, a, a + 0.04, a + 0.16, 1] if n else [0, 0.04, 0.16, 1]
            fv = "0;0;0.18;0;0" if n else "0;0.18;0;0"
            sv = "0.3;0.3;1;0.3;0.3" if n else "0.3;1;0.3;0.3"
            kt = ";".join(fmt(v) for v in k)
            out += f"""<g>
    <rect x="{x}" y="{y}" width="{w}" height="34" rx="17" fill="{CYAN}" fill-opacity="0"><animate attributeName="fill-opacity" dur="{dur}s" repeatCount="indefinite" values="{fv}" keyTimes="{kt}"/></rect>
    <rect x="{x}" y="{y}" width="{w}" height="34" rx="17" fill="none" stroke="url(#edge)" stroke-width="1.3" stroke-opacity="0.3"><animate attributeName="stroke-opacity" dur="{dur}s" repeatCount="indefinite" values="{sv}" keyTimes="{kt}"/></rect>
    <text x="{x + w/2}" y="{y + 22}" text-anchor="middle" font-family="{SANS}" font-size="14.5" font-weight="600" fill="{TEXT}">{it}</text></g>"""
            x += w + 10
            n += 1
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Tools. {'. '.join(l + ': ' + ', '.join(i) for l, i in rows)}.">
  {card(W, H)}
  {border(W, H)}
  {out}
</svg>"""
    (OUT / "stack.svg").write_text(svg, encoding="utf-8")


# ---------------------------------------------------------------- footer
def footer():
    W, H = 840, 120
    msg = "Need a website, an automation or ads that sell?"
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{msg} Let's talk.">
  {card(W, H, f'<filter id="b" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="45"/></filter>')}
  <g clip-path="url(#cardclip)">
    <circle cx="0" cy="60" r="110" fill="{CYAN}" opacity="0.25" filter="url(#b)">
      <animate attributeName="cx" dur="10s" repeatCount="indefinite" values="0;{W};0"/>
    </circle>
  </g>
  {border(W, H)}
  <text x="{W/2}" y="54" text-anchor="middle" font-family="{SANS}" font-size="22" font-weight="700" fill="{TEXT}">{msg}</text>
  <text x="{W/2}" y="86" text-anchor="middle" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{CYAN}">LET'S TALK  →
    <animate attributeName="letter-spacing" dur="2.4s" repeatCount="indefinite" values="3;6;3"/>
  </text>
</svg>"""
    (OUT / "footer.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    header()
    pipeline()
    project("01", "AI Analyst Crew",
            ["Multi-agent research system on LangGraph: plans,",
             "searches the web in parallel, writes cited briefs",
             "and self-critiques with an LLM judge."],
            ["LangGraph", "FastAPI", "Streamlit"], CYAN, 0)
    project("02", "TicketPilot",
            ["E-commerce support agent for Indian retail",
             "(English + Hinglish) with code-enforced refund",
             "guardrails and tool calling."],
            ["Agents", "Pydantic", "FastAPI"], VIOLET, 1.5)
    project("03", "SeatRush",
            ["Flash-sale seat booking backend that never",
             "double-books: idempotent retries, outbox relay,",
             "and survives Redis outages."],
            ["Postgres", "Redis", "RabbitMQ"], PINK, 3)
    project("04", "Guardlens AI",
            ["Real-time camera feed analysis: ask questions",
             "about what's on screen in plain language using",
             "YOLOv8 and a vision-language model."],
            ["YOLOv8", "BLIP", "WebSockets"], "#4ade80", 4.5)
    stack()
    footer()
    print("wrote", sorted(p.name for p in OUT.iterdir()))
