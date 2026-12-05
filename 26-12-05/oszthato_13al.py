# Készíts programot, mely egy számsorról eldönti, hogy van e benne 13-mal osztható elem. A
# programban készíts függvényt, mely eldönti, szerepel e ilyen érték egy számsorban. A függvény
# paramétere a egy lista legyen, amelyet vizsgálnia kell, visszatérési értéke legyen True, ha van és
# False ,ha nincs benne 13mal osztható szám. A függvény felhasználásával a program számolja meg
# hány ilyen érték szerepel a számsorban. Használd az alábbi számsort a kódban:
# numbers=[661,377,829,483,746,859,290,521,804,809,583,545,224,224,932,837,539,587,112,965]

numbers=[661,377,829,483,746,859,290,521,804,809,583,545,224,224,932,837,539,587,112,965]

def oszthato(szamlista):
    darab = 0
    van = False
    oszthatok = []
    for n in szamlista:
        if n % 13 == 0:
            van = True
            darab += 1
            oszthatok.append(n)
    return van, darab, oszthatok

van, darab, oszthatok = oszthato(numbers)

if van:
    print(f"Van benn 13-al osztható szám, {darab} darab: {oszthatok}")
else:
    print("Nincs benn 13-al osztható szám.")