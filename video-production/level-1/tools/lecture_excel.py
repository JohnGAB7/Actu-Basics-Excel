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


FONCTIONS_DITES = {
    "fr": {"SOMME": "somme", "MOYENNE": "moyenne", "MIN": "min", "MAX": "max", "NB": "èn bé", "NBVAL": "èn bé val",
           "SI": "si", "ET": "et", "OU": "ou", "SIERREUR": "si erreur", "NB.VIDE": "èn bé vide", "ARRONDI": "arrondi",
           "SOUS.TOTAL": "sous-total", "SUPPRESPACE": "supprime espace", "NB.SI": "èn bé si",
           # Niveau 4
           "RECHERCHEX": "recherche X", "INDEX": "index", "EQUIV": "équiv", "SOMME.SI.ENS": "somme si ensemble",
           "NB.SI.ENS": "èn bé si ensemble", "GAUCHE": "gauche", "DROITE": "droite", "STXT": "esse té ixe té",
           "NBCAR": "èn bé car", "CNUM": "cé num", "DATE": "date", "ANNEE": "année", "MOIS": "mois", "JOUR": "jour",
           "FIN.MOIS": "fin mois", "AUJOURDHUI": "aujourd'hui", "FILTRE": "filtre", "TRIER": "trier",
           "UNIQUE": "unique", "RECHERCHEV": "recherche V",
           # Niveau 8
           "SI.CONDITIONS": "si conditions", "SI.MULTIPLE": "si multiple", "SI.NON.DISP": "si non disponible",
           "LET": "lette", "SEQUENCE": "séquence", "CHOISIRCOLS": "choisir colonnes", "PRENDRE": "prendre",
           "ASSEMB.V": "assemblage vertical", "SOMMEPROD": "somme prod", "LAMBDA": "lambda",
           "RECHERCHX": "recherche X",     # faute de frappe montrée dans la leçon 2
           "TAXER": "taxer", "TARIF": "tarif", "MARGE": "marge", "PRIME": "prime",   # fonctions LAMBDA nommées
           # Niveau 9 : fonctions financières et tirages (dites par leur nom complet, jamais épelées)
           "VA": "valeur actuelle", "VC": "valeur capitalisée", "VPM": "paiement", "TAUX": "taux",
           "VAN": "valeur actuelle nette", "TRI": "taux de rendement interne", "ALEA": "aléa",
           "ALEA.ENTRE.BORNES": "aléa entre bornes", "LOI.NORMALE.INVERSE.N": "loi normale inverse",
           "CENTILE.INCLURE": "centile inclure"},
    "en": {"SUM": "sum", "AVERAGE": "average", "MIN": "min", "MAX": "max", "COUNT": "count", "COUNTA": "count A",
           "IF": "if", "AND": "and", "OR": "or", "IFERROR": "if error", "COUNTBLANK": "count blank", "ROUND": "round",
           "SUBTOTAL": "subtotal", "TRIM": "trim", "COUNTIF": "count if",
           # Level 4
           "XLOOKUP": "X lookup", "INDEX": "index", "MATCH": "match", "SUMIFS": "sum ifs", "COUNTIFS": "count ifs",
           "LEFT": "left", "RIGHT": "right", "MID": "mid", "LEN": "len", "VALUE": "value", "DATE": "date",
           "YEAR": "year", "MONTH": "month", "DAY": "day", "EOMONTH": "end of month", "TODAY": "today",
           "FILTER": "filter", "SORT": "sort", "UNIQUE": "unique", "VLOOKUP": "V lookup",
           # Level 8
           "IFS": "if S", "SWITCH": "switch", "IFNA": "if N A", "LET": "let", "SEQUENCE": "sequence",
           "CHOOSECOLS": "choose columns", "TAKE": "take", "VSTACK": "V stack", "SUMPRODUCT": "sum product",
           "LAMBDA": "lambda", "XLOOKP": "X lookup",
           "ADDTAX": "add tax", "PRICING": "pricing", "MARGIN": "margin", "PREMIUM": "premium",
           # Level 9: financial functions and random draws (said in full, never spelled out)
           "PV": "present value", "FV": "future value", "PMT": "payment", "RATE": "rate",
           "NPV": "net present value", "IRR": "internal rate of return", "RAND": "rand",
           "RANDBETWEEN": "rand between", "NORM.INV": "norm inverse", "PERCENTILE.INC": "percentile inc"},
}


def formule_fonctions(f: str, langue: str) -> str:
    """'=SI(B2>=10;"Oui";"Non")' -> 'égal si, parenthèse ouvrante, bé deux supérieur ou égal à 10, point-virgule, …'."""
    fr = langue == "fr"
    mots = {"=": "égal à" if fr else "equals", "*": "fois" if fr else "times", "+": "plus",
            "-": "moins" if fr else "minus", "/": "divisé par" if fr else "divided by",
            "^": "puissance" if fr else "to the power of", "&": "esperluette" if fr else "ampersand",
            "%": "pour cent" if fr else "percent",
            ">=": "supérieur ou égal à" if fr else "greater than or equal to",
            "<=": "inférieur ou égal à" if fr else "less than or equal to",
            "<>": "différent de" if fr else "not equal to", ">": "supérieur à" if fr else "greater than",
            "<": "inférieur à" if fr else "less than",
            "(": "parenthèse ouvrante," if fr else "open bracket,", ")": ", parenthèse fermante" if fr else ", close bracket",
            ";": ", point-virgule," if fr else ", comma,", ",": ", point-virgule," if fr else ", comma,"}
    out = ["égal" if fr else "equals"]
    corps = f[1:]
    nb = r"\d+(?:,\d+)?" if fr else r"\d+(?:\.\d+)?"     # en anglais, la virgule sépare les arguments (MID(A2,5,4))
    jetons = re.findall(rf'"[^"]*"|[A-Za-zÀ-ÿ_]*\[@?[^\]]*\]|{REF}:{REF}|{REF}|[A-Z][A-Z.]*(?=\()|{nb}|>=|<=|<>|[=*+\-/^&%()<>;,]'
                        r"|[A-Za-zÀ-ÿ_]+", corps)       # nom de tableau seul (FILTRE(Contrats;…), Niveau 4)
    for j in jetons:
        if "[" in j:                              # références structurées d'un tableau (Niveau 3)
            nom_t, col = j.split("[", 1)
            col = col.rstrip("]")
            if col.startswith("@"):
                out.append(f"{col[1:]} de cette ligne" if fr else f"this row's {col[1:]}")
            else:
                out.append(f"{nom_t}, colonne {col}," if fr else f"{nom_t}, column {col},")
            continue
        if j.startswith('"'):
            dedans = j[1:-1]
            # critère entre guillemets (Niveau 4) : ">=1000" se dit « supérieur ou égal à 1000 »
            for op in (">=", "<=", "<>", ">", "<", "="):
                if dedans.startswith(op) and op in mots:
                    dedans = mots[op] + " " + dedans[len(op):]
                    break
            if dedans == "-":
                dedans = "tiret" if fr else "hyphen"
            out.append((f"guillemets, {dedans}, guillemets" if dedans else "guillemets vides") if fr
                       else (f"quote, {dedans}, quote" if dedans else "empty quotes"))
        elif ":" in j and re.fullmatch(rf"{REF}:{REF}", j):
            a, b = j.split(":")
            out.append(reference(a, langue) + (" deux-points " if fr else " to ") + reference(b, langue))
        elif re.fullmatch(REF, j):
            out.append(reference(j, langue))
        elif j in FONCTIONS_DITES[langue]:
            out.append(FONCTIONS_DITES[langue][j])
        elif j == "," and fr:
            out.append(",")
        elif j in mots:
            out.append(mots[j])
        else:
            out.append(j)
    return " ".join(out).replace(" ,", ",").replace(",,", ",")


def lire(texte: str, langue: str, lexique: dict | None = None) -> str:
    t = texte.replace(" ", " ").replace(" ", " ")
    for ecrit, dit in ((lexique or {}).get(langue) or {}).items():
        t = re.sub(rf"(?<!\w){re.escape(ecrit)}(?!\w)", dit, t)
    # formules du Niveau 2 : fonctions (SOMME, SI…), séparateurs, comparaisons, texte entre guillemets, puissance
    t = re.sub(r'(?<![\w])=(?=[A-Z]{2,}[A-Z.]*\(|\[|[^\s]*[;"<>^&%\[]|[^\s]*[A-Z]{2,}[A-Z.]*\()(?:"[^"]*"|[^\s"])+?(?=[.,!?…]?(?:\s|$))',
               lambda m: formule_fonctions(m.group(0), langue), t)
    # noms de fonctions cités hors formule (« la fonction SOMME ») : dits comme un mot, jamais épelés
    for nom, dit in sorted(FONCTIONS_DITES[langue].items(), key=lambda x: -len(x[0])):
        t = re.sub(rf"(?<![\w=.#]){re.escape(nom)}(?![\w(]|\.\w)", dit, t)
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
