"""Texte dit par la voix off : lecture des références Excel (B3, A1:C4, $F$1), formules, raccourcis.

Les sous-titres et l'écran gardent l'écriture d'origine ; seule la voix reçoit ce texte.
Règle de la chaîne ACTU-BASICS : la voix ne lit jamais un sigle brut ; elle dit ce qu'il signifie
ou l'épelle quand c'est l'usage (extensions de fichier).
"""
from __future__ import annotations

import re

LETTRES_FR = {"A": "a", "B": "bé", "C": "cé", "D": "dé", "E": "eu", "F": "èf", "G": "jé", "H": "ache",
              "I": "i", "J": "ji", "K": "ka", "L": "èl", "M": "èm", "N": "ène", "O": "o", "P": "pé",
              "Q": "ku", "R": "ère", "S": "èss", "T": "té", "U": "u", "V": "vé", "W": "double vé",
              "X": "iks", "Y": "i grec", "Z": "zède"}
LETTRES_EN = {"A": "ay"}

UNITES_FR = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze",
             "douze", "treize", "quatorze", "quinze", "seize", "dix-sept", "dix-huit", "dix-neuf"]
DIZAINES_FR = {2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante", 6: "soixante"}
UNITES_EN = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven",
             "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
DIZAINES_EN = {2: "twenty", 3: "thirty", 4: "forty", 5: "fifty", 6: "sixty", 7: "seventy", 8: "eighty", 9: "ninety"}


def nombre(n: int, langue: str) -> str:
    """Entiers de 0 à 999 (suffisant pour les numéros de ligne des leçons)."""
    if langue == "en":
        if n < 20:
            return UNITES_EN[n]
        if n < 100:
            d, u = divmod(n, 10)
            return DIZAINES_EN[d] + ("-" + UNITES_EN[u] if u else "")
        c, r = divmod(n, 100)
        return UNITES_EN[c] + " hundred" + (" and " + nombre(r, langue) if r else "")
    if n < 20:
        return UNITES_FR[n]
    if n < 70:
        d, u = divmod(n, 10)
        return DIZAINES_FR[d] + ("-et-un" if u == 1 else ("-" + UNITES_FR[u] if u else ""))
    if n < 80:
        return "soixante" + ("-et-onze" if n == 71 else "-" + UNITES_FR[n - 60])
    if n < 100:
        r = n - 80
        return "quatre-vingt" + ("-" + UNITES_FR[r] if r else "s")
    c, r = divmod(n, 100)
    tete = "cent" if c == 1 else UNITES_FR[c] + " cent" + ("s" if not r else "")
    return tete + (" " + nombre(r, langue) if r else "")


def lettre(l: str, langue: str) -> str:
    table = LETTRES_FR if langue == "fr" else LETTRES_EN
    return table.get(l, l)


def reference(ref: str, langue: str) -> str:
    """'B3' -> 'bé trois' ; '$F$1' -> 'dollar èf dollar un'."""
    m = re.fullmatch(r"(\$?)([A-Z]{1,3})(\$?)(\d{1,4})", ref)
    if not m:
        return ref
    d1, col, d2, lig = m.groups()
    mots = []
    if d1:
        mots.append("dollar")
    mots += [lettre(c, langue) for c in col]
    if d2:
        mots.append("dollar")
    mots.append(nombre(int(lig), langue))
    return " ".join(mots)


REF = r"\$?[A-Z]{1,3}\$?\d{1,4}"


def lire(texte: str, langue: str, lexique: dict | None = None) -> str:
    t = texte.replace(" ", " ").replace(" ", " ")
    for ecrit, dit in ((lexique or {}).get(langue) or {}).items():
        t = re.sub(rf"(?<!\w){re.escape(ecrit)}(?!\w)", dit, t)
    # plages A1:C4
    sep = " deux-points " if langue == "fr" else " to "
    t = re.sub(rf"(?<![\w$])({REF}):({REF})(?![\w])", lambda m: reference(m[1], langue) + sep + reference(m[2], langue), t)
    # formules =B2*C2*(1+$F$1)
    def formule(m):
        f = m.group(0)
        mots = {"=": "égal" if langue == "fr" else "equals", "*": "fois" if langue == "fr" else "times",
                "+": "plus", "-": "moins" if langue == "fr" else "minus",
                "/": "divisé par" if langue == "fr" else "divided by",
                "(": "parenthèse ouvrante," if langue == "fr" else "open bracket,",
                ")": ", parenthèse fermante" if langue == "fr" else ", close bracket"}
        out = []
        for tok in re.findall(rf"{REF}|\d+(?:[.,]\d+)?|[=*+\-/()]", f):
            if tok in mots:
                out.append(mots[tok])
            elif re.fullmatch(REF, tok):
                out.append(reference(tok, langue))
            else:
                out.append(tok)
        return " ".join(out).replace(" ,", ",")
    t = re.sub(rf"(?<![\w])=[A-Z0-9$*+\-/().,]+(?<![.,])", formule, t)
    # références isolées
    t = re.sub(rf"(?<![\w$]){REF}(?![\w])", lambda m: reference(m.group(0), langue), t)
    # raccourcis et extensions
    t = re.sub(r"\bCtrl\+([A-Z])\b", lambda m: ("Contrôle " if langue == "fr" else "Control ") + lettre(m[1], langue), t)
    t = re.sub(r"\.(xlsx|xlsm|csv)\b", lambda m: (" point " if langue == "fr" else " dot ")
               + " ".join(lettre(c.upper(), langue) for c in m[1]), t)
    # montants, pourcentages et décimales
    if langue == "fr":
        t = re.sub(r"(\d+),(\d+)\s?€", r"\1 euros \2", t)
        t = re.sub(r"(\d+),(\d+)", lambda m: nombre(int(m[1]), langue) + " virgule " + (
            " ".join(nombre(int(c), langue) for c in m[2]) if m[2].startswith("0") else nombre(int(m[2]), langue)), t)
        t = re.sub(r"(\d+)\s?%", r"\1 pour cent", t)
    else:
        t = re.sub(r"€(\d+)\.(\d+)", r"\1 euros \2", t)
        t = re.sub(r"(\d+)\.(\d+)", lambda m: nombre(int(m[1]), langue) + " point "
                   + " ".join(nombre(int(c), langue) for c in m[2]), t)
        t = re.sub(r"(\d+)\s?%", r"\1 percent", t)
    return re.sub(r"\s+", " ", t).strip()


if __name__ == "__main__":
    for lg, s in [("fr", "Sélectionnons B3 : la zone de nom affiche B3."), ("fr", "La plage A1:C4 et =B2*C2*(1+$F$1)."),
                  ("en", "Select B3: the Name Box displays B3."), ("en", "Range A1:G10, Ctrl+Z and Book.xlsx"),
                  ("fr", "Bienvenue dans Actu-Basics Excel.")]:
        print(lg, "|", lire(s, lg, {"fr": {"Actu-Basics": "Actu Bèyssixe"}}))
