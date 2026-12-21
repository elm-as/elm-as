"""Profile visuals as a market-data terminal: python assets/make_profile.py

Black screen, one amber ink, monospace. Studies are shown like quoted securities: a ticker tape,
quote panels, a sector heatmap of the hub and function keys for contact. Looping SMIL animations
(they keep running inside <img>, which is how GitHub shows README images).
"""
from pathlib import Path

OUT = Path(__file__).parent
MONO = "'JetBrains Mono', 'Cascadia Mono', Consolas, 'Courier New', monospace"
C = dict(bg="#0B0A08", panel="#121009", rule="#3A2F14", amber="#FFB000", dim="#9C7A2E", faint="#6B5520",
         paper="#F3E9D2")


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def t(x, y, s, size=16, color="amber", weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" fill="{C[color]}" font-family="{MONO}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}" {extra}>{esc(s)}</text>')


def screen(w: int, h: int, body: str, label: str) -> str:
    """Terminal screen with faint scanlines."""
    lines = ('<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">'
             '<rect width="4" height="1" fill="#000" opacity=".3"/></pattern>')
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" '
            f'role="img" aria-label="{esc(label)}"><defs>{lines}</defs><rect width="{w}" height="{h}" fill="{C["bg"]}"/>'
            f'{body}<rect width="{w}" height="{h}" fill="url(#scan)"/>'
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" stroke="{C["rule"]}" stroke-width="2"/></svg>\n')


def bar(y: int, w: int, left: str, right: str) -> str:
    """Amber title bar with dark text, as on a terminal panel header."""
    return (f'<rect x="0" y="{y}" width="{w}" height="32" fill="{C["amber"]}"/>'
            + t(16, y + 22, left, 16, "bg", 700) + t(w - 16, y + 22, right, 16, "bg", 700, "end"))


def cursor(x, y, h=22) -> str:
    return (f'<rect x="{x}" y="{y - h + 4}" width="{h * .5:.0f}" height="{h}" fill="{C["amber"]}">'
            f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/></rect>')


def flash(x, y, w, h, begin, period) -> str:
    """A row that lights up briefly, like a quote being updated."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{C["amber"]}" opacity="0">'
            f'<animate attributeName="opacity" values="0;.22;0;0" keyTimes="0;.06;.2;1" dur="{period}s" '
            f'begin="{begin}s" repeatCount="indefinite"/></rect>')


QUOTES = [("CRDPD", "Crédit", "PD Stage 2 / 1", "×2,3"), ("MRVAR", "Marché", "capital VaR", "−10 %"),
          ("BSSTE", "Banques", "AUC faillite", "0,86"), ("AMLGM", "LCB-FT", "fausses alertes", "−88 %"),
          ("LGDIF", "Crédit", "MAE LGD", "0,065"), ("PCCF", "Fraude", "AUC Kaggle", "0,953")]


def hero() -> str:
    w, h = 1200, 440
    b = bar(0, w, "ELMAS <GO>  PROFIL", "ABIDJAN · OUVERT AU REMOTE")
    keys = ["1 CRÉDIT", "2 MARCHÉ", "3 LCB-FT", "4 VALIDATION", "5 HUB"]
    x = 16
    for k in keys:
        kw = 20 + len(k) * 10
        b += f'<rect x="{x}" y="46" width="{kw}" height="30" fill="{C["panel"]}" stroke="{C["dim"]}"/>' + t(x + 10, 66, k, 15, "amber", 700)
        x += kw + 10
    b += t(40, 156, "ELMAS TRESOR", 54, "paper", 700, extra='letter-spacing="2"')
    b += t(40, 218, "OULOBO", 54, "paper", 700, extra='letter-spacing="2"') + cursor(276, 218, 46)
    b += t(40, 264, "Data scientist, risque bancaire.", 21, "amber")
    b += t(40, 296, "Des modèles qu'une équipe de", 19, "dim")
    b += t(40, 322, "validation peut signer.", 19, "dim")
    stats = [("DOSSIERS", "307 511"), ("JOURS VaR", "4 683"), ("ÉTUDES", "68")]
    for i, (k, v) in enumerate(stats):
        x = 40 + i * 175
        b += t(x, 368, k, 14, "faint", 700, extra='letter-spacing="1.5"') + t(x, 402, v, 30, "amber", 700)
    px, pw = 600, 570
    b += f'<rect x="{px}" y="100" width="{pw}" height="310" fill="{C["panel"]}" stroke="{C["rule"]}"/>'
    b += t(px + 16, 128, "ÉTUDE", 14, "faint", 700) + t(px + 120, 128, "SECTEUR", 14, "faint", 700)
    b += t(px + 250, 128, "INDICATEUR", 14, "faint", 700) + t(px + pw - 16, 128, "VALEUR", 14, "faint", 700, "end")
    b += f'<line x1="{px + 12}" y1="140" x2="{px + pw - 12}" y2="140" stroke="{C["rule"]}"/>'
    for i, (code, sector, what, val) in enumerate(QUOTES):
        y = 174 + i * 38
        b += flash(px + 4, y - 26, pw - 8, 36, i * 1.4, 8.4)
        b += t(px + 16, y, code, 18, "paper", 700) + t(px + 120, y, sector, 16, "dim")
        b += t(px + 250, y, what, 16, "dim") + t(px + pw - 16, y, val, 20, "amber", 700, "end")
    return screen(w, h, b, "Elmas Tresor Oulobo, data scientist risque bancaire")


TAPE = ["CRDPD ×2,3 PD", "MRVAR −10 % capital", "BSSTE 0,86 AUC", "AMLGM −88 % alertes", "LGDIF 0,065 MAE",
        "PCCF 0,953 AUC", "CRVAN 119/800", "HHPWR −28 % erreur", "NWSPP 0,738 AUC", "EUSTX 0,03 pt",
        "OBSYN 85→52 %", "HUB 68 études"]


def tape() -> str:
    w, h = 1200, 54
    item_w = 300
    row = ""
    for rep in range(2):
        for i, s in enumerate(TAPE):
            x = 20 + (rep * len(TAPE) + i) * item_w
            code, rest = s.split(" ", 1)
            row += (f'<rect x="{x}" y="20" width="9" height="9" fill="{C["amber"]}"/>' + t(x + 20, 33, code, 18, "paper", 700)
                    + t(x + 28 + len(code) * 11, 33, rest, 18, "amber"))
    span = len(TAPE) * item_w
    b = (f'<g>{row}<animateTransform attributeName="transform" type="translate" from="0 0" to="-{span} 0" '
         f'dur="48s" repeatCount="indefinite"/></g>')
    return screen(w, h, b, "Bandeau des études : " + " · ".join(TAPE))


SECTORS = [("BANQUE · CRÉDIT", "CCARP CRDPD LGDIF CBKEW PCCF CRDFX AMLGM BCCRI BNBOR BKMTL TLMKT ATMLO", True),
           ("MARCHÉS · MACRO", "MRVAR YCFMD DEPRN BSSTE PTFOS EQPRD INFMD RCPRB GCMDL FINSG", True),
           ("INDUSTRIE", "CBMX GTNOX ERGF ENAPL OCCDT CNCST SPCTC WNQLT NIDSZ HHPWR", False),
           ("CLIENT · SOCIÉTÉ", "CLVBG OSPIN SCLDO HTLBK APSAT HPAVM STDPF ADLTF GGVCF NWSPP", False),
           ("SANTÉ", "PNEUM CHDCF HREOP PKTLM HARSM ISML OBSYN", False),
           ("DATA ENG.", "NYTLC UKPPD WBDEV DVBKE CIGBR USGEQ EUSTX", False),
           ("ENVIRONNEMENT", "AQPMB AIRQL CVTYP BKSHR MTTRF", False),
           ("ASSURANCE", "MTPLP LRSCP AGCRS CRVAN", False),
           ("ENTREPÔTS", "CIFCT DVDMD WBLEX", False)]
LAYOUT = [(0, 0, 4), (4, 0, 4), (8, 0, 4), (12, 0, 4), (0, 1, 4), (4, 1, 4), (8, 1, 3), (11, 1, 2), (13, 1, 3)]


def heatmap() -> str:
    """Sector heatmap: one block per domain, one cell per study."""
    w, h = 1200, 455
    b = bar(0, w, "HUB <GO>  CARTE DES 68 ÉTUDES", "9 SECTEURS")
    cw, ch, ox, gap = 70.5, 56, 36, 4
    band_y = [82, 82 + 3 * ch + 44]
    k = 0
    for (name, codes, bank), (gx, band, cols) in zip(SECTORS, LAYOUT):
        x0, y0 = ox + gx * cw, band_y[band]
        b += t(x0 + 2, y0 - 10, name, 13, "dim", 700, extra='letter-spacing="1"')
        for j, code in enumerate(codes.split()):
            cx, cy = x0 + (j % cols) * cw, y0 + (j // cols) * ch
            fill, ink = (C["amber"], "bg") if bank else (C["panel"], "amber")
            b += f'<rect x="{cx:.1f}" y="{cy}" width="{cw - gap}" height="{ch - gap}" fill="{fill}" stroke="{C["rule"]}"/>'
            b += t(cx + (cw - gap) / 2, cy + 32, code, 15, ink, 700, "middle")
            b += (f'<rect x="{cx:.1f}" y="{cy}" width="{cw - gap}" height="{ch - gap}" fill="{C["paper"]}" opacity="0">'
                  f'<animate attributeName="opacity" values="0;.4;0;0" keyTimes="0;.02;.08;1" dur="17s" '
                  f'begin="{(k * 3.7) % 17:.1f}s" repeatCount="indefinite"/></rect>')
            k += 1
    b += t(36, h - 22, "■ plein : études bancaires (22)    □ chaque case est un dépôt testé, avec notebook", 15, "dim")
    return screen(w, h, b, "Carte des 68 études du DataScience Hub, par secteur")


CARDS = {
    "crdpd": ("CRDPD", "CRÉDIT", "PD, scorecard, IFRS 9", "×2,3", "défaut S2 / S1",
              [("DONNÉES", "307 511 dossiers"), ("MODÈLES", "scorecard, LightGBM"), ("SORTIE", "staging, ECL")]),
    "mrvar": ("MRVAR", "MARCHÉ", "VaR, ES, backtests Bâle", "−10 %", "de capital",
              [("DONNÉES", "4 683 jours testés"), ("MODÈLES", "5 moteurs VaR/ES"), ("TESTS", "Kupiec, Acerbi")]),
    "bsste": ("BSSTE", "BANQUES", "Stress test, faillites", "0,86", "AUC hors-temps",
              [("DONNÉES", "Call Reports FDIC"), ("CAS", "588 faillites"), ("CHOC", "taux +300 pb")]),
    "amlgm": ("AMLGM", "LCB-FT", "Blanchiment sur graphe", "−88 %", "fausses alertes",
              [("DONNÉES", "5 M de virements"), ("MODÈLES", "motifs, GraphSAGE"), ("FACE À", "règles à seuil")]),
    "lgdif": ("LGDIF", "CRÉDIT", "LGD et recouvrement", "0,065", "MAE hors-temps",
              [("DONNÉES", "5 627 défauts"), ("MODÈLE", "ZOIB bimodal"), ("STRESS", "ECL +77 %")]),
    "lsfb": ("LSFB", "TEMPS RÉEL", "Langue des signes live", "52 %", "top-1, 250 signes",
             [("TEST", "signeurs inédits"), ("MODÈLE", "PyTorch, MediaPipe"), ("SORTIE", "confiance calibrée")]),
}


def card(code, sector, title, value, cap, fields) -> str:
    w, h = 590, 310
    b = bar(0, w, f"{code} <ÉTUDE>", sector)
    b += t(22, 80, title, 23, "paper", 700)
    for i, (k, v) in enumerate(fields):
        y = 132 + i * 40
        b += t(22, y, k, 15, "faint", 700) + t(22, y + 22 - 22, "", 1)
        b += t(130, y, v, 18, "amber")
        b += f'<line x1="22" y1="{y + 14}" x2="366" y2="{y + 14}" stroke="{C["rule"]}" stroke-dasharray="2 5"/>'
    b += f'<rect x="384" y="100" width="186" height="150" fill="{C["panel"]}" stroke="{C["rule"]}"/>'
    b += t(477, 186, value, 46, "amber", 700, "middle") + t(477, 222, cap, 15, "dim", 400, "middle")
    b += flash(385, 101, 184, 148, 0, 6)
    repo = "lsfb-live" if code == "LSFB" else code
    b += t(22, 288, f"elm-as/{repo}", 16, "faint") + t(w - 22, 288, "OUVRIR >", 16, "amber", 700, "end")
    return screen(w, h, b, f"{code}, {title}")


LOG = [("OBSYN", "SANTÉ", "85 → 52 %", "exactitude, vraies réponses"),
       ("CRVAN", "ASSURANCE", "119 / 800", "assurés trouvés (2000 : 121)"),
       ("HHPWR", "ÉNERGIE", "−28 %", "erreur, prévision horaire"),
       ("NWSPP", "MÉDIAS", "0,738", "AUC aléatoire = futur"),
       ("EUSTX", "DATA ENG.", "0,03 pt", "UE27 publiée vs refaite")]


def latest() -> str:
    w, h = 1200, 300
    b = bar(0, w, "NEWS <GO>  NOUVELLES ÉTUDES", "DÉC. 2026")
    for i, (code, sec, val, what) in enumerate(LOG):
        y = 78 + i * 46
        b += flash(6, y - 30, w - 12, 44, 1 + i * 1.6, 8)
        b += t(24, y, f"{i + 1:02d}", 17, "faint") + t(80, y, code, 20, "paper", 700) + t(210, y, sec, 17, "dim")
        b += t(560, y, val, 22, "amber", 700, "end") + t(600, y, what, 18, "dim")
    return screen(w, h, b, "Cinq nouvelles études : OBSYN, CRVAN, HHPWR, NWSPP, EUSTX")


def key(num: str, label: str, sub: str, delay: float) -> str:
    w, h = 280, 70
    b = (f'<g><rect x="6" y="6" width="{w - 12}" height="{h - 16}" fill="{C["panel"]}" stroke="{C["amber"]}" stroke-width="1.5"/>'
         f'<rect x="14" y="14" width="44" height="38" fill="{C["amber"]}"/>' + t(36, 40, num, 18, "bg", 700, "middle")
         + t(72, 32, label, 18, "paper", 700) + t(72, 52, sub, 14, "dim")
         + f'<animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 4;0 0" keyTimes="0;.9;.94;1" '
           f'dur="6s" begin="{delay}s" repeatCount="indefinite"/></g>'
         f'<rect x="6" y="{h - 8}" width="{w - 12}" height="4" fill="{C["faint"]}"/>')
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" '
            f'aria-label="{esc(label)}"><rect width="{w}" height="{h}" fill="{C["bg"]}"/>{b}</svg>\n')


if __name__ == "__main__":
    files = {"hero.svg": hero(), "tape.svg": tape(), "hub.svg": heatmap(), "latest.svg": latest(),
             "key-portfolio.svg": key("F1", "PORTFOLIO", "elmas.solutions", 0),
             "key-linkedin.svg": key("F2", "LINKEDIN", "in/elmas-dev", 1.5),
             "key-email.svg": key("F3", "EMAIL", "me contacter", 3),
             "key-hub.svg": key("F4", "HUB", "68 études", 4.5),
             **{f"card-{k}.svg": card(*v) for k, v in CARDS.items()}}
    for p in OUT.glob("*.svg"):
        p.unlink()
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print("ok", len(files))
