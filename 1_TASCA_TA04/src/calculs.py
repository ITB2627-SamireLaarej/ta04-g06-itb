"""
Mòdul de càlculs i tractament estadístic (calculs.py)
TA04 · Grup G6 · Institut Tecnològic de Barcelona
"""
import csv
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter
from src.eines import (
    titol_seccio, barra_progres, valida_incidencia,
    BOLD, R, DIM, GREEN, RED, YELLOW, BLUE, MAGENTA, CYAN, COLOR_PRIO
)

def csv_a_xml(path_csv: Path, path_xml: Path) -> int:
    """
    Converteix el fitxer CSV tabular en un document XML jeràrquic i semàntic.
    Garanteix compliment RGPD en fer el processament en local.
    """
    arrel = ET.Element("incidencies", {"origen": path_csv.name})
    
    with path_csv.open(encoding="utf-8-sig", newline="") as f:
        lector = csv.DictReader(f)
        total = 0
        for fila in lector:
            inc_id = fila.get("ID") or f"INC-{total+1:05d}"
            inc = ET.SubElement(arrel, "incidencia", {"id": inc_id})
            
            ET.SubElement(inc, "data_registre").text = fila.get("Timestamp", "")
            
            info = ET.SubElement(inc, "informador")
            ET.SubElement(info, "nom").text = fila.get("Nom i cognoms", "")
            ET.SubElement(info, "email").text = fila.get("Correu electrònic", "")
            ET.SubElement(info, "departament").text = fila.get("Departament", "")
            
            codi = fila.get("Codi d'inventari de l'equip", "")
            eq = ET.SubElement(inc, "equip", {"codi": codi})
            ET.SubElement(eq, "tipus").text = fila.get("Tipus d'equip", "")
            ET.SubElement(eq, "categoria").text = fila.get("Categoria", "")
            ET.SubElement(eq, "ubicacio").text = fila.get("Ubicació de l'equip", "")
            
            ET.SubElement(inc, "descripcio").text = fila.get("Descripció del problema", "")
            ET.SubElement(inc, "prioritat").text = fila.get("Prioritat", "")
            ET.SubElement(inc, "data_inici").text = fila.get("Quan va començar el problema?", "")
            ET.SubElement(inc, "operatiu").text = fila.get("L'equip es pot continuar fent servir?", "")
            ET.SubElement(inc, "grau_afectacio").text = fila.get("Grau d'afectació a la classe / feina", "")
            
            total += 1

    arrel.set("total", str(total))
    arbre = ET.ElementTree(arrel)
    ET.indent(arbre, space="  ")
    arbre.write(path_xml, encoding="utf-8", xml_declaration=True)
    return total

def llegeix_xml(path_xml: Path):
    """Llegeix el fitxer XML i retorna les incidències en format diccionari."""
    arrel = ET.parse(path_xml).getroot()
    for inc in arrel.iter("incidencia"):
        eq_node = inc.find("equip")
        yield {
            "id": inc.get("id"),
            "data_registre": (inc.findtext("data_registre") or "").strip(),
            "nom": (inc.findtext("informador/nom") or "").strip(),
            "email": (inc.findtext("informador/email") or "").strip(),
            "departament": (inc.findtext("informador/departament") or "").strip(),
            "codi_equip": eq_node.get("codi") if eq_node is not None else "",
            "tipus_equip": (inc.findtext("equip/tipus") or "").strip(),
            "categoria": (inc.findtext("equip/categoria") or "").strip(),
            "ubicacio": (inc.findtext("equip/ubicacio") or "").strip(),
            "descripcio": (inc.findtext("descripcio") or "").strip(),
            "prioritat": (inc.findtext("prioritat") or "").strip(),
            "data_inici": (inc.findtext("data_inici") or "").strip(),
            "operatiu": (inc.findtext("operatiu") or "").strip(),
            "grau_afectacio": (inc.findtext("grau_afectacio") or "").strip(),
        }

def neteja_dades(llista_incidencies: list) -> tuple:
    """Separa incidències vàlides de registres descartats (Dades vs Informació)."""
    valides, descarts, vistos = [], Counter(), set()
    for inc in llista_incidencies:
        ok, motiu = valida_incidencia(inc, vistos)
        if not ok:
            descarts[motiu] += 1
            continue
        vistos.add(inc["id"])
        valides.append(inc)
    return valides, descarts

def generar_informe_estadistic(valides: list, descarts: Counter, total_brut: int):
    """Genera l'informe estadístic complet amb format gràfic per pantalla."""
    total = len(valides)
    titol_seccio("📊  INFORME D'INTEL·LIGÈNCIA D'INCIDÈNCIES TIC  ·  ITB")
    print(f"  Total registres analitzats : {BOLD}{total_brut}{R}")
    print(f"  Registres informatius nets : {GREEN}{BOLD}{total}{R} ({total/total_brut:.1%})")
    print(f"  Dades descartades (filtrades) : {RED}{BOLD}{total_brut - total}{R}")
    
    for motiu, n in descarts.most_common():
        print(f"    {RED}✘ {motiu:<30} : {n:>4}{R}")

    titol_seccio("🚦  DISTRIBUCIÓ PER PRIORITAT")
    c_prio = Counter(i["prioritat"] for i in valides)
    max_prio = max(c_prio.values()) if c_prio else 1
    for p, n in c_prio.most_common():
        c = COLOR_PRIO.get(p, BLUE)
        print(f"  {p:<15} {barra_progres(n, max_prio, 28, c)} {BOLD}{n:>5}{R} {DIM}({n/total:5.1%}){R}")

    titol_seccio("🖥️   TOP EQUIPAMENT AVARIAT")
    c_eq = Counter(i["tipus_equip"] for i in valides)
    max_eq = max(c_eq.values()) if c_eq else 1
    for eq, n in c_eq.most_common(6):
        print(f"  {eq:<18} {barra_progres(n, max_eq, 25, CYAN)} {BOLD}{n:>5}{R} {DIM}({n/total:5.1%}){R}")

    titol_seccio("📍  TOP 5 AULES AMB MÉS INCIDÈNCIES")
    for pos, (u, n) in enumerate(Counter(i["ubicacio"] for i in valides).most_common(5), 1):
        print(f"  {BOLD}{pos}.{R} {u:<22} {CYAN}{BOLD}{n:>4}{R} incidències")

    titol_seccio("⚙️   ESTAT OPERATIU DE L'EQUIP")
    c_op = Counter(i["operatiu"] for i in valides)
    max_op = max(c_op.values()) if c_op else 1
    for op, n in c_op.most_common():
        color = RED if "No" in op else (YELLOW if "dificultats" in op else GREEN)
        print(f"  {op:<25} {barra_progres(n, max_op, 22, color)} {BOLD}{n:>5}{R} {DIM}({n/total:5.1%}){R}")

def emmagatzemar_json(valides: list, path_json: Path, mode_interactiu: bool = True):
    """Emmagatzema les dades netejades en format JSON estructurat."""
    if path_json.exists() and mode_interactiu:
        print(f"\n{YELLOW}El fitxer {path_json.name} ja existeix.{R}")
        print("  [1] Sobreescriure'l completament")
        print("  [2] Afegir noves incidències (evitant duplicats per ID)")
        print("  [3] Mantenir l'actual")
        opcio = input("Tria una opció (1/2/3): ").strip()
        if opcio == "1":
            dades_finals = valides
        elif opcio == "2":
            with path_json.open(encoding="utf-8") as f:
                dades_existents = json.load(f)
            ids_existents = {i["id"] for i in dades_existents}
            noves = [i for i in valides if i["id"] not in ids_existents]
            dades_finals = dades_existents + noves
            print(f"  {GREEN}+{len(noves)} noves incidències afegides.{R}")
        else:
            print("  Operació cancel·lada.")
            return
    else:
        dades_finals = valides

    # Estructura jeràrquica neta per a JSON
    llista_neta = []
    for inc in dades_finals:
        llista_neta.append({
            "id": inc["id"],
            "data_registre": inc["data_registre"],
            "informador": {
                "nom": inc["nom"],
                "email": inc["email"],
                "departament": inc["departament"]
            },
            "equip": {
                "codi": inc["codi_equip"],
                "tipus": inc["tipus_equip"],
                "categoria": inc["categoria"],
                "ubicacio": inc["ubicacio"]
            },
            "descripcio": inc["descripcio"],
            "prioritat": inc["prioritat"],
            "data_inici": inc["data_inici"],
            "operatiu": inc["operatiu"],
            "grau_afectacio": inc["grau_afectacio"]
        })

    with path_json.open("w", encoding="utf-8") as f:
        json.dump(llista_neta, f, ensure_ascii=False, indent=2)
    print(f"\n{GREEN}✔ {len(llista_neta)} incidències guardades amb èxit a {path_json.name}{R}")