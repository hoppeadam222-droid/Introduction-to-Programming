
import json
import csv

books = [
    {"title": "Duna", "author": "Frank Herbert", "year": 1965, "available": True},
    {"title": "1984", "author": "George Orwell", "year": 1949, "available": False},
    {"title": "R.U.R.", "author": "Karel Čapek", "year": 1920, "available": True},
]

with open("books.json", "w", encoding="utf-8") as file:
    json.dump(books, file, ensure_ascii=False, indent=4)

with open("books.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["title", "author", "year", "available"])
    writer.writeheader()
    writer.writerows(books)

with open("books.json", "r", encoding="utf-8") as file:
    loaded_json = json.load(file)

with open("books.csv", "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    loaded_csv = list(reader)

print("Data načtená z JSON:")
print(loaded_json)

print("\nData načtená z CSV:")
print(loaded_csv)
