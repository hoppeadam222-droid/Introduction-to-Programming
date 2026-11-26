from datetime import datetime
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

def add(pridani):
    with open("Zurnal.txt", "a", encoding="utf-8") as file:
            file.write(f"{timestamp} | {pridani}\n")

def vypis():
    with open("Zurnal.txt", "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line:
                print(line)

def search(hledani):
    with open("Zurnal.txt", "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if hledani in line:
                print(line)

vyber = str(input("Pro pridani zadej pridat, pro vypis zadej vypis, pro hledani zadej hledat."))
if vyber == "pridat":
    pridani = str(input("Zadej co chces pridat do deniku: "))
    add(pridani)
elif vyber == "vypis":
    vypis()
elif vyber == "hledat":
    hledani = input("zadejte hledany text")
    search(hledani)
else:
    print("Err: Neplatny pozadavek, restartujte program a vyberte povolenou moznost.")