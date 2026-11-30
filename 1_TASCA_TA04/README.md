# 1_TASCA_TA04 · La tasca (CSV → XML → JSON)

Projecte Python amb l'estructura de classe. Només fa servir la llibreria estàndard de Python (3.9 o superior); no cal instal·lar res.

```
1_TASCA_TA04/
├── main.py              programa principal: executa tot el procés
├── requirements.txt     llibreries necessàries (cap, només la llibreria estàndard)
├── README.md            aquest document
├── .gitignore           fitxers que Git no ha de pujar
├── src/
│   ├── calculs.py       CSV → XML, neteja, estadístiques i JSON
│   └── eines.py         validacions i format de colors per consola
├── data/
│   ├── incidencies.csv  dades exportades del formulari
│   ├── incidencies.xml  resultat de la migració (arbre XML)
│   └── incidencies.json informació neta, ja filtrada
├── tests/
│   └── test_main.py     proves que comproven els filtres
└── docs/
    ├── arbre_xml.svg    diagrama de l'arbre XML
    ├── arbre_xml.html   el mateix diagrama, imprimible en PDF
    ├── presentacio.html diapositives de la presentació de 4 minuts
    └── formulari/       scripts que van crear el formulari de Google
```

## Com executar-ho

> **Recomanació:** La millor manera de provar i inspeccionar l'aplicació és obrir la carpeta a **VS Code** i executar el fitxer `main.py` (fent clic al botó "Run Python File" o des de la terminal integrada).

També disposeu de diferents maneres d'execució segons preferiu:

### Opció A (Recomanada · VS Code / Terminal)
Des d'aquesta carpeta (`1_TASCA_TA04`):

```bash
python main.py                         # tot el procés, amb l'informe per pantalla
python -m unittest tests/test_main.py  # proves automàtiques
```

### Opció B (Fitxers `.bat` directes per a Windows)
Si teniu **Python instal·lat directament al sistema (afegit a la variable PATH)**, podeu provar-ho fent directament doble clic sobre els fitxers per lots:
- `executa_pipeline.bat` — Executa tot el procés (`main.py`) i manté la finestra oberta amb l'informe acolorit.
- `executa_tests.bat` — Executa les proves unitàries dels filtres.

`main.py` fa això, en ordre:
1. Llegeix `data/incidencies.csv` i genera `data/incidencies.xml`.
2. Llegeix l'XML i **descarta les dades errònies** (data de l'any 2064, descripció buida, correu invàlid, ID repetit).
3. Mostra un informe per pantalla amb barres de colors: prioritats, equips, aules i estat.
4. Desa a `data/incidencies.json` les incidències netes (3.963 de 4.002).

## Diferència entre dada i informació
- **Dada**: un valor aïllat, com "Aula 305", "Projector" o "2064".
- **Informació**: dades netejades i agrupades que serveixen per decidir, com "les aules amb més avaries" o "el 16 % de les incidències són crítiques".
El filtre de `main.py` és el pas que converteix les dades en informació.

## L'arbre XML
```
incidencies (@origen, @total)
└── incidencia (@id)
    ├── data_registre
    ├── informador:  nom · email · departament
    ├── equip (@codi): tipus · categoria · ubicacio
    ├── descripcio
    ├── prioritat
    ├── data_inici
    ├── operatiu
    └── grau_afectacio
```
El dibuix complet és a `docs/arbre_xml.svg`. Els identificadors (`id`, `codi`) són atributs perquè són metadades; la resta són elements.

## Privadesa (RGPD)
L'XML conté noms i correus. Tota la conversió es fa en local amb Python, sense enviar dades a cap servei d'IA extern.
