"""Generate the profile SVG set (dark + light): python make_svgs.py <assets_dir>."""
import math
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
SERIF = "Georgia, 'Times New Roman', serif"
SANS = "'Segoe UI', -apple-system, 'Helvetica Neue', Arial, sans-serif"
MONO = "'SF Mono', 'Cascadia Code', Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": dict(bg1="#0A0E16", bg2="#0F1726", card="#111A2B", line="#1F2A3D", text="#F1F5F9", sub="#94A3B8",
                 faint="#64748B", accent="#38BDF8", green="#10B981", amber="#F59E0B", rose="#F43F5E", grid="#E2E8F0",
                 grid_op="0.06", chip="#142033"),
    "light": dict(bg1="#FFFFFF", bg2="#F4F7FB", card="#FFFFFF", line="#E2E8F0", text="#0B1220", sub="#475569",
                  faint="#94A3B8", accent="#0369A1", green="#047857", amber="#B45309", rose="#BE123C", grid="#0F172A",
                  grid_op="0.05", chip="#F1F5F9"),
}


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def frame(w: int, h: int, t: dict, body: str, label: str, extra_defs: str = "", style: str = "") -> str:
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(label)}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="{w}" y2="{h}" gradientUnits="userSpaceOnUse"><stop stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/></linearGradient>
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" stroke="{t['grid']}" stroke-opacity="{t['grid_op']}"/></pattern>
{extra_defs}
<style>{style}</style>
</defs>
<rect width="{w}" height="{h}" rx="14" fill="url(#bg)"/>
<rect width="{w}" height="{h}" rx="14" fill="url(#grid)"/>
<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="13.25" stroke="{t['line']}" stroke-width="1.5"/>
{body}
</svg>
"""


# ---------------------------------------------------------------- hero
def loss_curve(x0: float, y0: float, w: float, h: float) -> tuple[str, float]:
    """Skewed loss density (lognormal-like) as a path; returns path and x of the 99% quantile."""
    pts, xs = [], [0.004 + i / 200 * 0.996 for i in range(201)]
    mu, sd = math.log(0.18), 0.6
    dens = [math.exp(-((math.log(x) - mu) ** 2) / (2 * sd * sd)) / x for x in xs]
    peak = max(dens)
    for x, d in zip(xs, dens):
        pts.append(f"{x0 + x * w:.1f},{y0 + h - d / peak * h:.1f}")
    cum, total, var_x = 0, sum(dens), xs[-1]
    for x, d in zip(xs, dens):
        cum += d
        if cum / total >= 0.99:
            var_x = x
            break
    return "M" + " L".join(pts), x0 + var_x * w


def hero(t: dict) -> str:
    path, var_x = loss_curve(760, 70, 380, 150)
    area = path + f" L1140,220 L760,220 Z"
    tail = f'<clipPath id="tail"><rect x="{var_x:.1f}" y="60" width="{1140 - var_x:.1f}" height="170"/></clipPath>'
    defs = f"""<linearGradient id="area" x1="0" y1="70" x2="0" y2="220" gradientUnits="userSpaceOnUse"><stop stop-color="{t['accent']}" stop-opacity=".28"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></linearGradient>{tail}"""
    style = f""".draw{{stroke-dasharray:2400;stroke-dashoffset:2400;animation:draw 2.6s ease-out forwards}}
.var{{animation:fade 1s 2.2s both}} .blink{{animation:blink 2.4s ease-in-out infinite}}
.tick{{animation:fade .8s both}}
@keyframes draw{{to{{stroke-dashoffset:0}}}} @keyframes fade{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes blink{{0%,100%{{opacity:1}}50%{{opacity:.3}}}}"""
    chips = [("PD · LGD · ECL IFRS 9", t["accent"]), ("VaR / ES · BÂLE · STRESS", t["green"]), ("LCB-FT · FRAUDE", t["amber"])]
    chip_svg, x = "", 56
    for label, c in chips:
        w = 40 + len(label) * 7.4
        chip_svg += f'<rect x="{x}" y="196" width="{w:.0f}" height="30" rx="15" fill="{t["chip"]}" stroke="{c}" stroke-opacity=".55"/><circle cx="{x + 15}" cy="211" r="3.5" fill="{c}"/><text x="{x + 26}" y="215.5" fill="{t["text"]}" font-family="{MONO}" font-size="11.5" letter-spacing=".6">{esc(label)}</text>'
        x += w + 10
    body = f"""
<circle cx="62" cy="52" r="4.5" fill="{t['green']}" class="blink"/>
<text x="76" y="56.5" fill="{t['sub']}" font-family="{MONO}" font-size="12" letter-spacing="2">ELMASCORE · ABIDJAN, CÔTE D'IVOIRE · OUVERT AU REMOTE</text>
<text x="54" y="122" fill="{t['text']}" font-family="{SERIF}" font-size="54" letter-spacing="-1">Elmas Tresor Oulobo</text>
<text x="56" y="160" fill="{t['sub']}" font-family="{SANS}" font-size="19">Data Scientist <tspan fill="{t['accent']}" font-weight="600">risque bancaire</tspan>, des modèles qu'un validateur peut signer.</text>
{chip_svg}
<g>
<line x1="760" y1="220" x2="1140" y2="220" stroke="{t['faint']}" stroke-opacity=".6"/>
<path d="{area}" fill="url(#area)" class="var"/>
<path d="{area}" fill="{t['rose']}" fill-opacity=".35" clip-path="url(#tail)" class="var"/>
<path d="{path}" stroke="{t['accent']}" stroke-width="2.2" class="draw"/>
<g class="var"><line x1="{var_x:.1f}" y1="78" x2="{var_x:.1f}" y2="220" stroke="{t['rose']}" stroke-width="1.5" stroke-dasharray="4 4"/>
<text x="{var_x + 8:.1f}" y="92" fill="{t['rose']}" font-family="{MONO}" font-size="12" font-weight="600">VaR 99 %</text>
<text x="{var_x + 8:.1f}" y="108" fill="{t['sub']}" font-family="{MONO}" font-size="10.5">backtest Kupiec ✓</text></g>
<text x="760" y="240" fill="{t['faint']}" font-family="{MONO}" font-size="10.5" letter-spacing="1">DISTRIBUTION DES PERTES · HORS-ÉCHANTILLON</text>
</g>"""
    return frame(1200, 270, t, body, "Elmas Tresor Oulobo, Data Scientist risque bancaire", defs, style)


# ---------------------------------------------------------------- flagship cards
CARDS = {
    "crdpd": ("01 · RISQUE DE CRÉDIT", "CRDPD", "PD, scorecard et IFRS 9", "×2,3",
              "défaut en Stage 2 vs Stage 1", ["307 511 dossiers Home Credit", "Gini 0,52 scorecard · 0,56 LightGBM", "ECL à maturité +12,5 %"], "accent"),
    "mrvar": ("02 · RISQUE DE MARCHÉ", "MRVAR", "VaR / ES et backtesting Bâle", "−10 %",
              "de capital, sans zone rouge", ["22 ans · 4 683 jours hors-échantillon", "5 moteurs VaR 99 % / ES 97,5 %", "Kupiec, Christoffersen, Acerbi"], "green"),
    "bsste": ("03 · STRESS TEST", "BSSTE", "Alerte précoce de faillite", "0,86",
              "AUC hors-temps à 8 trimestres", ["Call Reports FDIC · 588 faillites", "+300 pb : 574 Md$ de pertes latentes", "SVB : Tier 1 à −0,8 %"], "amber"),
}


def card(t: dict, key: str) -> str:
    eyebrow, code, title, big, big_sub, bullets, ckey = CARDS[key]
    c = t[ckey]
    rows = "".join(f'<circle cx="34" cy="{196 + i * 24}" r="2.5" fill="{c}"/><text x="46" y="{200 + i * 24}" fill="{t["sub"]}" font-family="{SANS}" font-size="13">{esc(b)}</text>'
                   for i, b in enumerate(bullets))
    body = f"""
<rect x="1.5" y="18" width="4" height="254" rx="2" fill="{c}"/>
<text x="28" y="40" fill="{c}" font-family="{MONO}" font-size="11.5" letter-spacing="1.8" font-weight="600">{esc(eyebrow)}</text>
<text x="28" y="76" fill="{t['text']}" font-family="{SERIF}" font-size="30">{code}</text>
<text x="28" y="100" fill="{t['sub']}" font-family="{SANS}" font-size="14">{esc(title)}</text>
<text x="28" y="152" fill="{t['text']}" font-family="{MONO}" font-size="38" font-weight="700" letter-spacing="-1">{esc(big)}</text>
<text x="28" y="172" fill="{t['faint']}" font-family="{SANS}" font-size="12.5">{esc(big_sub)}</text>
<line x1="28" y1="182" x2="362" y2="182" stroke="{t['line']}"/>
{rows}
<text x="362" y="40" text-anchor="end" fill="{t['faint']}" font-family="{MONO}" font-size="11">voir le dépôt →</text>"""
    return frame(390, 290, t, body, f"{code}: {title}")


# ---------------------------------------------------------------- hub map
DOMAINS = [("Banque, crédit & conformité", 12), ("Marchés, ALM & macro", 10), ("Industrie & énergie", 9),
           ("Client & société", 9), ("Santé & capteurs", 6), ("Data engineering", 6), ("Environnement & mobilité", 5),
           ("Assurance & actuariat", 3), ("Data science sur entrepôts", 3)]


def hub(t: dict) -> str:
    colors = [t["accent"], "#8B5CF6", t["green"], t["amber"], t["rose"], "#64748B", "#06B6D4", "#F97316", "#14B8A6"]
    total = sum(n for _, n in DOMAINS)
    x, bar = 40.0, ""
    for (name, n), c in zip(DOMAINS, colors):
        w = n / total * 1120
        bar += f'<rect x="{x:.1f}" y="118" width="{w - 3:.1f}" height="14" rx="3" fill="{c}"/>'
        x += w
    legend = ""
    for i, ((name, n), c) in enumerate(zip(DOMAINS, colors)):
        col, row = i % 3, i // 3
        lx, ly = 40 + col * 380, 172 + row * 30
        legend += f'<rect x="{lx}" y="{ly - 10}" width="10" height="10" rx="2" fill="{c}"/><text x="{lx + 18}" y="{ly}" fill="{t["sub"]}" font-family="{SANS}" font-size="13.5">{esc(name)}</text><text x="{lx + 340}" y="{ly}" text-anchor="end" fill="{t["text"]}" font-family="{MONO}" font-size="13" font-weight="600">{n}</text>'
    stats = [("63", "systèmes publiés"), ("9", "domaines"), ("1", "commande pour tout relancer"), ("0", "fuite de données tolérée")]
    st = "".join(f'<text x="{40 + i * 200}" y="78" fill="{t["text"]}" font-family="{MONO}" font-size="30" font-weight="700">{a}</text><text x="{40 + i * 200}" y="98" fill="{t["faint"]}" font-family="{SANS}" font-size="12.5">{b}</text>'
                 for i, (a, b) in enumerate(stats))
    body = f"""
<text x="40" y="38" fill="{t['accent']}" font-family="{MONO}" font-size="11.5" letter-spacing="2" font-weight="600">DATASCIENCE HUB · UN DÉPÔT PAR ÉTUDE, TESTS ET NOTEBOOK INCLUS</text>
{st}
{bar}
{legend}"""
    return frame(1200, 270, t, body, "DataScience Hub: 63 systèmes en 9 domaines")


# ---------------------------------------------------------------- method
STEPS = [("01", "Auditer", "doublons, codes manquants, colonnes qui trahissent la cible"),
         ("02", "Valider hors-temps", "groupes, années, personnes : le test ressemble à l'usage"),
         ("03", "Challenger", "modèle lisible face au modèle performant, écart chiffré"),
         ("04", "Écrire les limites", "ce que le modèle ne sait pas faire, en clair")]


def method(t: dict) -> str:
    body, w = "", 270
    for i, (n, title, desc) in enumerate(STEPS):
        x = 40 + i * (w + 12)
        words, lines, cur = desc.split(), [], ""
        for word in words:
            if len(cur) + len(word) > 34:
                lines.append(cur.strip()); cur = ""
            cur += word + " "
        lines.append(cur.strip())
        txt = "".join(f'<text x="{x + 20}" y="{112 + j * 18}" fill="{t["sub"]}" font-family="{SANS}" font-size="13">{esc(l)}</text>' for j, l in enumerate(lines))
        body += f'<rect x="{x}" y="30" width="{w}" height="140" rx="10" fill="{t["card"]}" stroke="{t["line"]}"/>' \
                f'<text x="{x + 20}" y="62" fill="{t["accent"]}" font-family="{MONO}" font-size="13" font-weight="700">{n}</text>' \
                f'<text x="{x + 20}" y="88" fill="{t["text"]}" font-family="{SERIF}" font-size="21">{esc(title)}</text>{txt}'
        if i < 3:
            body += f'<path d="M{x + w + 2} 100 l8 0" stroke="{t["faint"]}" stroke-width="1.5"/>'
    return frame(1200, 200, t, body, "Méthode : auditer, valider hors-temps, challenger, écrire les limites")


def footer(t: dict) -> str:
    body = f"""<text x="600" y="52" text-anchor="middle" fill="{t['text']}" font-family="{SERIF}" font-size="22" font-style="italic">From Data to Systems</text>
<text x="600" y="78" text-anchor="middle" fill="{t['faint']}" font-family="{MONO}" font-size="11" letter-spacing="2">ELMASCORE · ELMAS.SOLUTIONS</text>"""
    return frame(1200, 110, t, body, "From Data to Systems")


for name, t in THEMES.items():
    files = {f"hero-{name}.svg": hero(t), f"hub-{name}.svg": hub(t), f"method-{name}.svg": method(t),
             f"footer-{name}.svg": footer(t), **{f"card-{k}-{name}.svg": card(t, k) for k in CARDS}}
    for fname, svg in files.items():
        (OUT / fname).write_text(svg, encoding="utf-8")
print("ok")
