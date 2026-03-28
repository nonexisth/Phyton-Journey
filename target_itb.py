# Program Prediksi Target Nilai STEI-R ITB
# Dibuat oleh: Airen (Future AI Engineer)

print("=== PROGRAM TARGET TRACKER STEI-R ITB ===")
print("------------------------------------------")

nama = input("Masukkan nama kamu: ")
nilai_sekarang = float(input("Masukkan rata-rata nilai rapor saat ini: "))

target_itb = 90.0

print(f"\nHalo {nama}!")
print(f"Rata-rata nilai kamu saat ini: {nilai_sekarang}")

if nilai_sekarang >= target_itb:
    print("✅ STATUS: AMAN! Pertahankan performa kamu untuk SNBP.")
    print("Fokus ke sertifikat pendukung!")
else:
    kekurangan = target_itb - nilai_sekarang
    print(f"⚠️ STATUS: PERLU DITINGKATKAN.")
    print(f"Kamu butuh naik sekitar {kekurangan:.2f} poin lagi untuk mencapai target 90.0.")
    print("Ayo gaspol belajarnya!")

print("------------------------------------------")
print("Consistency is the key to excellence. See you at ITB!")
