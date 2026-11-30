# Dåligt sätt
pokemon = ["Abra", "Bulbasaur", "Charmander"]
attacks = ["teleport", "flowers", "fire"]

# Users
# Skapa dictionary
# Key-value pair
users = {
    "Albert": "digsam",
    "Bea": "natur",
    "Calle": "ekonomi",
    "Dante": "teknik",
    "Edrina": "sam",
}


print(users["Albert"])

# Lägg till key-value pair

namn = input("Vad heter eleven?")
klass = input("Vilken klass går eleven i?")

users[namn] = klass

namn = input("Vad heter eleven?")
ny_klass = input("Vilken klass ska eleven flytta till?")

if namn in users.keys():
    if ny_klass in users.values():
        users[namn] = ny_klass
        print("Flytt fixad")
    else:
        print("Den klassen finns inte")
else:
    print("Eleven finns inte")

# loopa igenom dictionary
for elev in users.values():
    print(elev)
for elev, klass in users.items():
    print(f"{elev} : {klass}")
# Ta bort - del
elev_remove = input("Vem ska relegeras?")

if elev_remove in users:
    del users[elev_remove]

print(users.keys())


# Räkna händelser
import random

counts = {0: 0, 1: 0}
for _ in range(100000):
    coin = random.randint(0, 1)
    counts[coin] += 1

print(counts)
