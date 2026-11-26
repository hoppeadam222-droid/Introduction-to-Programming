pocet_radku = 0
pocet_neprazdnych = 0
pocet_znaku = 0

with open("poznamky.txt", "r", encoding="utf-8") as soubor:
    for radek in soubor:
        pocet_radku += 1

        # Odstranění konce řádku
        text = radek.rstrip("\r\n")

        # Počítání znaků bez konců řádků
        pocet_znaku += len(text)

        # Výpis pouze neprázdných řádků
        if text.strip():
            pocet_neprazdnych += 1
            print(f"{pocet_neprazdnych}. {text}")

print("\n--- Výstup ---")
print(f"Celkový počet řádků: {pocet_radku}")
print(f"Počet neprázdných řádků: {pocet_neprazdnych}")
print(f"Počet znaků bez konců řádků: {pocet_znaku}")