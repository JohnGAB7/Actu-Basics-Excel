# Traduction anglaise du Niveau 6

Les timelines `*-en.yaml` sont produites à partir des `*-fr.yaml` (générés par `ecrire_fr.py` et `ecrire_ex.py`) :

    cd traduction && for t in t6a t6b t6c t6d; do python3 $t.py; done
    sed -i 's/× Taux/× Rate/' ../lecon-6-en.yaml && python3 ../verifier.py

`t6a` à `t6d` donnent, séquence par séquence, la voix anglaise, les puces, les repères et les textes à l'écran ;
`base6.py` et `c6.py` traduisent les cellules (montants en €1,234, mois Jan/Feb/Mar, termes Power Query anglais).
`dump5.py FICHIER` liste toutes les chaînes à traduire d'une timeline. Tout chiffre reste vérifié par `verifier.py`.
