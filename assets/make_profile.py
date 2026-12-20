"""Profile visuals: python assets/make_profile.py  (writes SVG files next to this script).

Dark cards, soft colour glows and looping SMIL animations (SMIL keeps running inside <img>,
which is how GitHub shows README images). No workflow needed: the files are static.
"""
import random
from pathlib import Path

OUT = Path(__file__).parent
SANS = "'Segoe UI', Inter, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Cascadia Code', Consolas, monospace"
C = dict(bg="#090D14", card="#0F1622", line="#1E2A3B", text="#E8EEF5", sub="#9AA8BA", faint="#5C6B80",
         teal="#2FD3B0", amber="#F4B740", coral="#FF6B57", blue="#5AA9FF")


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def t(x, y, s, size=14, color="text", weight=400, family=SANS, anchor="start", extra=""):
    col = C.get(color, color)
    return (f'<text x="{x}" y="{y}" fill="{col}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}" {extra}>{esc(s)}</text>')


def rise(delay: float, inner: str) -> str:
    """Fade and slide up once on load (SMIL, frozen at the end)."""
    return (f'<g opacity="0">{inner}'
            f'<animate attributeName="opacity" from="0" to="1" begin="{delay}s" dur=".7s" fill="freeze"/>'
            f'<animateTransform attributeName="transform" type="translate" from="0 12" to="0 0" begin="{delay}s" '
            f'dur=".7s" fill="freeze" calcMode="spline" keySplines=".2 .8 .2 1"/></g>')


def glows(w: int, h: int, spots) -> str:
    """Blurred colour spots drifting slowly forever."""
    out = '<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>'
    for i, (x, y, r, col, op) in enumerate(spots):
        dx, dy = (40, -25) if i % 2 else (-35, 30)
        out += (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{C[col]}" opacity="{op}" filter="url(#blur)">'
                f'<animateTransform attributeName="transform" type="translate" values="0 0;{dx} {dy};0 0" '
                f'dur="{18 + 5 * i}s" repeatCount="indefinite"/></circle>')
    return out


def grid(w: int, h: int, step: int = 32) -> str:
    return (f'<pattern id="grid" width="{step}" height="{step}" patternUnits="userSpaceOnUse">'
            f'<path d="M{step} 0H0V{step}" stroke="{C["line"]}" stroke-width=".6" opacity=".55"/></pattern>'
            f'<rect width="{w}" height="{h}" fill="url(#grid)"/>')


def frame(w: int, h: int, body: str, label: str, spots=(), with_grid=True) -> str:
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" '
            f'role="img" aria-label="{esc(label)}"><defs><clipPath id="round"><rect width="{w}" height="{h}" rx="18"/>'
            f'</clipPath></defs><g clip-path="url(#round)"><rect width="{w}" height="{h}" fill="{C["bg"]}"/>'
            f'{glows(w, h, spots)}{grid(w, h) if with_grid else ""}{body}</g>'
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="17.5" stroke="{C["line"]}"/></svg>\n')


def pulse_dot(x, y, col="teal", r=4) -> str:
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{C[col]}"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{C[col]}" stroke-width="1.5">'
            f'<animate attributeName="r" values="{r};{r * 3.2}" dur="2s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values=".9;0" dur="2s" repeatCount="indefinite"/></circle>')


def chip(x, y, label, col="teal", w=None) -> str:
    w = w or 26 + len(label) * 7.6
    return (f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="15" fill="{C["card"]}" stroke="{C["line"]}"/>'
            + pulse_dot(x + 16, y + 15, col, 3.5) + t(x + 28, y + 20, label, 11.5, "sub", 600, MONO, extra='letter-spacing="1.2"'))


def var_ticker(x0, y0, w, h) -> str:
    """Endless P&L tape against a 99 % VaR band; breaches in coral. Simulated, seeded."""
    rng = random.Random(11)
    n, step, vol, bars = 150, 6, 1.0, []
    for i in range(n):
        vol = 0.93 * vol + 0.07 * (2.3 if 60 < i < 85 else 0.85) + rng.gauss(0, .02)
        bars.append((rng.gauss(0, 1) * vol, vol))
    mid, k = y0 + h * 0.45, h / 9
    tape, var_pts = "", []
    for rep in range(2):
        for i, (pnl, v) in enumerate(bars):
            x = x0 + (rep * n + i) * step
            var = -2.33 * v
            hit = pnl < var
            y1 = mid - pnl * k
            col = C["coral"] if hit else (C["teal"] if pnl > 0 else C["blue"])
            tape += f'<rect x="{x:.1f}" y="{min(mid, y1):.1f}" width="3" height="{abs(y1 - mid) + .5:.1f}" rx="1" fill="{col}" opacity="{1 if hit else .55}"/>'
            if hit:
                tape += f'<circle cx="{x + 1.5:.1f}" cy="{y1:.1f}" r="3.5" fill="{C["coral"]}"><animate attributeName="r" values="3;5.5;3" dur="1.6s" repeatCount="indefinite"/></circle>'
            var_pts.append(f"{x + 1.5:.1f},{mid - var * k:.1f}")
    tape += f'<polyline points="{" ".join(var_pts)}" stroke="{C["amber"]}" stroke-width="1.6" fill="none" stroke-linejoin="round"/>'
    span = n * step
    body = (f'<clipPath id="tape"><rect x="{x0}" y="{y0}" width="{w}" height="{h}"/></clipPath>'
            f'<g clip-path="url(#tape)"><line x1="{x0}" y1="{mid}" x2="{x0 + w}" y2="{mid}" stroke="{C["line"]}"/>'
            f'<g>{tape}<animateTransform attributeName="transform" type="translate" from="0 0" to="-{span} 0" '
            f'dur="30s" repeatCount="indefinite"/></g></g>'
            f'<linearGradient id="fadeL"><stop offset="0" stop-color="{C["card"]}"/><stop offset="1" stop-color="{C["card"]}" stop-opacity="0"/></linearGradient>'
            f'<rect x="{x0}" y="{y0}" width="40" height="{h}" fill="url(#fadeL)"/>')
    body += t(x0, y0 - 14, "P&L QUOTIDIEN · VaR 99 %", 11, "faint", 600, MONO, extra='letter-spacing="1.5"')
    body += (f'<circle cx="{x0 + w - 52}" cy="{y0 - 18}" r="4" fill="{C["coral"]}"><animate attributeName="opacity" '
             f'values="1;.2;1" dur="1.2s" repeatCount="indefinite"/></circle>' + t(x0 + w, y0 - 14, "LIVE", 11, "coral", 700, MONO, "end"))
    body += t(x0, y0 + h + 22, "simulation · ambre = VaR 99 % · corail = dépassement", 11, "faint", 400, MONO)
    return body


def hero() -> str:
    b = chip(60, 52, "DATA SCIENTIST · RISQUE BANCAIRE", "teal", 300)
    b += rise(.1, t(60, 124, "Bonjour, je suis", 22, "sub", 400))
    b += rise(.25, t(58, 186, "Elmas Tresor Oulobo", 54, "text", 700, extra='letter-spacing="-1"'))
    b += (f'<linearGradient id="ul" x1="0" x2="1"><stop offset="0" stop-color="{C["teal"]}"/><stop offset="1" stop-color="{C["amber"]}"/></linearGradient>'
          f'<rect x="60" y="204" width="0" height="3" rx="1.5" fill="url(#ul)"><animate attributeName="width" from="0" to="520" begin=".5s" dur="1.2s" fill="freeze" calcMode="spline" keySplines=".2 .8 .2 1"/></rect>')
    b += rise(.6, t(60, 242, "Crédit · Marché · Conformité · Validation de modèles", 19, "text", 500))
    b += rise(.7, t(60, 270, "Des modèles de risque qu'une équipe de validation peut signer.", 15, "sub"))
    stats = [("307 511", "dossiers de crédit", "teal"), ("4 683", "jours de VaR testés", "amber"), ("68", "études publiées", "coral")]
    for i, (n, cap, col) in enumerate(stats):
        x = 60 + i * 172
        card = (f'<rect x="{x}" y="304" width="158" height="62" rx="12" fill="{C["card"]}" stroke="{C["line"]}"/>'
                f'<rect x="{x}" y="318" width="3" height="34" rx="1.5" fill="{C[col]}"/>'
                + t(x + 16, 334, n, 21, "text", 700) + t(x + 16, 354, cap, 11.5, "sub"))
        b += rise(.9 + i * .12, card)
    b += f'<rect x="680" y="70" width="470" height="290" rx="16" fill="{C["card"]}" opacity=".82" stroke="{C["line"]}"/>'
    b += var_ticker(704, 112, 422, 196)
    return frame(1200, 400, b, "Elmas Tresor Oulobo, Data Scientist risque bancaire",
                 [(180, 60, 170, "teal", .22), (1050, 330, 190, "amber", .16), (620, 420, 150, "coral", .12)])


def section(num: str, title: str, sub: str) -> str:
    b = t(40, 50, num, 13, "teal", 700, MONO, extra='letter-spacing="2"')
    b += t(84, 52, title, 24, "text", 700)
    b += t(84, 74, sub, 13, "sub")
    b += f'<path id="trk" d="M760 46H1160" stroke="{C["line"]}" stroke-width="2"/>'
    b += (f'<circle r="4" fill="{C["teal"]}"><animateMotion dur="4s" repeatCount="indefinite" path="M760 46H1160"/></circle>'
          f'<circle r="10" fill="{C["teal"]}" opacity=".25"><animateMotion dur="4s" repeatCount="indefinite" path="M760 46H1160"/></circle>')
    return frame(1200, 96, b, f"{num} {title}", [(1000, 40, 120, "teal", .14)], with_grid=False)


def project(code, title, desc, metric, cap, tags, col) -> str:
    w, h = 590, 250
    b = (f'<rect x="28" y="28" width="52" height="52" rx="12" fill="{C[col]}" fill-opacity=".12" stroke="{C[col]}" stroke-opacity=".45"/>'
         + t(54, 60, code[:3], 15, col, 700, MONO, "middle"))
    b += (f'<rect x="28" y="28" width="52" height="52" rx="12" fill="none" stroke="{C[col]}">'
          f'<animate attributeName="stroke-opacity" values=".8;0;.8" dur="3s" repeatCount="indefinite"/></rect>')
    b += t(96, 50, code, 21, "text", 700) + t(96, 72, f"elm-as/{code} · {title}", 12, "faint", 400, MONO)
    b += (f'<circle cx="548" cy="54" r="17" fill="{C["card"]}" stroke="{C["line"]}"/>'
          f'<path d="M542 60l12-12M545 48h9v9" stroke="{C["sub"]}" stroke-width="1.8" stroke-linecap="round"/>')
    for i, line in enumerate(desc):
        b += t(28, 116 + i * 21, line, 14, "sub")
    b += t(562, 190, metric, 34, col, 700, SANS, "end", 'letter-spacing="-.5"') + t(562, 212, cap, 11.5, "faint", 400, SANS, "end")
    x = 28
    for tag in tags:
        tw = 18 + len(tag) * 7.2
        b += (f'<rect x="{x}" y="196" width="{tw}" height="26" rx="7" fill="{C[col]}" fill-opacity=".08" stroke="{C[col]}" stroke-opacity=".35"/>'
              + t(x + tw / 2, 213, tag, 11.5, col, 600, MONO, "middle"))
        x += tw + 8
    b += (f'<linearGradient id="sweep" x1="0" x2="1"><stop offset="0" stop-color="{C[col]}" stop-opacity="0"/>'
          f'<stop offset=".5" stop-color="{C[col]}"/><stop offset="1" stop-color="{C[col]}" stop-opacity="0"/></linearGradient>'
          f'<rect x="-200" y="0" width="200" height="2" fill="url(#sweep)"><animate attributeName="x" from="-200" to="{w}" dur="5s" repeatCount="indefinite"/></rect>')
    return frame(w, h, b, f"{code}, {title}", [(60, 0, 110, col, .2), (560, 250, 120, col, .1)], with_grid=False)


DOMAINS = [("Banque, crédit et conformité", 12, "teal"), ("Marchés, ALM et macro", 10, "teal"),
           ("Industrie, énergie et matériaux", 10, "blue"), ("Client, commerce et société", 10, "blue"),
           ("Santé et capteurs", 7, "amber"), ("BI et data engineering", 7, "blue"),
           ("Environnement et mobilité", 5, "amber"), ("Assurance et actuariat", 4, "coral"),
           ("Data science sur entrepôts", 3, "amber")]


def hub() -> str:
    b = t(40, 56, "68", 56, "text", 700) + t(128, 40, "études publiées, un dépôt chacune", 16, "text", 600)
    b += t(128, 62, "tests pytest, notebook exécuté et protocole anti-fuite pour chacune", 13, "sub")
    b += chip(900, 26, "9 DOMAINES · 1 HUB", "amber", 230)
    x0, unit = 330, 58
    for i, (name, n, col) in enumerate(DOMAINS):
        y = 104 + i * 27
        d = .2 + i * .1
        b += t(40, y + 13, name, 13.5, "sub")
        b += f'<rect x="{x0}" y="{y}" width="{12 * unit}" height="16" rx="8" fill="{C["card"]}"/>'
        b += (f'<rect x="{x0}" y="{y}" width="0" height="16" rx="8" fill="{C[col]}" fill-opacity=".85">'
              f'<animate attributeName="width" from="0" to="{n * unit}" begin="{d}s" dur="1.1s" fill="freeze" calcMode="spline" keySplines=".2 .8 .2 1"/></rect>')
        b += t(x0 + 12 * unit + 22, y + 13, str(n), 14, "text", 700, MONO)
    b += (f'<linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
          f'<stop offset=".5" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
          f'<clipPath id="bars"><rect x="{x0}" y="100" width="{12 * unit}" height="250"/></clipPath>'
          f'<g clip-path="url(#bars)"><rect x="{x0 - 120}" y="100" width="120" height="250" fill="url(#shine)">'
          f'<animate attributeName="x" from="{x0 - 120}" to="{x0 + 12 * unit}" begin="2s" dur="3.5s" repeatCount="indefinite"/></rect></g>')
    return frame(1200, 360, b, "DataScience Hub : 68 études réparties en 9 domaines",
                 [(1100, 60, 160, "teal", .16), (200, 360, 160, "amber", .1)])


LATEST = [("OBSYN", "Santé", "85 → 52 %", "exactitude sur les vraies réponses", "coral"),
          ("CRVAN", "Assurance", "119 / 800", "assurés trouvés, gagnant 2000 : 121", "amber"),
          ("HHPWR", "Énergie", "−28 %", "d'erreur, prévision horaire J+1", "teal"),
          ("NWSPP", "Médias", "0,738", "AUC aléatoire = AUC futur", "blue"),
          ("EUSTX", "Data Eng.", "0,03 pt", "UE27 publiée vs refaite (27 pays)", "teal")]


def latest() -> str:
    b = t(40, 46, "NOUVEAU", 12, "coral", 700, MONO, extra='letter-spacing="2"') + t(124, 47, "Cinq études ajoutées en décembre 2026", 17, "text", 600)
    cw = 216
    for i, (code, dom, big, cap, col) in enumerate(LATEST):
        x = 40 + i * (cw + 10)
        tile = (f'<rect x="{x}" y="72" width="{cw}" height="150" rx="14" fill="{C["card"]}" stroke="{C["line"]}"/>'
                f'<rect x="{x}" y="72" width="{cw}" height="150" rx="14" fill="none" stroke="{C[col]}" stroke-opacity="0">'
                f'<animate attributeName="stroke-opacity" values="0;.9;0" dur="10s" begin="{i * 2}s" repeatCount="indefinite"/></rect>'
                + t(x + 18, 100, code, 14, "text", 700, MONO) + t(x + cw - 18, 100, dom, 11.5, col, 600, SANS, "end")
                + t(x + 18, 160, big, 30, col, 700, SANS, extra='letter-spacing="-.5"')
                + t(x + 18, 196, cap, 11, "sub"))
        b += rise(.2 + i * .15, tile)
    return frame(1200, 250, b, "Cinq nouvelles études : OBSYN, CRVAN, HHPWR, NWSPP, EUSTX", [(600, 0, 200, "coral", .1)])


def button(label: str, sub: str, col: str) -> str:
    b = (f'<rect x="1" y="1" width="268" height="54" rx="14" fill="{C["card"]}" stroke="{C[col]}" stroke-opacity=".5"/>'
         + pulse_dot(26, 28, col, 4) + t(44, 26, label, 14, "text", 700) + t(44, 43, sub, 11, "faint", 400, MONO)
         + f'<path d="M238 34l8-8M240 26h6v6" stroke="{C[col]}" stroke-width="1.8" stroke-linecap="round"/>')
    return (f'<svg width="270" height="56" viewBox="0 0 270 56" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" '
            f'aria-label="{esc(label)}"><rect width="270" height="56" rx="14" fill="{C["bg"]}"/>{b}</svg>\n')


PROJECTS = {
    "crdpd": ("CRDPD", "PD & IFRS 9", ["Scorecard WoE/IV face à LightGBM sur 307 511 dossiers", "Home Credit, puis moteur de staging IFRS 9 et ECL."],
              "×2,3", "défaut Stage 2 vs Stage 1", ["Scorecard", "LightGBM", "IFRS 9"], "teal"),
    "mrvar": ("MRVAR", "VaR & ES Bâle", ["Cinq moteurs de VaR et d'ES backtestés sur 22 ans", "de prix : Kupiec, Christoffersen, Acerbi."],
              "−10 %", "de capital, jamais en zone rouge", ["VaR", "ES", "Backtest"], "amber"),
    "bsste": ("BSSTE", "Stress test bancaire", ["Call Reports FDIC et 588 faillites : alerte précoce", "à 8 trimestres et choc de taux de +300 pb."],
              "0,86", "AUC hors-temps", ["FDIC", "Survie", "Stress"], "coral"),
    "amlgm": ("AMLGM", "LCB-FT sur graphe", ["5 M de virements : motifs de blanchiment et GraphSAGE", "face aux règles à seuil des banques."],
              "−88 %", "de fausses alertes", ["Graphe", "GraphSAGE", "LCB-FT"], "blue"),
    "lgdif": ("LGDIF", "LGD & recouvrement", ["LGD bimodale sur 5 627 prêts en défaut, validation", "hors-temps et stress-test des provisions."],
              "0,065", "MAE hors-temps", ["ZOIB", "LGD", "ECL"], "teal"),
    "lsfb": ("LSFB", "Langue des signes live", ["Reconnaissance en temps réel sur des signeurs jamais", "vus, avec une confiance calibrée."],
             "52 %", "top-1 sur 250 signes", ["PyTorch", "MediaPipe", "Live"], "amber"),
}

if __name__ == "__main__":
    files = {"hero.svg": hero(), "hub.svg": hub(), "latest.svg": latest(),
             "section-studies.svg": section("01", "Études de référence", "Risque de crédit, de marché et conformité"),
             "section-hub.svg": section("02", "Le DataScience Hub", "68 dépôts, chacun testé et reproductible"),
             "section-contact.svg": section("03", "Me contacter", "Ouvert aux postes risque, validation et data science"),
             "btn-portfolio.svg": button("Portfolio", "elmas.solutions", "teal"),
             "btn-linkedin.svg": button("LinkedIn", "in/elmas-dev", "blue"),
             "btn-email.svg": button("Email", "me contacter", "coral"),
             "btn-hub.svg": button("DataScience Hub", "68 études", "amber"),
             **{f"card-{k}.svg": project(*v) for k, v in PROJECTS.items()}}
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print("ok", len(files))
