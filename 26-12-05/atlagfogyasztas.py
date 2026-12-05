# Készíts programot, amely meghatározza, egy autó átlagfogyasztását két tankolás közt. Ehhez kérd
# be a felhasználótól az előző tankolás esetében a kilométer óra állását, majd a jelenlegi óra állást,
# illetve azt hogy mennyi üzemanyagot tankoltál (minden tankoláskor tele tankoljuk az autót).
# Eredményként írd ki mennyi volt az autó átlagfogyasztása a két tankolás közt (l/100km)

km_elozo = int(input("Add meg a km óra állását az előző tankoláskor: "))
km_most = int(input("Add meg a km óra állását a mostani tankoláskor: "))
uzemanyag = int(input("Add meg mennyi üzemanyagot tankoltál: "))

tavolsag = km_most - km_elozo
fogyasztas = uzemanyag * 100 / tavolsag

print(f"Az autó átlagfogyasztása: {fogyasztas} l/100km")
