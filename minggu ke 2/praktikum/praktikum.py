jam = int(input("masukkan jam parkir (jam bulat): "))
if jam <= 1:
    print("Durasi minimal 1 jam.")
else:
    biaya_awal = 5000
    jam_tambahan = jam - 1
    tarif_tambahan = jam_tambahan *2000
    biaya = biaya_awal + tarif_tambahan
    print(f"durasi parkir: {jam} jam")
    print(f"biaya awal: Rp{biaya_awal}")
    print(f"jam tambahan: {jam_tambahan}")
    print("- "*20)
    print(f"Biaya parkir: Rp{biaya}")
print("\n === TERIMA KASIH ===")