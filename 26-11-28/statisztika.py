# Készíts programot, amely statisztikát számol többször feldobott érme eredményéről. Kérje be
# a felhasználótól, hányszor szeretné feldobni az érmét. A program annyiszor generáljon egy
# véletlen feldobást (fej/ írás), majd eredményként számolja ki, hogy hány százalékban volt fej
# illetve írás a feldobás eredménye. (ha egy változónak két féle erdeménye lehet fej vagy írás,
# akkor logikai típust érdemes használni, ahol eldöntjük melyik érték felel meg a true vagy false
# értéknek)

import random

hanyszor = int(input("Hányszor akarod feldobni az érmét? "))

dobasok = []

# for i in range(0, hanyszor):
while len(dobasok) != hanyszor:
    veletlen = random.choice([True, False])
    # veletlen = random.randint(0, 1)
    dobasok.append(veletlen)


amikor_igaz = 0
amikor_hamis = 0

for v in dobasok:
    if v == True:
        amikor_igaz += 1
    else:
        amikor_hamis += 1

print(f"Fej(igaz) dobás volt {round(amikor_igaz/len(dobasok)*100)}%-ban.")
print(f"Írás(hamis) dobás volt {round(amikor_hamis/len(dobasok)*100)}%-ban.")

print(len(dobasok))
