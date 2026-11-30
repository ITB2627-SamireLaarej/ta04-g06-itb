# 💪 Aquest és el teu flex

Material **extra**, fora de l'enunciat de la TA04. Mostra què pot fer un alumne de 1r d'ASIX amb tecnologies de marques i Python. Cobreix resultats d'aprenentatge que normalment es treballen cap al final del mòdul:

| RA | Què mostra | Fitxer |
|----|-----------|--------|
| **RA4** · Validació de documents | Un **XSD**: el contracte formal de l'XML (tipus, patrons, valors permesos) | `incidencies.xsd`, `validar_xsd.py` |
| **RA5** · Conversions | Un **XSLT**: transforma l'XML en una pàgina HTML, sense JavaScript | `incidencies.xslt`, `xslt_informe.py`, `informe.html` |
| **RA6** · Consulta d'informació | Una consola **XPath** interactiva sobre les 4.002 incidències | `xpath_shell.py` |
| Extra | Quadre de comandament amb gràfics i cercador (JavaScript) | `dashboard.html` |

## Resultat real
- L'XSD rebutja **39 incidències** (21 amb data de l'any 2064 i 18 amb descripció buida) i en valida **3.963**.
- És el mateix resultat que el filtre en Python de `1_TASCA_TA04/main.py`: dos mètodes independents arriben a la mateixa xifra.

## Com jugar-hi a casa
Cal Python 3.9 o superior i una llibreria extra (`lxml`). Es recomana un entorn virtual perquè no s'instal·li res al sistema.

**1. Preparar l'entorn** (una sola vegada), des de la carpeta del lliurament:
```bash
python -m venv .venv
.venv\Scripts\activate             # Windows (a Linux/Mac: source .venv/bin/activate)
pip install -r 2_AQUEST_ES_EL_TEU_FLEX/requirements.txt
```

**2. Provar-ho:**
```bash
python 2_AQUEST_ES_EL_TEU_FLEX/validar_xsd.py            # valida l'XML: 39 rebutjades
python 2_AQUEST_ES_EL_TEU_FLEX/validar_xsd.py --demo     # trenca 3 registres a propòsit i els detecta
python 2_AQUEST_ES_EL_TEU_FLEX/xslt_informe.py           # torna a generar informe.html
python 2_AQUEST_ES_EL_TEU_FLEX/xpath_shell.py            # consola XPath interactiva
```
El `dashboard.html` i l'`informe.html` s'obren fent doble clic al navegador.

**3. Coses per provar:**
- A la consola XPath, escriu `exemples` i després preguntes pròpies, com:
  - `count(//incidencia[prioritat='Crítica'])`
  - `//incidencia[equip/ubicacio='Aula 305']/descripcio`
  - `//incidencia[@id='INC-00010']`
- Obre `1_TASCA_TA04/data/incidencies.xml`, canvia una prioritat per una paraula inventada, desa-ho i torna a executar `validar_xsd.py`: l'XSD indicarà la línia exacta.
- Obre `incidencies.xsd` i afegeix un valor permès a `tPrioritat` (per exemple `Urgent`); ara l'XML amb aquesta paraula serà vàlid.
- Obre `incidencies.xslt`, canvia el color de fons (`#0b1020`) o el nombre d'incidències crítiques mostrades, executa `xslt_informe.py` i recarrega `informe.html`.

## Coherència entre mètodes
L'informe XSLT, la validació XSD i el programa `main.py` donen exactament les mateixes xifres: 3.963 incidències netes, 646 de crítiques i 1.758 equips inutilitzats. L'informe ignora els registres que l'XSD rebutja.

*Les dades de la mostra s'han generat amb scripts per fer proves de volum; l'objectiu és la tecnologia, no les dades.*
