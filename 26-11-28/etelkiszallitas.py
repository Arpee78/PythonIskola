# Egy ételkiszállítással foglalkozó cég egy napjának a rendelési adatait a rendelesek.txt
# (UTF-8 kódolású) szöveges állományba tároljuk.
# Az állomány első sorában fejléc található, ami megmutatja, milyen adatokat tárolunk, a többi
# sorában egy-egy rendelés adatait találjuk pontosvesszővel elválasztva, időrendi sorban.
# Készítsen programot, amely beolvas az állomány adatait a további feladatok megoldására
# alkalmas adatszerkezetbe!
# • Jelenítse meg mikor volt az utolsó rendelés és melyik címre kellett kiszállítani.
# • Jelenítse meg mennyi volt a napi bevétel.
# • Jelenítse meg hány kézpénzes rendelés volt és ennek mennyi volt az összértéke

rendelesek = []
bevetel = 0
keszpenzes_szama = 0
keszpenzes_osszege = 0
with open("rendelesek.txt", "r", encoding="utf-8") as fileBe:
    next(fileBe)
    for sor in fileBe:
        adatok = sor.strip().split(";")
        ora = int(adatok[0])
        perc = int(adatok[1])
        kozterulet = adatok[2]
        hazszam = adatok[3]
        fizetes_tipus = adatok[4]
        osszeg = int(adatok[5])
        bevetel += osszeg
        if fizetes_tipus == "k":
            keszpenzes_szama += 1
            keszpenzes_osszege += osszeg
        rendelesek.append((ora, perc, kozterulet, hazszam, fizetes_tipus, osszeg))

print(f"Az utolsó rendelés {rendelesek[-1][0]} óra  {rendelesek[-1][1]} perckor volt, az összértéke {rendelesek[-1][5]} Ft, a címe: {rendelesek[-1][2]} {rendelesek[-1][3]}.")
print(f"A mai bevetel: {bevetel}")
print(f"A készpénzes rendelések száma: {keszpenzes_szama}, teljes összege {keszpenzes_osszege}")


