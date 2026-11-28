# A bike-rent.txt szöveges állomány egy bringa kölcsönző egy hónapjának kölcsönzéseit
# tartalmazza. Az állomány első sora a fejlécet tartalmazza (Bicikli azonosítója, típusa, a hónap
# hányadik napján kölcsönözték ki, hány napra kölcsönözték és egy napi kölcsönzési díj
# mennyibe kerül). Az azt követő sorokban egy-egy kölcsönzés adatai szerepelnek ;-vel
# elválasztva.
# Készíts programot, amely egy listába beolvassa és tárolja a kölcsönzési adatokat.
# Majd az alábbi kérdésekre adjon választ a program:
# • Hány kölcsönzés volt az adott hónapban?
# • Számolja ki mennyi volt az adott hónap bevétele (a bérleti díj egy napra vonatkozik!)
# • Kérjen be egy azonosítót (formátum:AA0000), ha van ilyen azonosító, akkor számolja
# meg hányszor kölcsönözték ki a biciklit és összesen hány napra. Ha nincs, akkor írja
# ki, hogy nincs ilyen bicikli az adatbázisban.

kolcsonzesek = []

with open("bike_rent.txt", "r", encoding="utf-8") as f:
  next(f)
  for sor in f:
    adatok = sor.strip().split(";")
    # Adatok tárolása listában: [azonosító, típus, nap, időtartam, napi díj]
    kolcsonzesek.append(
        [adatok[0], adatok[1], int(adatok[2]), int(adatok[3]), int(adatok[4])]
    )

print(f"E hónapban {len(kolcsonzesek)} kölcsönzés volt.")

# Bevétel számítása: időtartam * napi díj
bevetel = sum(k[3] * k[4] for k in kolcsonzesek)
print(f"E hónapban a bevétel {bevetel} Ft")

keresett = input("Add meg a keresett azonosítót (pl. AA0000): ")
alkalommal = 0
osszes_nap = 0

for k in kolcsonzesek:
  if k[0] == keresett:
    alkalommal += 1
    osszes_nap += k[3]

if alkalommal > 0:
  print(
      f"Ezt a biciklit ({keresett}) {alkalommal} alkalommal és összesen"
      f" {osszes_nap} napra kölcsönözték ki."
  )
else:
  print("Nincs ilyen bicikli az adatbázisban.")