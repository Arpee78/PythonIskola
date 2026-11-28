# Készíts programot, amely kiszámolja egy derékszögű háromszög területét,
# úgy hogy a felhasználótól bekéri a két befogó hosszát, majd eredményként kiírná a háromszög területét.
# (háromszög területe a kétbefogó szorzatának a fele)

print("kiszámoljuk a derékszögű háromszög területét, add meg hozzá a két befogó hosszát.")

sideA = int(input("Add meg a háromszög 'A' oldalát: "))
sideB = int(input("Add meg a háromszög 'B' oldalát: "))

print(f"A derékszögű háromszög területe: {sideA*sideB/2}")