"""Aides pour écrire les timelines du Niveau 9 « Simulation et calculs financiers » (FR) : tables compactes, séquences types.
Les fichiers *-fr.yaml sont générés par ecrire_fr.py et ecrire_ex.py ; on relit et on corrige les YAML produits, pas ce module."""
import yaml

COLS = "ABCDEFGH"


def eur(n):
    return f"{n:,}".replace(",", " ") + " €"


def T(rows, r0=1, c0=0):
    """Liste de lignes -> cellules {A1: …}. None laisse la case vide."""
    d = {}
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            if v is not None and v != "":
                d[f"{COLS[c0 + j]}{r0 + i}"] = v
    return d


ENTETE = {
    "langue": "fr",
    "logo": "../../level-1/brand/logo-dark-fr.png",
    "personnages": "../../level-1/personnages",
    "textes": {"schema": "SCHÉMA — illustration, pas une capture d'Excel", "zone_nom": "Zone de nom",
               "barre_formule": "Barre de formule", "faux": "FAUX !", "tableau": "Tableau", "annuler": "Annuler"},
}
ENTETE_G = dict(ENTETE, textes=dict(ENTETE["textes"], graphique="GRAPHIQUE — tracé par Actu-Basics, pas une capture d'Excel"))


def carton(id_, surtitre, texte, points, voix, image="john-prof-montre", **kw):
    s = {"id": id_, "type": "carton", "surtitre": surtitre, "texte": texte}
    if points:
        s["points"] = [{"texte": t, "a": a} for t, a in points]
    s.update({"voix": voix, "apres": kw.pop("apres", 0.8), "bruitages": True, "zoom_continu": True})
    s.update(kw)
    s["perso"] = {"image": image}
    return s


def schema(id_, cols, lignes, etats, voix, bandeau, image="john-prof-montre", poses=(), bulle=None, a_bulle=None,
           larg=None, haut=50, etiquette="EXEMPLE", couleur="turquoise", apres=1.5, **kw):
    larg = larg or {2: 300, 3: 270, 4: 200, 5: 160, 6: 140}[cols]
    s = {"id": id_, "type": "schema", "colonnes": cols, "lignes": lignes, "largeur_cellule": larg,
         "hauteur_cellule": haut}
    s.update(kw)
    s.update({"etats": etats, "voix": voix, "apres": apres, "bruitages": True, "zoom_continu": True,
              "transition": "pinceau", "bandeau": {"etiquette": etiquette, "titre": bandeau, "couleur": couleur}})
    p = {"image": image}
    if poses:
        p["poses"] = [{"image": i, "a": a} for i, a in poses]
    if bulle:
        p["bulle"], p["a_bulle"] = bulle, a_bulle
    s["perso"] = p
    return s


def ecrire(nom, nom_fichier, sequences, entete=ENTETE, commentaire=""):
    d = dict(entete, nom_fichier=nom_fichier, sequences=sequences)
    d = {"langue": d["langue"], "nom_fichier": nom_fichier, **{k: v for k, v in d.items() if k not in ("langue", "nom_fichier")}}
    txt = yaml.dump(d, allow_unicode=True, sort_keys=False, width=120)
    with open(f"{nom}-fr.yaml", "w", encoding="utf-8") as f:
        f.write(commentaire + txt)


def code(id_, lignes, etats, voix, bandeau, feuille=None, image="john-prof-montre", poses=(), etiquette="EXEMPLE",
         couleur="turquoise", apres=1.5, fenetre="Module1 (Code)", **kw):
    """Éditeur VBA dessiné (type « code » du moteur) ; avec une feuille, pas de personnage (place du code)."""
    s = {"id": id_, "type": "code", "fenetre": fenetre, "lignes": lignes}
    if feuille:
        s["feuille"] = feuille
    s.update(kw)
    s.update({"etats": etats, "voix": voix, "apres": apres, "bruitages": True, "zoom_continu": True,
              "transition": "pinceau", "bandeau": {"etiquette": etiquette, "titre": bandeau, "couleur": couleur}})
    if not feuille:
        p = {"image": image}
        if poses:
            p["poses"] = [{"image": i, "a": a} for i, a in poses]
        s["perso"] = p
    return s


def etats_cumules(etats):
    """Le moteur fusionne les états un à un, mais remplace « valeurs » en bloc : on cumule ici les cellules
    (None vide une case), pour n'écrire dans chaque état que ce qui change."""
    v, out = {}, []
    for e in etats:
        e = dict(e)
        if "valeurs" in e:
            for k, x in e["valeurs"].items():
                if x is None:
                    v.pop(k, None)
                else:
                    v[k] = x
            e["valeurs"] = dict(v)
        out.append(e)
    return out


def sch(id_, cols, lignes, etats, voix, bandeau, **kw):
    return schema(id_, cols, lignes, etats_cumules(etats), voix, bandeau, **kw)


def money(x, d=2):
    """11592.74 -> « 11 592,74 » (écriture française, espace insécable fine pour les milliers)."""
    s = f"{x:,.{d}f}"
    return s.replace(",", " ").replace(".", ",")


def pct(x, d=2):
    return f"{x * 100:.{d}f}".replace(".", ",") + " %"


def graphique(id_, categories, valeurs, voix, bandeau, titre, trace_a, unite="", axe_max=None, pas=None,
              surligne=(), notes=(), resultat=None, image="john-prof-montre", etiquette="EXEMPLE", couleur="turquoise",
              genre="colonnes", apres=1.5, **kw):
    s = {"id": id_, "type": "graphique", "genre": genre, "categories": list(categories), "valeurs": list(valeurs),
         "unite": unite}
    if axe_max is not None:
        s["axe_max"], s["pas"] = axe_max, pas
    s.update({"titre_graphique": titre, "trace_a": trace_a, "duree_trace": kw.pop("duree_trace", 2.0)})
    if surligne:
        s["surligne"] = [{"index": i, "a": a} for i, a in surligne]
    if notes:
        s["notes"] = [{"texte": t, "a": a} for t, a in notes]
    if resultat:
        s["resultat"] = {"texte": resultat[0], "a": resultat[1]}
    s.update(kw)
    s.update({"voix": voix, "apres": apres, "bruitages": True, "zoom_continu": True, "transition": "pinceau",
              "bandeau": {"etiquette": etiquette, "titre": bandeau, "couleur": couleur}, "perso": {"image": image}})
    return s
