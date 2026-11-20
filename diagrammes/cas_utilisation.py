"""Diagramme de cas d'utilisation UML de la fonctionnalité « Acheter un canard ».

Usage : python cas_utilisation.py   (nécessite PyMuPDF : pip install pymupdf)
Produit cas_utilisation.png dans le même dossier.
"""
import math
import pathlib

import pymupdf

W, H = 1440, 1160
BLACK = (0, 0, 0)
UC_FILL = (0.91, 0.94, 1.0)
UC_STROKE = (0.18, 0.37, 0.70)

doc = pymupdf.open()
page = doc.new_page(width=W, height=H)
page.draw_rect(page.rect, fill=(1, 1, 1), color=None)


def label(cx, cy, s, size=11, font="helv", background=False):
    """Écrit une ligne de texte centrée sur (cx, cy)."""
    width = pymupdf.get_text_length(s, fontname=font, fontsize=size)
    if background:
        page.draw_rect(pymupdf.Rect(cx - width / 2 - 4, cy - size * 0.8, cx + width / 2 + 4, cy + size * 0.5),
                       color=None, fill=(1, 1, 1))
    page.insert_text((cx - width / 2, cy + size * 0.35), s, fontname=font, fontsize=size, color=BLACK)


ACTORS = {}


def actor(key, x, y, name, note=None):
    page.draw_circle((x, y - 40), 13, color=BLACK, width=1.4)
    page.draw_line((x, y - 27), (x, y + 10), color=BLACK, width=1.4)
    page.draw_line((x - 22, y - 12), (x + 22, y - 12), color=BLACK, width=1.4)
    page.draw_line((x, y + 10), (x - 16, y + 40), color=BLACK, width=1.4)
    page.draw_line((x, y + 10), (x + 16, y + 40), color=BLACK, width=1.4)
    label(x, y + 58, name, size=12, font="hebo")
    if note:
        label(x, y + 74, note, size=10)
    ACTORS[key] = (x, y)


UCS = {}


def usecase(key, cx, cy, text, w=250, h=56):
    page.draw_oval(pymupdf.Rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), color=UC_STROKE, fill=UC_FILL, width=1.2)
    label(cx, cy, text)
    UCS[key] = (cx, cy, w / 2, h / 2)


def edge_point(key, toward):
    """Point du bord de l'ellipse dans la direction de `toward`."""
    cx, cy, a, b = UCS[key]
    dx, dy = toward[0] - cx, toward[1] - cy
    t = 1 / math.sqrt((dx / a) ** 2 + (dy / b) ** 2)
    return (cx + dx * t, cy + dy * t)


def assoc(actor_key, uc_key, from_head=False):
    ax, ay = ACTORS[actor_key]
    if from_head:
        start = (ax, ay - 55)
    else:
        start = (ax + (28 if UCS[uc_key][0] > ax else -28), ay - 12)
    page.draw_line(start, edge_point(uc_key, start), color=BLACK, width=1)


def open_arrow(p, q, size=11):
    ang = math.atan2(q[1] - p[1], q[0] - p[0])
    for da in (math.pi - 0.45, math.pi + 0.45):
        page.draw_line(q, (q[0] + size * math.cos(ang + da), q[1] + size * math.sin(ang + da)), color=BLACK, width=1)


def dependency(src, dst, stereo):
    p = edge_point(src, UCS[dst][:2])
    q = edge_point(dst, UCS[src][:2])
    page.draw_line(p, q, color=BLACK, width=1, dashes="[6 4] 0")
    open_arrow(p, q)
    label((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, stereo, size=10, background=True)


# Limite du système
box = pymupdf.Rect(270, 40, 1215, 960)
page.draw_rect(box, color=BLACK, width=1.4)
label((box.x0 + box.x1) / 2, box.y0 + 22, "Marketplace Canards : acheter un canard", size=14, font="hebo")

# Cas d'utilisation
usecase("rechercher", 470, 120, "Rechercher un produit")
usecase("fiche", 470, 200, "Consulter une fiche produit")
usecase("compte", 470, 290, "Créer un compte")
usecase("panier", 470, 390, "Gérer son panier")
usecase("commander", 470, 500, "Passer une commande")
usecase("suivre", 470, 650, "Suivre ses commandes")
usecase("reception", 470, 735, "Confirmer la réception")
usecase("adresses", 470, 850, "Gérer ses adresses")
usecase("stock", 720, 400, "Vérifier le stock", w=200)
usecase("adresse_liv", 740, 580, "Choisir une adresse de livraison", w=220, h=60)
usecase("payer", 760, 700, "Payer la commande", w=210)
usecase("recues", 960, 120, "Consulter les commandes reçues")
usecase("expedier", 960, 195, "Expédier une commande")
usecase("retrait", 960, 275, "Préparer une commande pour le retrait", w=265, h=60)
usecase("remise", 960, 360, "Confirmer la remise au client")
usecase("annuler", 960, 470, "Annuler une commande payée")
usecase("rembourser", 960, 610, "Rembourser le client", w=210)
usecase("perte", 1085, 750, "Déclarer un colis perdu", w=220)

# Acteurs. Internaute est l'acteur abstrait (nom en italique en UML) qui
# regroupe ce que font le visiteur et le client. Le prestataire de paiement
# est un système externe, placé sous le système.
actor("internaute", 90, 175, "Internaute", "acteur abstrait")
actor("visiteur", 190, 345, "Visiteur")
actor("client", 130, 660, "Client")
actor("vendeur", 1320, 240, "Vendeur")
actor("admin", 1320, 770, "Administrateur")
actor("prestataire", 840, 1060, "Prestataire de paiement", "système externe")

for k in ("rechercher", "fiche"):
    assoc("internaute", k)
assoc("visiteur", "compte")
for k in ("panier", "commander", "suivre", "reception", "adresses"):
    assoc("client", k)
for k in ("recues", "expedier", "retrait", "remise", "annuler"):
    assoc("vendeur", k)
assoc("admin", "perte")
assoc("prestataire", "payer", from_head=True)
assoc("prestataire", "rembourser", from_head=True)


def generalization(start, tip):
    """Trait plein terminé par un triangle creux pointant vers le parent."""
    ang = math.atan2(tip[1] - start[1], tip[0] - start[0])
    base = (tip[0] - 15 * math.cos(ang), tip[1] - 15 * math.sin(ang))
    left = (base[0] + 9 * math.sin(ang), base[1] - 9 * math.cos(ang))
    right = (base[0] - 9 * math.sin(ang), base[1] + 9 * math.cos(ang))
    page.draw_line(start, base, color=BLACK, width=1.2)
    page.draw_polyline([tip, left, right, tip], color=BLACK, fill=(1, 1, 1), width=1.2, closePath=True)


# Généralisations : le visiteur et le client sont deux sortes d'internautes
generalization((182, 290), (106, 258))
generalization((126, 605), (82, 258))

# Relations entre cas d'utilisation
INCLUDE = "«include»"
dependency("commander", "stock", INCLUDE)
dependency("commander", "payer", INCLUDE)
dependency("adresse_liv", "commander", "«extend» [livraison]")
dependency("annuler", "rembourser", INCLUDE)
dependency("perte", "rembourser", INCLUDE)

out = pathlib.Path(__file__).with_suffix(".png")
page.get_pixmap(dpi=144).save(out)
print("généré :", out.name)
