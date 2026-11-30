# TA04 · Gestió d'incidències TIC · Grup G6

**Mòdul 0373 · Llenguatges de Marques · Institut Tecnològic de Barcelona · Curs 26/27**
**Membres:** Aguilar Claure, Kevin · Laarej, Samire · Colomer de Haro, Albert

Aquest lliurament té **dues carpetes**, cada una amb un propòsit diferent:

```
ta04-g06-aguilarKevin-laarejSamire-colomerAlbert-ASIX1C/
├── LLEGEIX_ME.md                  ← aquest document
├── 1_TASCA_TA04/                  ← LA TASCA: tot el que demana l'enunciat
└── 2_AQUEST_ES_EL_TEU_FLEX/       ← L'EXTRA: material que no es demanava
```

## 1_TASCA_TA04 · El que demanava l'enunciat
Compleix els 5 passos de la tasca:

| Pas | Què demana l'enunciat | On és |
|-----|-----------------------|-------|
| 1 | Formulari, més de 1.000 incidències i un mínim de 10 camps; exportar a `incidencies.csv` | `data/incidencies.csv` (13 camps) i `docs/formulari/` (scripts que van crear el formulari) |
| 2 | Migrar de CSV a XML i fer el diagrama de l'arbre XML | `data/incidencies.xml` i `docs/arbre_xml.svg` / `docs/arbre_xml.html` |
| 3 | Processar les dades i mostrar-les per pantalla | `main.py` + `src/` |
| 4 | Desar la informació en JSON (sobreescriure o afegir sense duplicats) | `data/incidencies.json` |
| 5 | Lliurament i presentació de 4 minuts | `docs/presentacio.html` |

L'estructura del projecte segueix l'exemple de classe (`main.py`, `src/`, `data/`, `tests/`, `requirements.txt`, `.gitignore`, `README.md`).

**Com provar l'aplicació:**
- **Forma recomanada:** Obrir la carpeta a **VS Code** i executar directament el fitxer `main.py`.
- **Accés ràpid (Windows):** Si es té Python instal·lat directament al PATH del sistema, es poden provar directament els fitxers `.bat` (`executa_pipeline.bat` i `executa_tests.bat`).
- Teniu la guia pas a pas a `1_TASCA_TA04/README.md`.

## 2_AQUEST_ES_EL_TEU_FLEX · L'extra
Material **fora de l'enunciat** que mostra què es pot fer amb tecnologies de marques: validació amb XSD, conversió amb XSLT, consultes XPath i un quadre de comandament. Està separat a propòsit perquè la tasca quedi neta i aquest extra es pugui ensenyar a part.
Explicació i com provar-ho a casa a `2_AQUEST_ES_EL_TEU_FLEX/README_FLEX.md`.

## Una nota sobre les dades
Les 4.002 incidències s'han generat amb scripts per fer proves de volum, i s'hi han barrejat respostes reals del formulari. Alguns registres s'han fet erronis a propòsit (any 2064, descripcions buides) per poder practicar la neteja de dades.

*Llicència: CC-BY 4.0*
