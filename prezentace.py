
# Ukázkový slovník
student = {
    "jmeno": "Martin",
    "vek": 20,
    "obor": "IT",
    "rocnik": 2
}

print("1. PŘÍSTUP POMOCÍ HRANATÝCH ZÁVOREK []")

# Pokud klíč existuje, získáme jeho hodnotu
print(student["jmeno"])
print(student["vek"])

#print(student["vyska"])

# Pokud klíč neexistuje, program vyvolá KeyError
# print(student["adresa"])


print("\n2. PŘÍSTUP POMOCÍ METODY .get()")

# Pokud klíč existuje, získáme jeho hodnotu
print(student.get("jmeno"))

# Pokud klíč neexistuje, vrátí None
print(student.get("adresa"))

# Můžeme nastavit vlastní náhradní hodnotu
print(student.get("adresa", "Adresa není zadána"))


print("\n3. PRAKTICKÉ POUŽITÍ")

# Příklad: výpis údajů, které nemusí být vždy vyplněné
telefon = student.get("telefon", "Telefon není uveden")
print(telefon)

# Pomocí hranatých závorek můžeme hodnotu také změnit
student["vek"] = 21
print(student["vek"])

# Pomocí hranatých závorek můžeme přidat nový klíč
student["telefon"] = "123 456 789"
print("Telefon:", student["telefon"])


print("\n4. OŠETŘENÍ CHYBY POMOCÍ TRY/EXCEPT")

# Hranaté závorky lze použít i tehdy,
# když chceme chybějící klíč řešit samostatně.
try:
    print(student["adresa"])
except KeyError:
    print("Požadovaný klíč ve slovníku neexistuje.")
