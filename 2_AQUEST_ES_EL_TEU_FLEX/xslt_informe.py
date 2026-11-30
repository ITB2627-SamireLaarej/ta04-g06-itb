#!/usr/bin/env python3
"""RA5 · Aplica incidencies.xslt a data/incidencies.xml i genera informe.html"""
import sys
from pathlib import Path

from lxml import etree

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

HERE = Path(__file__).resolve().parent
XML = HERE.parent / "1_TASCA_TA04" / "data" / "incidencies.xml"
XSLT = HERE / "incidencies.xslt"
SORTIDA = HERE / "informe.html"

transform = etree.XSLT(etree.parse(str(XSLT)))
resultat = transform(etree.parse(str(XML)))
SORTIDA.write_bytes(etree.tostring(resultat, method="html", encoding="utf-8", pretty_print=True))
print(f"✔ Informe generat amb XSLT: {SORTIDA}")
