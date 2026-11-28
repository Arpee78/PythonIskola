# Készíts programot, amely segítséget nyújt egy forgalomszámlálónak.
# A program megkérdezi a forgalomszámlálót, hogy haszon jármű vagy személy gépjármű haladt e el?
# Válaszként a program ’s’ vagy ’h’ betűt vár attól függően milyen jármű haladt el.
# A programnak akkor lesz vége, ha a forgalomszámláló válaszként a ’0’ karaktert üti le. Ezt követően írja ki a program,
# hogy hány haszon és hány személygépjármű haladt el a forgalomszámláló előtt.

jarmu = input("Milyen jármű haladt el? (s=személy, h= haszon, 0= kilépés): ")
szemely = 0
haszon = 0
while jarmu != "0":
    if jarmu == "s":
        szemely += 1
    elif jarmu == "h":
        haszon += 1
    jarmu = input("Milyen jármű haladt el? (s=személy, h= haszon, 0= kilépés): ")

print(f"{szemely} személyautó és {haszon} haszonjármű haladt el.")
