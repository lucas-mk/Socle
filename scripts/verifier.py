#!/usr/bin/env python3
"""Construit l'aperçu et vérifie Socle avant une nouvelle version.

1. Génère build/tokens.css depuis socle/tokens.json (format DTCG), pour que
   socle/showcase.html s'ouvre d'un double-clic avec les valeurs neutres.
2. Vérifie :
   - le JSON, les alias ({color.primary}) et la version ($extensions["trame.socle"]) ;
   - les contrastes déclarés dans $extensions["trame.contrastes"] (WCAG 2.x) ;
   - que catalogue.md et components.css décrivent les mêmes classes ui-* ;
   - que chaque classe du catalogue figure dans la vitrine (alerte seulement) ;
   - que components.css n'écrit aucune couleur en dur.

Usage : python3 scripts/verifier.py
Code de sortie : 1 s'il y a une erreur.
"""
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SOCLE = RACINE / "socle"
SORTIE = RACINE / "build" / "tokens.css"
ALIAS = re.compile(r"^\{([a-z0-9.-]+)\}$")


def aplatir(noeud, prefixe="", type_parent=None):
    res = {}
    for cle, val in noeud.items():
        if cle.startswith("$"):
            continue
        chemin = f"{prefixe}.{cle}" if prefixe else cle
        typ = val.get("$type", type_parent) if isinstance(val, dict) else type_parent
        if isinstance(val, dict) and "$value" in val:
            res[chemin] = (val["$value"], typ)
        elif isinstance(val, dict):
            res.update(aplatir(val, chemin, typ))
    return res


def nom_css(chemin):
    return "--" + chemin.replace(".", "-")


def valeur_css(val, typ):
    if isinstance(val, list):
        return ", ".join(f'"{v}"' if " " in v else v for v in val)
    if isinstance(val, str):
        m = ALIAS.match(val)
        if m:
            return f"var({nom_css(m.group(1))})"
    return str(val)


def resoudre(tokens, chemin, profondeur=0):
    if profondeur > 16:
        raise ValueError(f"alias trop profond ou en boucle : {chemin}")
    val = tokens[chemin][0]
    m = ALIAS.match(val) if isinstance(val, str) else None
    return resoudre(tokens, m.group(1), profondeur + 1) if m else val


def luminance(hexa):
    h = hexa.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    canaux = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in canaux]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contraste(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def main():
    erreurs, alertes = [], []
    try:
        donnees = json.loads((SOCLE / "tokens.json").read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"socle/tokens.json invalide : {e}", file=sys.stderr)
        sys.exit(1)
    ext = donnees.get("$extensions", {})
    version = ext.get("trame.socle", {}).get("version")
    if not version or not re.fullmatch(r"\d+\.\d+\.\d+", version):
        erreurs.append('Version absente ou invalide dans $extensions["trame.socle"].version (attendu X.Y.Z).')
    if not ext.get("trame.surchargeable"):
        erreurs.append('$extensions["trame.surchargeable"] manque : la liste des groupes que la charte peut modifier.')

    tokens = aplatir(donnees)
    for chemin, (val, _t) in tokens.items():
        m = ALIAS.match(val) if isinstance(val, str) else None
        if m and m.group(1) not in tokens:
            erreurs.append(f"{chemin} : alias vers {m.group(1)}, qui n'existe pas.")

    # 1. build/tokens.css
    lignes = [f"/* Généré par scripts/verifier.py depuis socle/tokens.json (Socle {version}). Ne pas modifier. */", ":root {"]
    lignes += [f"  {nom_css(c)}: {valeur_css(v, t)};" for c, (v, t) in tokens.items()]
    lignes.append("}")
    SORTIE.parent.mkdir(exist_ok=True)
    SORTIE.write_text("\n".join(lignes) + "\n", encoding="utf-8")

    # 2. contrastes
    for avant, fond, mini in ext.get("trame.contrastes", []):
        try:
            r = contraste(resoudre(tokens, avant), resoudre(tokens, fond))
        except (KeyError, ValueError) as e:
            erreurs.append(f"Contraste {avant} / {fond} : {e}")
            continue
        if r < mini:
            erreurs.append(f"Contraste insuffisant : {avant} sur {fond} = {r:.2f}:1 (min {mini}).")

    # 3. catalogue et CSS
    css = re.sub(r"/\*.*?\*/", "", (SOCLE / "components.css").read_text(encoding="utf-8"), flags=re.S)
    classes_css = set(re.findall(r"\.(ui-[a-z0-9-]+)", css))
    catalogue = set(re.findall(r"^\|\s*`\.?(ui-[a-z0-9-]+)`", (SOCLE / "catalogue.md").read_text(encoding="utf-8"), re.M))
    for c in sorted(catalogue - classes_css):
        erreurs.append(f"{c} est au catalogue mais absent de components.css.")
    for c in sorted(classes_css - catalogue):
        erreurs.append(f"{c} est dans components.css mais pas au catalogue.")
    if re.search(r"#[0-9a-fA-F]{3,8}\b|\brgba?\(|\bhsla?\(", css):
        erreurs.append("components.css contient une couleur en dur : utiliser les variables var(--color-…).")

    # 4. vitrine
    vitrine = (SOCLE / "showcase.html").read_text(encoding="utf-8")
    presentes = {c for attr in re.findall(r'class\s*=\s*"([^"]*)"', vitrine) for c in attr.split()}
    absentes = sorted(catalogue - presentes - {"ui-sr-only"})
    if absentes:
        alertes.append("Classes absentes de la vitrine : " + ", ".join(absentes))

    print(f"Socle {version} : {len(tokens)} tokens, {len(catalogue)} classes → build/tokens.css")
    for a in alertes:
        print("  ! " + a)
    for e in erreurs:
        print("  ✗ " + e)
    if erreurs:
        sys.exit(1)
    print("✓ Prêt à publier.")


if __name__ == "__main__":
    main()
