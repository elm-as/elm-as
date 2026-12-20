"""Profile visuals in an editorial, report-like style: python make_svgs.py <assets_dir>.

One accent colour, hairline rules, serif headings. Motion is CSS only, plays once on load
(plus a slow pulse on the VaR breaches) and is switched off under prefers-reduced-motion.
"""
import random
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
SERIF = "Georgia, 'Times New Roman', serif"
SANS = "'Helvetica Neue', Helvetica, Arial, sans-serif"

THEMES = {
    "light": dict(paper="#FBF8F2", ink="#1C1B19", sub="#5E5A52", rule="#D9D2C5", faint="#8F887B", accent="#B4441F", soft="#C9C1B2"),
    "dark": dict(paper="#161513", ink="#EDE8DF", sub="#A8A196", rule="#3A3732", faint="#7D776D", accent="#E0714B", soft="#55504A"),
}


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


CSS = """
@keyframes up{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
@keyframes ticker{from{transform:translateY(46px)}to{transform:none}}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes rise{from{transform:scaleY(0)}to{transform:scaleY(1)}}
@keyframes draw{to{stroke-dashoffset:0}}
@keyframes pop{0%{opacity:0;transform:scale(0)}60%{opacity:1;transform:scale(1.8)}100%{opacity:1;transform:scale(1)}}
@keyframes pulse{0%,70%{opacity:0;transform:scale(1)}80%{opacity:.6}100%{opacity:0;transform:scale(3.2)}}
.up{animation:up .8s cubic-bezier(.2,.7,.2,1) both}
.tk{animation:ticker 1s cubic-bezier(.2,.8,.2,1) both}
.gx{transform-box:fill-box;transform-origin:left center;animation:grow 1.1s cubic-bezier(.2,.7,.2,1) both}
.gu,.gd{transform-box:fill-box;animation:rise .35s ease-out both}
.gu{transform-origin:center bottom}.gd{transform-origin:center top}
.dr{stroke-dasharray:1;stroke-dashoffset:1;animation:draw 2.6s cubic-bezier(.4,0,.2,1) both}
.pop{transform-box:fill-box;transform-origin:center;animation:pop .5s ease-out both}
.pl{transform-box:fill-box;transform-origin:center;opacity:0;animation:pulse 4s ease-out infinite}
@media (prefers-reduced-motion:reduce){*{animation:none!important;stroke-dashoffset:0!important}}
"""


def svg(w: int, h: int, t: dict, body: str, label: str) -> str:
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" '
            f'role="img" aria-label="{esc(label)}">\n<style>{CSS}</style>\n<rect width="{w}" height="{h}" fill="{t["paper"]}"/>\n{body}\n</svg>\n')


def g(cls: str, delay: float, inner: str) -> str:
    return f'<g class="{cls}" style="animation-delay:{delay:.2f}s">{inner}</g>'


def text(x, y, s, t, size=13, color="sub", family=SANS, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" fill="{t[color]}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" {extra}>{esc(s)}</text>')


def label(x, y, s, t, color="sub", anchor="start"):
    return text(x, y, s.upper(), t, 10.5, color, SANS, 600, anchor, 'letter-spacing="1.4"')


def backtest(t: dict, x0: int, y0: int, w: int, h: int) -> str:
    """Daily P&L ticks against a 99 % VaR line, exceedances in the accent colour (simulated, seeded)."""
    rng = random.Random(7)
    n, vol, pts, hits = 180, 1.0, [], []
    for i in range(n):
        vol = 0.94 * vol + 0.06 * (2.4 if 95 < i < 125 else 0.9) + rng.gauss(0, 0.02)
        pts.append((rng.gauss(0, 1) * vol, vol))
    scale, mid = h / 2 / 4.2, y0 + h * 0.42
    body = f'<line x1="{x0}" y1="{mid}" x2="{x0 + w}" y2="{mid}" stroke="{t["rule"]}"/>'
    var_path = []
    for i, (pnl, v) in enumerate(pts):
        x = x0 + i * w / (n - 1)
        var = -2.33 * v * 1.05
        hit = pnl < var
        y1 = mid - pnl * scale
        tick = (f'<line x1="{x:.1f}" y1="{mid}" x2="{x:.1f}" y2="{y1:.1f}" '
                f'stroke="{t["accent"] if hit else t["soft"]}" stroke-width="{1.6 if hit else 1.1}"/>')
        body += g("gu" if pnl > 0 else "gd", 0.6 + i * 0.012, tick)
        if hit:
            hits.append((x, y1))
        var_path.append(f"{x:.1f},{mid - var * scale:.1f}")
    body += (f'<polyline class="dr" pathLength="1" style="animation-delay:.5s" points="{" ".join(var_path)}" '
             f'stroke="{t["ink"]}" stroke-width="1.3" fill="none"/>')
    for x, y in hits:
        i = round((x - x0) / (w / (n - 1)))
        body += g("pop", 0.7 + i * 0.012, f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{t["accent"]}"/>')
        body += (f'<circle class="pl" style="animation-delay:{3.6 + i * 0.01:.2f}s" cx="{x:.1f}" cy="{y:.1f}" r="2.6" '
                 f'stroke="{t["accent"]}" fill="none"/>')
    ly = float(var_path[-1].split(",")[1])
    body += g("up", 3.0, text(x0 + w, ly + 18, "VaR 99 %", t, 11.5, "ink", SANS, 600, "end"))
    body += g("up", 3.2, text(x0, y0 + h + 22, f"Exemple : P&L quotidien face à la VaR 99 %, {len(hits)} dépassements sur {n} jours", t, 11, "faint"))
    return body


def hero(t: dict) -> str:
    b = g("gx", 0, f'<line x1="48" y1="40" x2="1152" y2="40" stroke="{t["ink"]}" stroke-width="2"/>')
    b += g("up", 0.2, label(48, 64, "Data Science · Risque bancaire", t, "accent"))
    b += g("up", 0.3, label(1152, 64, "Abidjan · ouvert au remote", t, "faint", "end"))
    b += '<clipPath id="nm"><rect x="0" y="84" width="700" height="66"/></clipPath><g clip-path="url(#nm)">'
    b += g("tk", 0.25, text(46, 134, "Elmas Tresor Oulobo", t, 56, "ink", SERIF, 400, "start", 'letter-spacing="-1"')) + "</g>"
    b += g("up", 0.6, text(48, 176, "Des modèles de risque de crédit, de marché et de", t, 19, "sub", SERIF))
    b += g("up", 0.7, text(48, 202, "conformité qu'une équipe de validation peut signer.", t, 19, "sub", SERIF))
    figs = [("307 511", "dossiers de crédit modélisés"), ("4 683", "jours de VaR hors-échantillon"), ("68", "études publiées")]
    for i, (n, cap) in enumerate(figs):
        x = 48 + i * 190
        b += g("gx", 0.9 + i * 0.15, f'<line x1="{x}" y1="236" x2="{x + 170}" y2="236" stroke="{t["rule"]}"/>')
        b += g("up", 1.1 + i * 0.15, text(x, 268, n, t, 26, "ink", SERIF) + text(x, 288, cap, t, 11.5, "faint"))
    b += backtest(t, 700, 92, 452, 180)
    return svg(1200, 320, t, b, "Elmas Tresor Oulobo, Data Scientist risque bancaire")


CARDS = {
    "crdpd": ("Étude 1 · Crédit", "CRDPD", "PD, scorecard et IFRS 9", "×2,3",
              "taux de défaut en Stage 2 par rapport au Stage 1",
              ["307 511 dossiers Home Credit", "Gini 0,52 scorecard, 0,56 LightGBM", "ECL à maturité : +12,5 %"]),
    "mrvar": ("Étude 2 · Marché", "MRVAR", "VaR, ES et backtesting Bâle", "−10 %",
              "de capital, sans jamais passer en zone rouge",
              ["22 ans de prix, 4 683 jours testés", "Kupiec, Christoffersen, Acerbi", "Cinq moteurs comparés"]),
    "bsste": ("Étude 3 · Supervision", "BSSTE", "Stress test et alerte de faillite", "0,86",
              "AUC hors-temps, horizon de 8 trimestres",
              ["Call Reports FDIC, 588 faillites", "+300 pb : 574 Md$ de pertes latentes", "SVB : Tier 1 ramené à −0,8 %"]),
}


def card(t: dict, key: str) -> str:
    eyebrow, code, title, big, cap, rows = CARDS[key]
    b = g("gx", 0, f'<line x1="0" y1="2" x2="380" y2="2" stroke="{t["ink"]}" stroke-width="2"/>')
    b += g("up", 0.2, label(0, 28, eyebrow, t, "accent") + text(380, 28, "Lire l'étude →", t, 11.5, "ink", SANS, 600, "end"))
    b += g("up", 0.35, text(0, 64, code, t, 28, "ink", SERIF) + text(0, 86, title, t, 13.5, "sub"))
    b += '<clipPath id="bg"><rect x="-4" y="104" width="400" height="58"/></clipPath><g clip-path="url(#bg)">'
    b += g("tk", 0.6, text(0, 150, big, t, 48, "accent", SERIF, 400, "start", 'letter-spacing="-1"')) + "</g>"
    b += g("up", 0.9, text(0, 172, cap, t, 12, "faint"))
    for i, r in enumerate(rows):
        y = 210 + i * 24
        b += g("gx", 1.0 + i * 0.15, f'<line x1="0" y1="{y - 15}" x2="380" y2="{y - 15}" stroke="{t["rule"]}"/>')
        b += g("up", 1.1 + i * 0.15, text(0, y, r, t, 12.5, "sub"))
    return svg(428, 312, t, f'<g transform="translate(24 22)">{b}</g>', f"{code}, {title}")


DOMAINS = [("Banque, crédit et conformité", 12), ("Marchés, ALM et macro", 10), ("Industrie, énergie et matériaux", 10),
           ("Client, commerce et société", 10), ("Santé et capteurs", 7), ("BI et data engineering", 7),
           ("Environnement et mobilité", 5), ("Assurance et actuariat", 4), ("Data science sur entrepôts", 3)]


def hub(t: dict) -> str:
    b = g("gx", 0, f'<line x1="48" y1="2" x2="1152" y2="2" stroke="{t["ink"]}" stroke-width="2"/>')
    b += g("up", 0.15, label(48, 30, "DataScience Hub", t, "accent"))
    b += g("up", 0.3, text(48, 66, "68 études, un dépôt chacune, tests et notebook compris", t, 24, "ink", SERIF))
    x_bar, unit = 330, 52
    for i, (name, n) in enumerate(DOMAINS):
        y = 106 + i * 26
        bank = i < 2
        d = 0.5 + i * 0.12
        b += g("up", d, text(48, y + 4, name, t, 13, "ink" if bank else "sub"))
        b += g("gx", d + 0.1, f'<rect x="{x_bar}" y="{y - 8}" width="{n * unit}" height="14" fill="{t["accent"] if bank else t["soft"]}"/>')
        b += g("up", d + 0.9, text(x_bar + n * unit + 10, y + 4, str(n), t, 13, "ink", SANS, 600))
    b += g("up", 2.2, text(48, 352, "En couleur : les domaines bancaires. Chaque étude a son protocole anti-fuite et se relance en une commande.", t, 11.5, "faint"))
    return svg(1200, 370, t, b, "DataScience Hub : 68 études réparties en 9 domaines")


LATEST = [
    ("OBSYN", "Santé", "85 → 52 %", ["Exactitude sur les seules", "réponses réelles du sondage."]),
    ("CRVAN", "Assurance", "119 / 800", ["Assurés trouvés, au niveau", "du gagnant de 2000 (121)."]),
    ("HHPWR", "Énergie", "−28 %", ["D'erreur sur la prévision", "horaire d'un foyer à J+1."]),
    ("NWSPP", "Médias", "0,738", ["AUC identique en test", "aléatoire et dans le futur."]),
    ("EUSTX", "Data Eng.", "0,03 pt", ["Écart entre l'UE27 publiée", "et celle refaite des 27 pays."]),
]


def latest(t: dict) -> str:
    b = g("up", 0, label(48, 22, "Cinq nouvelles études", t, "faint"))
    col = 1104 / 5
    for i, (code, dom, big, lines) in enumerate(LATEST):
        x, d = 48 + i * col, 0.2 + i * 0.18
        b += g("gx", d, f'<line x1="{x}" y1="44" x2="{x + col - 28}" y2="44" stroke="{t["ink"]}" stroke-width="1.5"/>')
        b += g("up", d + 0.15, text(x, 72, code, t, 13, "ink", SANS, 600, "start", 'letter-spacing="1.2"')
               + text(x + col - 28, 72, dom, t, 12, "faint", SERIF, 400, "end", 'font-style="italic"'))
        b += f'<clipPath id="c{i}"><rect x="{x - 4}" y="84" width="{col}" height="52"/></clipPath><g clip-path="url(#c{i})">'
        b += g("tk", d + 0.35, text(x - 1, 124, big, t, 36, "accent" if i == 0 else "ink", SERIF, 400, "start", 'letter-spacing="-0.5"')) + "</g>"
        b += g("up", d + 0.6, "".join(text(x, 156 + k * 18, line, t, 12.5, "sub", SERIF) for k, line in enumerate(lines)))
    return svg(1200, 200, t, b, "Cinq nouvelles études du DataScience Hub")


for name, t in THEMES.items():
    files = {f"hero-{name}.svg": hero(t), f"hub-{name}.svg": hub(t), f"latest-{name}.svg": latest(t), **{f"card-{k}-{name}.svg": card(t, k) for k in CARDS}}
    for fname, content in files.items():
        (OUT / fname).write_text(content, encoding="utf-8")
print("ok")
