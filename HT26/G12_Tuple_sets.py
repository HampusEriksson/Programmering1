# Lista - [] - mutable = kan modifieras - har index
klasser = ["t26a", "t26b", "t25a", "t25b", "t24a", "t24b"]
klasser.append("t27a")
klasser.remove("t24a")
print(klasser[0])


# Tuple - ( ) - immutable = kan ej modifieras - har index
skolans_position = (47.891, 42.3291)
print(skolans_position[0])


# Sets -mutable = kan modifieras - har inte index - inga dubletter

print("--- 4. MÄNGDLÄRA MED SET ---")
utvecklare_python = {"Anna", "Bo", "Cecilia", "David", "David"}
utvecklare_js = {"Cecilia", "David", "Erik", "Fatima"}

print(f"Kan båda språken (Snitt):       {utvecklare_python & utvecklare_js}")
print(f"Alla utvecklare (Union):        {utvecklare_python | utvecklare_js}")
print(f"Bara Python (Differens):        {utvecklare_python - utvecklare_js}\n")

print(utvecklare_js)

# Ta bort dubletter ur en lista
träd = ["björk", "asp", "ek", "bok", "ek", "bok", "asp", "asp"]
print(träd)
träd = list(set(träd))
träd.sort()
print(träd)
