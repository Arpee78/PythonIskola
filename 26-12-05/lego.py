# Készíts programot, amely a lego_keszletDB.txt szöveges állomány adatait,(amely egy webáruház
# készletét tárolja) felhasználva a következő feladatokat oldja meg.
# A szöveges állomány első sora, a fejlécet tartalmaz
# „Azonosító;Típus;Egységár (Ft);Akció (%);Készlet (db)”
# Az egységár a lego eredeti ára az akció nélkül. Ha egy termékre nincs akció,
# akkor az akció értéke 0.
# Feladatok:
# • Írd a képernyőre, összesen hány darab lego van készleten.
# • Írd a képernyőre azon legok azonosítószámát és típusát, amelyek nincsenek készleten.
# • Írd a képernyőre a legolcsóbb lego adatait, a legolcsóbb ár meghatározásánál vedd
# figyelembe az akciót is (azonosító, típus, ára kedvezménnyel korrigálva)
# • Írd a képernyőre a készlet összértékét a kedvezmények figyelembe vételével.

legok =[]
with open("lego_keszletDB.txt", "r", encoding="utf-8") as lego:
    next(lego)
    for sor in lego:
        adatok = sor.strip().split(";")
        egysegar = int(adatok[2])
        akcio = int(adatok[3])
        akcios_ar  = egysegar * (100 - akcio) / 100
        legok.append((adatok[0], adatok[1], egysegar, akcio, int(adatok[4]), akcios_ar))

keszleten = 0
for l in legok:
    keszleten += l[4]

print(f"Jelenleg {keszleten} legó van készleten.")

nincskeszleten = []
for l in legok:
    if l[4] == 0:
        nincskeszleten.append((l[0], l[1]))

print("Ezek nincsenek készleten: ")
for l in nincskeszleten:
    print(f"   Azonosító: {l[0]}  típus: {l[1]}")

legolcsobb = legok[0]
legolcsobb_ar = legok[0][5]
for l in legok:
    if l[5] < legolcsobb_ar:
        legolcsobb = l
        legolcsobb_ar = l[5]

print("A legolcsóbb legó:")
print(f"  azonosító: {legolcsobb[0]}")
print(f"  típus: {legolcsobb[1]}")
print(f"  egysegár(akció nélkül): {legolcsobb[2]}")
print(f"  akció: {legolcsobb[3]}%")
print(f"  készlet: {legolcsobb[4]}")
print(f"  egységár(akciós): {legolcsobb[5]}")


osszertek = 0
for l in legok:
    osszertek += l[4] * l[5]
print(f"A legók összértéke: {osszertek}")
