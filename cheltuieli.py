buget = int(input("Ce buget ai azi (in lei)?" )) 
cheltuieli = []
while True:
    suma = int(input("Cat ai cheltuit? (Scrie 0 ca sa opresti):"))
    if suma == 0:
        break
    cheltuieli.append(suma)
total = sum (cheltuieli)
print (f"Ai facut {len(cheltuieli)} plati : {cheltuieli}")
print (f"Total cheltuit azi: {total} lei.")
ramas = buget - total
print(f"Ti-au mai ramas {ramas} lei.")
if ramas <0:
    print("AI depasit bugetul!")
else:
    print("Super, te-ai incadrat bine in buget!")