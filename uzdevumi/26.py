"""
Roberts Muižičenoks
02.12.2026
Spēle ar ciparu duēlīšiem
"""
vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))
limenis = int(input("Ievadi limenis: "))
# Aprēķina rezultātu pēc formulas: (spēks ** 2) * veiksme % limenis
rezultats = (speks ** 2) * veiksme % limenis

print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")