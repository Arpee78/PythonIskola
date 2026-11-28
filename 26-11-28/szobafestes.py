# Készíts programot, amely kiszámolja mennyi festéket kell vásárolni egy szoba kifestéséhez.
# A program kérdezze meg, hány négyzetméternyi felületet kell kifesteni, majd kérdezze meg,
# hogy a használni kívánt festékből hány deci kell egy négyzetméter kifestéséhez.
# Eredményként számolja ki hány liter festéket kell vásárolni, ha plusz 5% rászámolunk a
# mennyiségre és azt felfelé egészre kerekítjük

import math

RÁHAGYÁS_SZÁZALÉK = 5
DL_PER_LITER = 10

terulet_m2 = float(input("Add meg a lefestendő területet (m2): "))
kiadossag_dl = float(input("Mennyi festék kell 1 m2-hez (dl)? "))

# 1. Alap szükséglet literben
alap_liter = (terulet_m2 * kiadossag_dl) / DL_PER_LITER

# 2. Ráhagyás hozzáadása és felfelé kerekítés
szorzo = 1 + (RÁHAGYÁS_SZÁZALÉK / 100)
vasarlando_liter = math.ceil(alap_liter * szorzo)

print(f"{vasarlando_liter} liter festéket kell vásárolni.")