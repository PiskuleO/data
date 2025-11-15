#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Program pro načítání a strukturovaný výpis dat z JSON souboru

Autor: Piskule
Datum: 2025-11-15
Úkol: Práce s daty - JSON formát
"""

import json
import os
from pathlib import Path


def nacti_json_soubor(cesta_k_souboru):
    """
    Načte data z JSON souboru
    
    Args:
        cesta_k_souboru (str): Cesta k JSON souboru
        
    Returns:
        dict: Data načtená z JSON souboru
        
    Raises:
        FileNotFoundError: Pokud soubor neexistuje
        json.JSONDecodeError: Pokud soubor není validní JSON
    """
    try:
        with open(cesta_k_souboru, 'r', encoding='utf-8') as soubor:
            data = json.load(soubor)
        print(f"✓ Úspěšně načteno z: {cesta_k_souboru}\n")
        return data
    except FileNotFoundError:
        print(f"✗ Chyba: Soubor '{cesta_k_souboru}' nebyl nalezen!")
        raise
    except json.JSONDecodeError as e:
        print(f"✗ Chyba: Soubor není validní JSON! {e}")
        raise
    except Exception as e:
        print(f"✗ Neočekávaná chyba: {e}")
        raise


def vypis_zakladni_info(data):
    """Vypíše základní informace o datech"""
    print("=" * 70)
    print("ZÁKLADNÍ INFORMACE")
    print("=" * 70)
    print(f"Školní rok:      {data.get('skolni_rok', 'N/A')}")
    print(f"Třída:           {data.get('trida', 'N/A')}")
    print(f"Počet studentů:  {data.get('pocet_studentu', 0)}")
    print()


def vypis_studenty(studenti):
    """Vypíše informace o studentech strukturovaně"""
    print("=" * 70)
    print("SEZNAM STUDENTŮ")
    print("=" * 70)
    
    for student in studenti:
        print(f"\n┌─ Student ID: {student['id']} {'[AKTIVNÍ]' if student['aktivni'] else '[NEAKTIVNÍ]'}")
        print(f"│  Jméno:      {student['jmeno']} {student['prijmeni']}")
        print(f"│  Věk:        {student['vek']} let")
        print(f"│  Email:      {student['email']}")
        
        # Výpis známek
        print(f"│  Známky:")
        for predmet, znamka in student['znamky'].items():
            print(f"│    • {predmet.replace('_', ' ').title()}: {znamka}")
        
        # Průměrná známka
        prumer = sum(student['znamky'].values()) / len(student['znamky'])
        print(f"│  Průměr:     {prumer:.2f}")
        
        # Projekty
        print(f"│  Projekty ({len(student['projekty'])}):")
        for projekt in student['projekty']:
            print(f"│    • {projekt}")
        print(f"└{'─' * 68}")


def vypis_predmety(predmety):
    """Vypíše informace o předmětech"""
    print("\n" + "=" * 70)
    print("SEZNAM PŘEDMĚTŮ")
    print("=" * 70)
    
    celkove_hodiny = 0
    for predmet in predmety:
        print(f"\n• {predmet['kod']} - {predmet['nazev']}")
        print(f"  Vyučující:      {predmet['vyucujici']}")
        print(f"  Hodin týdně:    {predmet['hodiny_tydne']}")
        celkove_hodiny += predmet['hodiny_tydne']
    
    print(f"\n{'─' * 70}")
    print(f"Celkem hodin týdně: {celkove_hodiny}")


def vypis_statistiky(studenti):
    """Vypíše statistiky o studentech"""
    print("\n" + "=" * 70)
    print("STATISTIKY")
    print("=" * 70)
    
    # Aktivní studenti
    aktivni = sum(1 for s in studenti if s['aktivni'])
    print(f"Aktivní studenti:    {aktivni}/{len(studenti)}")
    
    # Průměrný věk
    prumerny_vek = sum(s['vek'] for s in studenti) / len(studenti)
    print(f"Průměrný věk:        {prumerny_vek:.1f} let")
    
    # Nejlepší průměr
    prumery = []
    for student in studenti:
        prumer = sum(student['znamky'].values()) / len(student['znamky'])
        prumery.append((student['jmeno'], student['prijmeni'], prumer))
    
    prumery.sort(key=lambda x: x[2])
    nejlepsi = prumery[0]
    print(f"Nejlepší student:    {nejlepsi[0]} {nejlepsi[1]} (průměr {nejlepsi[2]:.2f})")
    
    # Celkový počet projektů
    pocet_projektu = sum(len(s['projekty']) for s in studenti)
    print(f"Celkem projektů:     {pocet_projektu}")
    
    # Průměr projektů na studenta
    prumer_projektu = pocet_projektu / len(studenti)
    print(f"Průměr proj./stud.:  {prumer_projektu:.1f}")


def vypis_metadata(metadata):
    """Vypíše metadata o souboru"""
    print("\n" + "=" * 70)
    print("METADATA")
    print("=" * 70)
    print(f"Vytvořeno:  {metadata.get('vytvoreno', 'N/A')}")
    print(f"Verze:      {metadata.get('verze', 'N/A')}")
    print(f"Autor:      {metadata.get('autor', 'N/A')}")


def uloz_json_priklady():
    """Ukáže příklady uložení dat do JSON"""
    print("\n" + "=" * 70)
    print("PŘÍKLAD: ULOŽENÍ DAT DO JSON")
    print("=" * 70)
    
    # Příklad nových dat
    nova_data = {
        "student": {
            "jmeno": "Karel",
            "prijmeni": "Nový",
            "vek": 21
        }
    }
    
    # Uložení do souboru
    output_cesta = "f:\\Users\\pisku\\Desktop\\VOS-Python\\Data\\priklad_output.json"
    
    try:
        with open(output_cesta, 'w', encoding='utf-8') as soubor:
            json.dump(nova_data, soubor, ensure_ascii=False, indent=2)
        print(f"✓ Příklad dat uložen do: {output_cesta}")
        
        # Výpis obsahu
        print("\nObsah souboru:")
        print(json.dumps(nova_data, ensure_ascii=False, indent=2))
        
    except Exception as e:
        print(f"✗ Chyba při ukládání: {e}")


def main():
    """Hlavní funkce programu"""
    print("\n" + "=" * 70)
    print("PROGRAM PRO PRÁCI S JSON DATY")
    print("Autor: Piskule")
    print("=" * 70)
    print()
    
    # Cesta k JSON souboru
    cesta_json = "f:\\Users\\pisku\\Desktop\\VOS-Python\\Data\\studenti.json"
    
    # Kontrola existence souboru
    if not os.path.exists(cesta_json):
        print(f"✗ Soubor '{cesta_json}' neexistuje!")
        print("  Vytvořte JSON soubor se strukturovanými daty.")
        return
    
    try:
        # Načtení dat
        data = nacti_json_soubor(cesta_json)
        
        # Strukturovaný výpis dat
        vypis_zakladni_info(data)
        
        if 'studenti' in data:
            vypis_studenty(data['studenti'])
            vypis_statistiky(data['studenti'])
        
        if 'predmety' in data:
            vypis_predmety(data['predmety'])
        
        if 'metadata' in data:
            vypis_metadata(data['metadata'])
        
        # Ukázka práce s JSON
        uloz_json_priklady()
        
        print("\n" + "=" * 70)
        print("✓ PROGRAM ÚSPĚŠNĚ DOKONČEN")
        print("=" * 70)
        
    except Exception as e:
        print(f"\n✗ Program skončil s chybou: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
