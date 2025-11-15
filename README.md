# Práce s JSON daty - Python

## 📋 Zadání

Načíst a vypsat do konzole data ze souboru ve vylosovaném formátu.

**Vylosovaný formát:** JSON

## 👤 Autor

**Piskule**  
Datum: 15.11.2025  
Úkol: Lekce práce s daty

## 📂 Struktura projektu

```
Data/
├── studenti.json          # Připravený JSON soubor s daty
├── json_reader.py         # Program pro čtení a výpis dat
├── priklad_output.json    # Výstupní soubor (vygenerovaný)
└── README.md              # Tato dokumentace
```

## 📝 Popis

### Soubor: `studenti.json`

Strukturovaný JSON soubor obsahující informace o:

- Školním roce a třídě
- 5 studentech (jméno, věk, email, známky, projekty)
- 4 předmětech
- Metadata souboru

### Program: `json_reader.py`

Python program, který:

1. **Načítá** data z JSON souboru pomocí modulu `json`
2. **Strukturovaně vypisuje** všechna data do konzole
3. **Počítá statistiky** (průměry, nejlepší student, atd.)
4. **Demonstrativně ukládá** nová data do JSON

## 🚀 Použití

### Spuštění programu

```powershell
python json_reader.py
```

### Požadavky

- Python 3.x
- Modul `json` (součást standardní knihovny)

## 📊 Funkce programu

### 1. Načítání dat

```python
def nacti_json_soubor(cesta_k_souboru):
    with open(cesta_k_souboru, 'r', encoding='utf-8') as soubor:
        data = json.load(soubor)
    return data
```

### 2. Strukturovaný výpis

Program vypíše:

- ✅ Základní informace (školní rok, třída, počet studentů)
- ✅ Detailní seznam studentů s kartičkami
- ✅ Známky a průměr každého studenta
- ✅ Projekty každého studenta
- ✅ Seznam předmětů s vyučujícími
- ✅ Statistiky (aktivní studenti, průměrný věk, nejlepší student)
- ✅ Metadata souboru

### 3. Statistiky

Program automaticky počítá:

- Počet aktivních studentů
- Průměrný věk
- Nejlepšího studenta podle průměru známek
- Celkový počet projektů
- Průměr projektů na studenta
- Celkový počet hodin výuky týdně

### 4. Ukázka ukládání

Program také demonstruje uložení nových dat do JSON:

```python
with open(output_cesta, 'w', encoding='utf-8') as soubor:
    json.dump(nova_data, soubor, ensure_ascii=False, indent=2)
```

## 🎯 Splněné požadavky

### ✅ Příprava souboru

- Vytvořen `studenti.json` s komplexními strukturovanými daty
- Data obsahují vnořené objekty a pole
- Použito UTF-8 kódování pro česká diakritická znaménka

### ✅ Použití vhodné knihovny

- Použit modul `json` z Python standardní knihovny
- Funkce `json.load()` pro načítání
- Funkce `json.dump()` pro ukládání

### ✅ Otevření a načtení dat

- Bezpečné otevření souboru s encoding='utf-8'
- Ošetření výjimek (FileNotFoundError, JSONDecodeError)
- Kontrola existence souboru před načtením

### ✅ Strukturovaný výpis

- Hierarchický výpis s odrážkami a rámečky
- Přehledné zobrazení vnořených struktur
- Formátování čísel (průměry na 2 desetinná místa)
- Barevné rozlišení stavů ([AKTIVNÍ]/[NEAKTIVNÍ])
- Separátory pro lepší čitelnost

## 📋 Výstup programu

Program vypíše strukturovaná data v tomto formátu:

```
======================================================================
ZÁKLADNÍ INFORMACE
======================================================================
Školní rok:      2024/2025
Třída:           AIT2023
Počet studentů:  5

======================================================================
SEZNAM STUDENTŮ
======================================================================

┌─ Student ID: 1 [AKTIVNÍ]
│  Jméno:      Jan Novák
│  Věk:        20 let
│  Email:      jan.novak@student.cz
│  Známky:
│    • Programovani: 1
│    • Databaze: 2
│    • Testovani: 1
│    • Sitove Technologie: 2
│  Průměr:     1.50
│  Projekty (2):
│    • Kalkulačka
│    • Databázový systém
└────────────────────────────────────────────────────────────────────

[... další studenti ...]

======================================================================
STATISTIKY
======================================================================
Aktivní studenti:    4/5
Průměrný věk:        20.4 let
Nejlepší student:    Marie Černá (průměr 1.00)
Celkem projektů:     11
Průměr proj./stud.:  2.2
```

## 🔧 Technické detaily

### Struktura JSON dat

```json
{
  "skolni_rok": "2024/2025",
  "studenti": [
    {
      "id": 1,
      "jmeno": "Jan",
      "znamky": {
        "programovani": 1
      },
      "projekty": ["Kalkulačka"]
    }
  ],
  "predmety": [...],
  "metadata": {...}
}
```

### Použité Python funkce

- `json.load()` - načtení z souboru
- `json.dump()` - uložení do souboru
- `json.dumps()` - převod na string
- `open()` s context managerem
- Exception handling

### Ošetření chyb

✅ FileNotFoundError - soubor neexistuje  
✅ JSONDecodeError - nevalidní JSON  
✅ Obecné výjimky

## 💡 Rozšíření

Program lze snadno rozšířit o:

- Filtrování studentů podle kritérií
- Export statistik do CSV
- Interaktivní menu pro výběr výpisu
- Validaci JSON schématu
- Vyhledávání studentů

## 📚 Dokumentace

### Modul json

Dokumentace: https://docs.python.org/3/library/json.html

**Hlavní funkce:**

- `json.load(fp)` - načte JSON ze souboru
- `json.loads(s)` - načte JSON ze stringu
- `json.dump(obj, fp)` - uloží do souboru
- `json.dumps(obj)` - převede na string

**Parametry:**

- `ensure_ascii=False` - povolí UTF-8 znaky
- `indent=2` - odsazení pro čitelnost
- `encoding='utf-8'` - správné kódování

## ✅ Závěr

Program úspěšně demonstruje:

- ✅ Načítání JSON dat
- ✅ Strukturovaný výpis komplexních dat
- ✅ Práci s vnořenými strukturami
- ✅ Výpočet statistik z dat
- ✅ Ošetření chyb
- ✅ Ukládání dat zpět do JSON

Všechny požadavky zadání byly splněny.
