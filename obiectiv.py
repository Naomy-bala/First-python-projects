pret_masina=int(input("Cat costa masina dorita (in euro)? "))
economii_lunare=int(input("Cati euro poti pune deoparte pe luna?"))
luni=pret_masina / economii_lunare
ani=round(luni / 12, 1)
print(f"Vei starnge banii in {luni} luni (aproximativ {ani} ani).")
if ani <= 2:
    print("Ritmul tau este excelent! Esti foarte aproape de obiectiv.")
elif ani <= 4:
    print("Plan realist! Daca mai adaugi un proiect freelance, scazi timpul la jumatate.")
else:
    print("Trebuie sa crestem veniturile! Hai sa invatam skill-uri care se platesc bine.")