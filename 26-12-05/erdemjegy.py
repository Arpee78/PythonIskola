# Készíts programot, mely meghatározza, hogy a tanuló adott tantárgyból milyen átlagot ért el,
# illetve ez alapján milyen évvégi jegyet kap. A jegyeket az alábbi lista tartalmazza ezt másold a
# programkódodba és ezt használd a feladat megoldásához. Az év végi jegye az alábbiak szerint
# alakulnak: 1,8-től elégséges, a további jegyek a matematikai átlagnak megfelelően alakulnak pl
# 2,50-től felfelé közepes.
# jegyek=[3,5,4,1,3,2,4,5,5,4,3]

jegyek=[3,5,4,1,3,2,4,5,5,4,3]

osszeg = 0
for j in jegyek:
    osszeg += j

atlag = osszeg / len(jegyek)

print(f"Az jegyek átlaga: {round(atlag, 2)}")

if atlag < 1.8:
    print("elégtelen")
elif atlag < 2.5:
    print("elégséges")
elif atlag < 3.5:
    print("közepes")
elif atlag < 4.5:
    print("jó")
elif atlag >= 4.5:
    print("jeles")

