# Készíts programot, mely kiszámolja, hogy egy hitel felvétele után mennyi pénzt kell visszafizetni
# összesen. A felhasználótól kérjük be a hitel összegét, a hitel kamatát. A program eredményként
# írja ki a visszafizetendő összeget, ha további 0,1% ot felszámítanak az ügyintézésre

hitel_osszege = int(input("A felvett hitel összege: "))
hitel_kamata = float(input("A felvett hitel kamata (%): "))

UGYINTEZES_SZAZALEK = 0.1

visszafizetendo = hitel_osszege + hitel_osszege * (hitel_kamata / 100)

ugyintezesi_dij = hitel_osszege * (UGYINTEZES_SZAZALEK / 100)

osszesen = visszafizetendo + ugyintezesi_dij

print(f"A visszafizetendő összeg összesen: {round(osszesen,3)} Ft")