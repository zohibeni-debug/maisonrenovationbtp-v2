# -*- coding: utf-8 -*-
"""Photos de banque d'images (Unsplash, licence libre d'usage commercial, sans attribution obligatoire).

Servies depuis le CDN d'Unsplash (images.unsplash.com), recadrées et compressées à la volée.
À remplacer par des photos de chantiers du client dès qu'elles sont disponibles.
"""
from html import escape

STOCK = {
    "ravalement-facade": ("photo-1626471671222-9d89fe4c2668", "Façadiers sur un échafaudage pendant un ravalement de façade", "50% 40%"),
    "enduit-facade": ("photo-1768839725085-829e6ac7ac26", "Application d'un enduit à la truelle et au platoir", "50% 50%"),
    "peinture-facade": ("photo-1786295866782-74a4ccb6f433", "Peintre en façade protégeant une fenêtre avant la mise en peinture", "50% 40%"),
    "nettoyage-facade": ("photo-1779517226302-029fb0f68ba1", "Nettoyage d'un mur au jet haute pression", "50% 50%"),
    "traitement-fissures-facade": ("photo-1668079254925-42ab083d11b6", "Fissures sur un enduit de façade", "50% 50%"),
    "impermeabilisation-facade": ("photo-1692735066631-991d55d4ced8", "Façade enduite blanche protégée, fenêtre fleurie", "50% 50%"),
    "ravalement-meuliere": ("photo-1730131255658-c51e724003c2", "Maison en pierre aux volets rouges", "50% 50%"),
    "isolation-thermique-exterieure": ("photo-1762049213265-675d3e57fe5a", "Pose de panneaux isolants pour une isolation par l'extérieur", "50% 50%"),
    "bardage": ("photo-1672435651957-60f6f065da26", "Façade habillée d'un bardage en bois", "50% 50%"),
    "couverture-toiture": ("photo-1763665814538-8ba04597286c", "Couvreurs au travail sur une toiture en tuiles", "50% 50%"),
    "demoussage-toiture": ("photo-1678020706579-de8ce9e33ca8", "Mousses installées sur des tuiles de toiture", "50% 50%"),
    "zinguerie-gouttieres": ("photo-1635359800970-90b35af94a4a", "Descente d'eau pluviale en zinc sur une façade enduite", "50% 50%"),
}
WIDTHS = (480, 800, 1200, 1600)
BASE = "https://images.unsplash.com/"


def has(key):
    return key in STOCK


def url(key, w, ratio=(3, 2)):
    pid = STOCK[key][0]
    h = round(w * ratio[1] / ratio[0])
    return f"{BASE}{pid}?auto=format&fit=crop&crop=entropy&q=70&w={w}&h={h}"


def img(key, sizes="100vw", cls="", eager=False, alt=None, ratio=(3, 2)):
    pid, a, pos = STOCK[key]
    srcset = ", ".join(f"{url(key, w, ratio)} {w}w" for w in WIDTHS)
    attrs = [f'src="{url(key, 800, ratio)}"', f'srcset="{srcset}"', f'sizes="{sizes}"', 'width="1200"',
             f'height="{round(1200 * ratio[1] / ratio[0])}"', f'alt="{escape(alt if alt is not None else a)}"',
             'fetchpriority="high"' if eager else 'loading="lazy"', 'decoding="async"']
    if cls:
        attrs.append(f'class="{cls}"')
    if pos and pos != "50% 50%":
        attrs.append(f'style="object-position:{pos}"')
    return "<img " + " ".join(attrs) + ">"
