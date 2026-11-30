#!/usr/bin/env python3
"""RA4 · Valida incidencies.xml contra incidencies.xsd i explica cada error.

Ús:
    python validar_xsd.py            # valida data/incidencies.xml
    python validar_xsd.py --demo     # trenca 3 registres a propòsit i mostra com els caça
"""
import os
import sys
from collections import Counter
from pathlib import Path

from lxml import etree

if os.name == "nt":
    os.system("")
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

R, B, VERM, VERD, GROC, CIAN = "\033[0m", "\033[1m", "\033[91m", "\033[92m", "\033[93m", "\033[96m"
HERE = Path(__file__).resolve().parent
XML = HERE.parent / "1_TASCA_TA04" / "data" / "incidencies.xml"
XSD = HERE / "incidencies.xsd"


def id_per_linia(doc):
    """Associa cada línia del fitxer amb l'ID de la incidència que la conté."""
    mapa = {}
    for inc in doc.iter("incidencia"):
        for el in inc.iter():
            mapa[el.sourceline] = inc.get("id")
    return mapa


def valida(doc, schema):
    ok = schema.validate(doc)
    mapa = id_per_linia(doc)
    errors = [(mapa.get(e.line, "?"), e.line, e.message) for e in schema.error_log]
    return ok, errors


def informe(doc, schema, titol):
    total = len(doc.getroot().findall("incidencia"))
    ok, errors = valida(doc, schema)
    print(f"\n{B}{CIAN}══ {titol} ══{R}")
    print(f"  Registres al document : {B}{total}{R}")
    if ok:
        print(f"  {VERD}{B}✔ El document és VÀLID segons l'XSD{R}")
        return
    ids = {e[0] for e in errors}
    print(f"  {VERM}{B}✘ {len(ids)} incidències rebutjades{R} ({len(errors)} errors)  ·  vàlides: {VERD}{total - len(ids)}{R}")
    tipus = Counter()
    for _, _, msg in errors:
        etiqueta = msg.split("'")[1] if "'" in msg else "?"
        tipus[msg.split(":")[1].strip().split(" ")[0] if ":" in msg else "?"] += 1
    print(f"\n  {B}Primers errors:{R}")
    for id_, linia, msg in errors[:6]:
        curt = msg.split(": ", 1)[-1][:90]
        print(f"   {VERM}{id_}{R}  línia {linia:<6} {GROC}{curt}{R}")
    if len(errors) > 6:
        print(f"   ... i {len(errors) - 6} més")


def demo(schema):
    doc = etree.parse(str(XML))
    incs = doc.getroot().findall("incidencia")
    incs[0].find("prioritat").text = "Urgentíssim"
    incs[1].find("data_inici").text = "5/11/2064 10:00:00"
    incs[2].find("descripcio").text = ""
    print(f"{B}Trencant a propòsit les 3 primeres incidències:{R}")
    print(f"  {incs[0].get('id')} → prioritat = 'Urgentíssim'")
    print(f"  {incs[1].get('id')} → data_inici = any 2064")
    print(f"  {incs[2].get('id')} → descripció buida")
    informe(doc, schema, "VALIDACIÓ DEL DOCUMENT TRENCAT (DEMO)")


if __name__ == "__main__":
    schema = etree.XMLSchema(etree.parse(str(XSD)))
    if "--demo" in sys.argv:
        demo(schema)
    else:
        informe(etree.parse(str(XML)), schema, "VALIDACIÓ XSD · incidencies.xml")
