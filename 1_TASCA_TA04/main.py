#!/usr/bin/env python3
"""
TA04 · Gestió Integral d'Incidències TIC
Mòduls 0373 · Llenguatges de Marques · Institut Tecnològic de Barcelona
Grup G6: Kevin Aguilar, Samire Laarej, Albert Colomer (Curs 26/27)

Programa principal (main.py): Orquestració del cicle de vida de les dades:
CSV -> XML -> Processament & Filtratge -> Informe per Pantalla -> JSON
"""
import sys
from pathlib import Path
from src.calculs import (
    csv_a_xml, llegeix_xml, neteja_dades,
    generar_informe_estadistic, emmagatzemar_json
)
from src.eines import titol_seccio, GREEN, CYAN, BOLD, R

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

CSV_FILE = DATA_DIR / "incidencies.csv"
XML_FILE = DATA_DIR / "incidencies.xml"
JSON_FILE = DATA_DIR / "incidencies.json"

def main():
    titol_seccio("🚀 INICIANT PIPELINE TA04 · GRUP G6 (ITB)")
    
    # 1. Comprovació d'existència de dades d'origen
    if not CSV_FILE.exists():
        sys.exit(f"Error: No s'ha trobat el fitxer d'origen {CSV_FILE}")
    
    # 2. Migració CSV a XML
    print(f"{CYAN}→ Pas 1: Migrant {CSV_FILE.name} a format XML jeràrquic...{R}")
    total_xml = csv_a_xml(CSV_FILE, XML_FILE)
    print(f"{GREEN}✔ Document {XML_FILE.name} generat correctament ({total_xml} elements).{R}")
    
    # 3. Lectura de l'XML
    print(f"{CYAN}→ Pas 2: Processant i validant arbre XML...{R}")
    brutes = list(llegeix_xml(XML_FILE))
    
    # 4. Neteja de dades i filtratge d'anomalies (Dada vs Informació)
    valides, descarts = neteja_dades(brutes)
    
    # 5. Visualització d'estadístiques amb colors i barres
    generar_informe_estadistic(valides, descarts, len(brutes))
    
    # 6. Persistència de la informació neta en format JSON
    print(f"\n{CYAN}→ Pas 3: Emmagatzematge en JSON...{R}")
    emmagatzemar_json(valides, JSON_FILE, mode_interactiu=False)
    
    print(f"\n{BOLD}{GREEN}✨ Procés finalitzat amb èxit! Tots els lliurables estan preparats.{R}\n")

if __name__ == "__main__":
    main()