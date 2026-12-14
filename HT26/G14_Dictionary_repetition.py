# Dictionary lagrar värden som key-value pairs (nyckel-värde-par).
# Nycklarna ska vara unika. Värdena kan ha olika datatyper.
character = {
    "namn": "mcelut",
    "level": 100,
    "length": 183,
    "inventory": ["armor", "sword"],
}

# Hämta ett värde genom att ange dess nyckel.
print(character["namn"])
print(character["level"] * 640)
print(character["inventory"][1])

# Nästlade dictionaries
characters = {
    "mcelut": {
        "namn": "mcelut",
        "level": 100,
        "length": 183,
        "inventory": ["armor", "sword"],
    },
    "nilsson": {
        "namn": "nilsson",
        "level": 18,
        "length": 140,
        "inventory": ["tree armor", "wooden sword"],
    },
    "hemph": {
        "namn": "hemph",
        "level": 50,
        "length": 186,
        "inventory": ["macbook pro", "claude subscription"],
    },
}
print(characters["nilsson"]["inventory"][0])

# Ändra värdet för en nyckel som redan finns.
characters["hemph"]["inventory"].append("esp32")
characters["hemph"]["inventory"].remove("claude subscription")
characters["hemph"]["inventory"].append("gemini subscription")

# Kontrollera om en nyckel finns innan du försöker hämta eller ändra den.
svar = input("Vilken karaktär vill du kolla?").lower()
if svar in characters:
    stat = input("Vilken sak vill du kolla?").lower()
    if stat in characters[svar]:
        print(characters[svar][stat])
    else:
        print("Den staten finns ej")

else:
    print("Den karaktären finns inte")
