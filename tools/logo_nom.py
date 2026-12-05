# -*- coding: utf-8 -*-
"""Nom du logo : « MAISON RÉNOVATION BTP » en tracés vectoriels (police Archivo, extra-gras).

Le pictogramme (maison, rouleau, arc du « D ») et la ligne « Couverture - Ravalement » restent ceux du logo d'origine.
- stacked    : « MAISON RÉNOVATION » noir + « BTP » taupe, sur la ligne de l'ancien nom
- horizontal : deux lignes à droite du pictogramme, « MAISON » puis « RÉNOVATION BTP »
Usage : python3 tools/logo_nom.py   (met à jour site/logo_parts.json)
"""
import io, json, os
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = os.path.join(ROOT, "site", "logo_parts.json")

f = TTFont(os.path.join(ROOT, "site", "fonts", "archivo.woff2")); f.flavor = None
f = instancer.instantiateVariableFont(f, {"wght": 900, "wdth": 100})
b = io.BytesIO(); f.save(b)
FONT = hb.Font(hb.Face(b.getvalue()))
GS, ORDER, CAP = f.getGlyphSet(), f.getGlyphOrder(), f["OS/2"].sCapHeight


def shape(text):
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(FONT, buf, {"kern": True, "liga": False})
    return list(zip(buf.glyph_infos, buf.glyph_positions))


def width(runs):
    """Largeur visible (origine -> bord droit du dernier glyphe), en unités de police."""
    allg = [g for r in runs for g in r]
    bp = BoundsPen(GS); GS[ORDER[allg[-1][0].codepoint]].draw(bp)
    return sum(p.x_advance for _, p in allg) - allg[-1][1].x_advance + bp.bounds[2]


def draw(runs, x0, base, s):
    out, x = [], 0.0
    for run in runs:
        pen = SVGPathPen(GS)
        for info, pos in run:
            GS[ORDER[info.codepoint]].draw(TransformPen(pen, (s, 0, 0, -s, x0 + (x + pos.x_offset) * s, base - pos.y_offset * s)))
            x += pos.x_advance
        out.append(pen.getCommands())
    return out


def rnd(d):
    import re
    return re.sub(r"-?\d+\.\d+", lambda m: "%.1f" % float(m.group()), d)


P = json.load(open(PARTS, encoding="utf-8"))
for k in ("artisan", "druart"):
    P.pop(k, None)

# Logo empilé : même largeur que l'ancien nom (x 63 -> 1126), centré verticalement dans son ancienne boîte (825 -> 923)
runs = [shape("MAISON RÉNOVATION "), shape("BTP")]
s = (1126 - 63) / width(runs)
cap = CAP * s
base = (825 + 923) / 2 + cap / 2
a, bb = draw(runs, 63, base, s)
P["nom_a"] = {"color": "dark", "d": rnd(a)}
P["nom_b"] = {"color": "taupe", "d": rnd(bb)}
P["_nom_box"] = [63, round(base - cap, 1), 1126, round(base, 1)]

# Logo horizontal (en-tête) : deux lignes à droite du pictogramme (y 338 -> 801)
CAPH, GAP, X0 = 170.0, 62.0, 1113 + 75
s2 = CAPH / CAP
top = (338 + 801) / 2 - (2 * CAPH + GAP) / 2
b1, b2 = top + CAPH, top + 2 * CAPH + GAP
l1 = draw([shape("MAISON")], X0, b1, s2)[0]
l2a, l2b = draw([shape("RÉNOVATION "), shape("BTP")], X0, b2, s2)
P["h_l1"] = {"color": "dark", "d": rnd(l1)}
P["h_l2a"] = {"color": "dark", "d": rnd(l2a)}
P["h_l2b"] = {"color": "taupe", "d": rnd(l2b)}
P["_h_right"] = round(X0 + width([shape("RÉNOVATION "), shape("BTP")]) * s2, 1)
json.dump(P, open(PARTS, "w", encoding="utf-8"), ensure_ascii=False)
print("empilé : capitales", round(cap, 1), "boîte", P["_nom_box"], "| horizontal : bord droit", P["_h_right"])
