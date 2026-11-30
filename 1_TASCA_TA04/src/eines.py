"""
Mòdul d'utilitats i eines auxiliars (eines.py)
TA04 · Grup G6 · Institut Tecnològic de Barcelona
"""
import re
import os
import sys

# Força UTF-8 a la sortida perquè els caràcters gràfics funcionin en qualsevol consola
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# Format ANSI per terminal interactiva
if os.name == 'nt':
    os.system('')  # Habilita colors ANSI a Windows

R = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"

COLOR_PRIO = {
    "Crítica": RED,
    "CrÃtica": RED,
    "Alta": YELLOW,
    "Mitjana": BLUE,
    "Baixa": GREEN
}

EMAIL_REGEX = re.compile(r"^[\w.+-]+@[\w-]+\.[\w.]+$")

def titol_seccio(text: str):
    """Imprimeix una capçalera estilitzada amb requadre."""
    ample = 66
    print(f"\n{BOLD}{CYAN}╔{'═' * ample}╗")
    print(f"║  {text:<{ample-2}}║")
    print(f"╚{'═' * ample}╝{R}")

def barra_progres(valor: int, maxim: int, ample: int = 26, color: str = BLUE) -> str:
    """Genera una barra gràfica de progrés per consola."""
    plens = round((valor / maxim) * ample) if maxim > 0 else 0
    return f"{color}{'█' * plens}{DIM}{'░' * (ample - plens)}{R}"

def valida_incidencia(inc: dict, ids_vistos: set) -> tuple:
    """
    Valida les dades brutes de la incidència i retorna (es_valida: bool, motiu: str).
    Aplica regles de qualitat: descarta dates futures (ex: 2064), descripcions buides o emails falsos.
    """
    if not inc.get("id"):
        return False, "ID inexistent"
    if inc["id"] in ids_vistos:
        return False, "ID duplicat"
    
    # Comprovació d'anomalia temporal (any 2064 detectat a formularis)
    data_inici = inc.get("data_inici", "")
    data_reg = inc.get("data_registre", "")
    if "2064" in data_inici or "2064" in data_reg:
        return False, "Anomalia temporal (Any 2064)"
    
    # Descripció buida
    desc = inc.get("descripcio", "").strip()
    if not desc:
        return False, "Descripció del problema buida"
    
    # Format correu electrònic
    email = inc.get("email", "").strip()
    if email and not EMAIL_REGEX.match(email):
        return False, "Format correu electrònic invàlid"
    
    return True, "Vàlida"