#!/usr/bin/env python3
"""Consola interactiva d'XPath sobre incidencies.xml

Ús:
    python xpath_shell.py          # mode interactiu (escriu 'ajuda' o 'sortir')
    python xpath_shell.py --demo   # executa unes quantes consultes d'exemple
"""
import os
import sys
from pathlib import Path

from lxml import etree

if os.name == "nt":
    os.system("")
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

R, B, DIM, VERM, VERD, GROC, CIAN = "\033[0m", "\033[1m", "\033[2m", "\033[91m", "\033[92m", "\033[93m", "\033[96m"
XML = Path(__file__).resolve().parent.parent / "1_TASCA_TA04" / "data" / "incidencies.xml"

EXEMPLES = [
    ("Quantes incidències hi ha?", "count(//incidencia)"),
    ("Crítiques a l'Aula 305", "count(//incidencia[prioritat='Crítica' and equip/ubicacio='Aula 305'])"),
    ("Equips inutilitzats amb afectació 5", "count(//incidencia[starts-with(operatiu,'No') and grau_afectacio=5])"),
    ("Codis dels projectors", "//incidencia[equip/tipus='Projector'][position()<=5]/equip/@codi"),
    ("Descripcions crítiques (Servidor)", "//incidencia[prioritat='Crítica' and equip/tipus='Servidor'][position()<=5]/descripcio/text()"),
    ("Afectació mitjana", "sum(//grau_afectacio) div count(//incidencia)"),
]

AJUDA = f"""{B}Exemples:{R}
  //incidencia[prioritat='Crítica']/equip/ubicacio
  count(//incidencia[equip/tipus='Projector'])
  //incidencia[@id='INC-00010']
  //incidencia[grau_afectacio>=5][position()<=3]/descripcio
{DIM}Comandes: ajuda · exemples · sortir{R}"""


def mostra(res):
    if isinstance(res, list):
        print(f"  {VERD}{len(res)} resultats{R}")
        for r in res[:10]:
            if isinstance(r, etree._Element):
                text = (r.text or "").strip()
                resum = text if text else etree.tostring(r, encoding="unicode").strip()[:140].replace("\n", " ")
                print(f"   {CIAN}<{r.tag}>{R} {resum}")
            else:
                print(f"   {CIAN}{r}{R}")
        if len(res) > 10:
            print(f"   {DIM}... i {len(res) - 10} més{R}")
    elif isinstance(res, float):
        print(f"  {VERD}{B}{res:g}{R}")
    else:
        print(f"  {VERD}{res}{R}")


def executa(doc, consulta):
    try:
        mostra(doc.xpath(consulta))
    except etree.XPathError as e:
        print(f"  {VERM}Consulta XPath incorrecta: {e}{R}")


if __name__ == "__main__":
    doc = etree.parse(str(XML))
    n = int(doc.xpath("count(//incidencia)"))
    if "--demo" in sys.argv:
        for titol, q in EXEMPLES:
            print(f"\n{B}{titol}{R}\n  {GROC}{q}{R}")
            executa(doc, q)
        sys.exit()
    print(f"{B}{CIAN}XPath shell · {n} incidències carregades{R}\n{AJUDA}")
    while True:
        try:
            q = input(f"\n{B}xpath>{R} ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if q in ("sortir", "exit", "q"):
            break
        if q == "ajuda":
            print(AJUDA)
        elif q == "exemples":
            for titol, c in EXEMPLES:
                print(f"  {titol}: {GROC}{c}{R}")
        elif q:
            executa(doc, q)
