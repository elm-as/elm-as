"""Profile visuals in an editorial, report-like style: python make_svgs.py <assets_dir>.

One accent colour, hairline rules, serif headings, no gradients, no glow, no animation.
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


def svg(w: int, h: int, t: dict, body: str, label: str) -> str:
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" '
            f'role="img" aria-label="{esc(label)}">\n<rect width="{w}" height="{h}" fill="{t["paper"]}"/>\n{body}\n</svg>\n')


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
        body += (f'<line x1="{x:.1f}" y1="{mid}" x2="{x:.1f}" y2="{y1:.1f}" '
                 f'stroke="{t["accent"] if hit else t["soft"]}" stroke-width="{1.6 if hit else 1.1}"/>')
        if hit:
            hits.append((x, y1))
        var_path.append(f"{x:.1f},{mid - var * scale:.1f}")
    body += f'<polyline points="{" ".join(var_path)}" stroke="{t["ink"]}" stroke-width="1.3" fill="none"/>'
    for x, y in hits:
        body += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{t["accent"]}"/>'
    ly = float(var_path[-1].split(",")[1])
    body += text(x0 + w, ly + 18, "VaR 99 %", t, 11.5, "ink", SANS, 600, "end")
    body += text(x0, y0 + h + 22, f"Exemple : P&L quotidien face à la VaR 99 %, {len(hits)} dépassements sur {n} jours", t, 11, "faint")
    return body


def hero(t: dict) -> str:
    b = f'<line x1="48" y1="40" x2="1152" y2="40" stroke="{t["ink"]}" stroke-width="2"/>'
    b += label(48, 64, "Data Science · Risque bancaire", t, "accent")
    b += label(1152, 64, "Abidjan · ouvert au remote", t, "faint", "end")
    b += text(46, 134, "Elmas Tresor Oulobo", t, 56, "ink", SERIF, 400, "start", 'letter-spacing="-1"')
    b += text(48, 176, "Des modèles de risque de crédit, de marché et de", t, 19, "sub", SERIF)
    b += text(48, 202, "conformité qu'une équipe de validation peut signer.", t, 19, "sub", SERIF)
    figs = [("307 511", "dossiers de crédit modélisés"), ("4 683", "jours de VaR hors-échantillon"), ("68", "études publiées")]
    for i, (n, cap) in enumerate(figs):
        x = 48 + i * 190
        b += f'<line x1="{x}" y1="236" x2="{x + 170}" y2="236" stroke="{t["rule"]}"/>'
        b += text(x, 268, n, t, 26, "ink", SERIF)
        b += text(x, 288, cap, t, 11.5, "faint")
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
    b = f'<line x1="0" y1="2" x2="380" y2="2" stroke="{t["ink"]}" stroke-width="2"/>'
    b += label(0, 28, eyebrow, t, "accent")
    b += text(0, 64, code, t, 28, "ink", SERIF)
    b += text(0, 86, title, t, 13.5, "sub")
    b += text(0, 150, big, t, 48, "ink", SERIF, 400, "start", 'letter-spacing="-1"')
    b += text(0, 172, cap, t, 12, "faint")
    for i, r in enumerate(rows):
        y = 210 + i * 24
        b += f'<line x1="0" y1="{y - 15}" x2="380" y2="{y - 15}" stroke="{t["rule"]}"/>'
        b += text(0, y, r, t, 12.5, "sub")
    b += text(380, 28, "Lire l'étude", t, 11.5, "ink", SANS, 600, "end")
    return svg(428, 312, t, f'<g transform="translate(24 22)">{b}</g>', f"{code}, {title}")


DOMAINS = [("Banque, crédit et conformité", 12), ("Marchés, ALM et macro", 10), ("Industrie, énergie et matériaux", 10),
           ("Client, commerce et société", 10), ("Santé et capteurs", 7), ("BI et data engineering", 7),
           ("Environnement et mobilité", 5), ("Assurance et actuariat", 4), ("Data science sur entrepôts", 3)]


def hub(t: dict) -> str:
    b = f'<line x1="48" y1="2" x2="1152" y2="2" stroke="{t["ink"]}" stroke-width="2"/>'
    b += label(48, 30, "DataScience Hub", t, "accent")
    b += text(48, 66, "68 études, un dépôt chacune, tests et notebook compris", t, 24, "ink", SERIF)
    x_bar, unit = 330, 52
    for i, (name, n) in enumerate(DOMAINS):
        y = 106 + i * 26
        bank = i < 2
        b += text(48, y + 4, name, t, 13, "ink" if bank else "sub")
        b += f'<rect x="{x_bar}" y="{y - 8}" width="{n * unit}" height="14" fill="{t["accent"] if bank else t["soft"]}"/>'
        b += text(x_bar + n * unit + 10, y + 4, str(n), t, 13, "ink", SANS, 600)
    b += text(48, 352, "En couleur : les domaines bancaires. Chaque étude a son protocole anti-fuite et se relance en une commande.", t, 11.5, "faint")
    return svg(1200, 370, t, b, "DataScience Hub : 68 études réparties en 9 domaines")


LATEST = [
    ("Santé", "OBSYN", "Obésité, 76 % de lignes inventées", ("toutes lignes", 85.3, "85,3 %"), ("lignes réelles", 52.4, "52,4 %"),
     "Le score publié note surtout", "des lignes générées par SMOTE."),
    ("Assurance", "CRVAN", "Concours CoIL 2000, rejoué", ("gagnant 2000", 121, "121"), ("LightGBM", 119, "119"),
     "Assurés trouvés sur 800 envois :", "l'écart reste dans le bruit."),
    ("Énergie", "HHPWR", "Prévision horaire d'un foyer", ("semaine passée", 0.577, "0,577"), ("LightGBM", 0.417, "0,417"),
     "Erreur en kWh par heure,", "−28 % à minuit pour J+1."),
    ("Médias", "NWSPP", "Popularité de 39 644 articles", ("aléatoire", 0.738, "0,738"), ("futur", 0.738, "0,738"),
     "AUC identique dans le temps, mais", "l'étiquette dépend de l'âge."),
    ("Data Eng.", "EUSTX", "Chômage Eurostat, DuckDB + dbt", ("publié", 6.2, "6,2 %"), ("reconstruit", 6.25, "6,25 %"),
     "UE27 refaite depuis les 27 pays :", "0,028 pt d'écart moyen."),
]


def latest(t: dict) -> str:
    b = f'<line x1="48" y1="2" x2="1152" y2="2" stroke="{t["ink"]}" stroke-width="2"/>'
    b += label(48, 30, "Dernières études · décembre 2026", t, "accent")
    b += label(1152, 30, "en couleur : le résultat de l'étude", t, "faint", "end")
    col = 1104 / 5
    for i, (dom, code, title, before, after, cap1, cap2) in enumerate(LATEST):
        x = 48 + i * col
        if i:
            b += f'<line x1="{x - 14}" y1="52" x2="{x - 14}" y2="262" stroke="{t["rule"]}"/>'
        b += label(x, 62, dom, t, "faint")
        b += text(x, 94, code, t, 26, "ink", SERIF)
        b += text(x, 116, title, t, 11.5, "sub")
        top = max(before[1], after[1])
        for j, (name, v, shown) in enumerate((before, after)):
            y = 144 + j * 34
            w = (col - 40) * v / top
            b += text(x, y, name, t, 10.5, "faint")
            b += f'<rect x="{x}" y="{y + 6}" width="{w:.1f}" height="9" fill="{t["accent"] if j else t["soft"]}"/>'
            b += text(x + col - 30, y, shown, t, 12, "ink" if j else "sub", SANS, 600 if j else 400, "end")
        b += text(x, 238, cap1, t, 11, "sub")
        b += text(x, 254, cap2, t, 11, "sub")
    return svg(1200, 280, t, b, "Cinq dernières études du DataScience Hub")


for name, t in THEMES.items():
    files = {f"hero-{name}.svg": hero(t), f"hub-{name}.svg": hub(t), f"latest-{name}.svg": latest(t), **{f"card-{k}-{name}.svg": card(t, k) for k in CARDS}}
    for fname, content in files.items():
        (OUT / fname).write_text(content, encoding="utf-8")
print("ok")
