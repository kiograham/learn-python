panjang = float(input("panjang (m): "))
lebar = float(input("lebar (m): "))

if panjang <=0 or lebar <=0:
    print("panjang dan lebar harus lebih dari 0 atau positif")
else:
    luas = panjang * lebar
    print(f"luas = {luas} m²")