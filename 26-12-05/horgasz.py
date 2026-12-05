# Készíts programot, amely a fogasi_naploDB.txt szöveges állomány adatait,(amely horgász egy
# éves fogási adatait tartalmazza) felhasználva a következő feladatokat oldja meg.
# A szöveges állomány első sora, a fejlécet tartalmaz
# Dátum; Idő; Halfaj; Súly
# Egy nap több fogás is rögzíthető a darabkorlátozások szabályai mellett. Az adatok időrendben
# szerepelnek az állományban.
# Feladatok:
# • Írd a képernyőre az adott esztendő utolsó fogásának adatait (Halfaj, súly, és a dátum)
# • Írd a képernyőre összesen hány kilogramm halat fogott a horgász az adott évben
# • Írd a képernyőre mikor fogta az évben a legnagyobb pontyot.
# • Írd a képernyőre, hogy az adott évben hány nap rögzített fogást a horgász (vedd figyelembe,
# hogy egy nap több fogás is rögzíthető)

with open("fogasi_naploDB.txt", "r", encoding="utf-8") as fileBe:
    naplo = []
    next(fileBe)
    for sor in fileBe:
        adatok = sor.strip().split(";")
        datum = adatok[0]
        ido =  adatok[1]
        halfaj =  adatok[2]
        suly = float(adatok[3])
        naplo.append((datum, ido, halfaj, suly))

print("Az utolso fogás:")
print(f"  Dátum: {naplo[-1][0]}")
print(f"  Idő: {naplo[-1][1]}")
print(f"  Halfaj: {naplo[-1][2]}")
print(f"  Súly: {naplo[-1][3]}")

osszsuly = 0
for f in naplo:
    osszsuly += f[3]

print(f"Az idén fogott halak összsúlya: {round(osszsuly)} Kg")

pontyok = []
for f in naplo:
    if f[2] == "ponty":
        pontyok.append(f)

if len(pontyok) > 0:
    legnagyobb_ponty = pontyok[0]
    for f in pontyok:
        if f[3] > legnagyobb_ponty[3]:
            legnagyobb_ponty = f

    print("A legnagyobb ponty:")
    print(f" Dátum: {legnagyobb_ponty[0]}")
    print(f" Idő: {legnagyobb_ponty[1]}")
    print(f" Súly: {legnagyobb_ponty[3]}")

napok = set()
for f in naplo:
    napok.add(f[0])

print(f"Az idei évben {len(napok)} nap rögzített fogást.")


