from oktagon import Oktagon

storona = float(input("Storona oktagona: "))
okt = Oktagon(storona)
okt.info()

print("R opis:", okt.R_opis())
print("r vpis:", okt.r_vpis())
print("S opis:", okt.S_opis())
print("S vpis:", okt.S_vpis())
print("P:", okt.perimetr())
print("S okt:", okt.ploshad())

okt.risovat()  
