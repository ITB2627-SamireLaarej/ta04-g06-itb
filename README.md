# TA04 · Gestió d'Incidències TIC i Formats de Dades
> **Institut Tecnològic de Barcelona (ITB) · Curs 2026-2027**  
> **Cicle Formatiu:** ASIX (Administració de Sistemes Informàtics en Xarxa)  
> **Mòdul:** M04 / Llenguatges de Marques  
> **Equip de Treball (Grup G6):**  
> - **Samire Laarej**  
> - **Kevin Aguilar Claure**  
> - **Albert Colomer de Haro**  

---

## 📌 Descripció del Projecte

Solució completa per a la **Tasca TA04**, implementant un pipeline corporatiu complet d'ingesta, depuració, validació i transformació de dades d'incidències tècniques:

**Google Forms / GAS ➔ CSV Estàndard ➔ XML Jeràrquic (UTF-8) ➔ Python Engine ➔ JSON Filtrada**

Processament massiu de més de **4.000 incidències**, garantint el compliment estricte del **RGPD**, l'ús de **formats oberts i sostenibles**, i aplicant filtres de qualitat per convertir dades brutes en informació accionable.

---

## 📁 Estructura del Repositori

- `1_TASCA_TA04/`: Lliurament oficial segons enunciat.
  - `main.py`: Pipeline d'execució en Python.
  - `data/`: Arxius `incidencies.csv`, `incidencies.xml` i `incidencies.json`.
  - `docs/presentacio.html`: Diapositives amb **cronòmetre de 4 minuts** i **injecció en viu**.
  - `docs/formulari/`: Scripts d'automatització **Google Apps Script (.gs)** i enllaços oficials.
- `2_AQUEST_ES_EL_TEU_FLEX/`: Material Extra / Bonus Track.
  - `dashboard.html`: Panell web interactiu i responsive amb gràfics.
  - `incidencies.xsd`: Esquema XSD per a validació formal de contracte.
  - `incidencies.xslt` i `informe.html`: Transformació XSLT a HTML.
  - `validar_xsd.py` i `xpath_shell.py`: Consola interactiva XPath i validador.

---

## ⚡ Com Provar la Presentació i Demo en Viu

1. Obre el fitxer `1_TASCA_TA04/docs/presentacio.html` al teu navegador.
2. **Cronòmetre:** Prem `▶` a la part superior dreta per iniciar el compte enrere de **4 minuts estrictes**.
3. **Demo en Viu (Diapositiva 7):** Introdueix una incidència i prem **`🚀 Injectar Incidència al Pipeline (Live)`** per veure l'alerta interactiva i el processament en temps real.

---

## 🌟 Punts Clau i Rúbrica (Extra Bonus)

1. **Diferència entre Dada i Informació:** Explicada a la Diapositiva 5 (Dada bruta vs Informació contextual
