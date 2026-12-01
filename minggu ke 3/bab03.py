celsius = float(input("masukkan suhu dalam celsius: "))
fahrenheit = (celsius * 9/5) + 32
kelvin = celsius + 273.15
print(f"fahrenheit: {fahrenheit:.2f} °F")
print(f"kelvin: {kelvin:.2f} K")
print("Tipe input setelah koversi:", type(celsius).__name__)
