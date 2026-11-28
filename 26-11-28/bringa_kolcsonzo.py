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

class kolcsonzes:
    def __init__(self, azonosito, tipus, nap, idotartam, napi_dij):
        self.azonosito = azonosito
        self.tipus = tipus
        self.nap = int(nap)
        self.idotartam = int(idotartam)
        self.napi_dij = int(napi_dij)

if __name__ == "__main__":
    kolcsonzesek = []
    with open("bike_rent.txt","r", encoding="utf-8") as fileBe:
        next(fileBe)
        for sor in fileBe:
            adatok = sor.strip().split(";")
            kolcsonzesek.append(kolcsonzes(adatok[0], adatok[1], adatok[2], adatok[3], adatok[4]))

    print(f"E hónapban {len(kolcsonzesek)} kölcsönzés volt.")

    bevetel = 0
    for kolcsonzes in kolcsonzesek:
        bevetel += kolcsonzes.napi_dij * kolcsonzes.idotartam
    print(f"E hónapban a bevétel {bevetel} Ft")

    keresett_azonosito = input("Add meg a keresett azonosítót: ")
    napra = 0
    alkalommal = 0
    for kolcsonzes in kolcsonzesek:
        if kolcsonzes.azonosito == keresett_azonosito:
            alkalommal += 1
            napra += kolcsonzes.idotartam

    if alkalommal > 0:
        print(
            f"Ezt a biciklit ({keresett_azonosito}) {alkalommal} alkalommal és összesen"
            f" {napra} napra kölcsönözték ki."
        )
    else:
        print("Nincs ilyen bicikli az adatbázisban.")