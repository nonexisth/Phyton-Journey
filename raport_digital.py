print("===== RAPORT DIGITAL =====")
print("\n" + "="*30)

laporan_nilai = {}

while True:
	mapel = input("\nMasukan Nama Mapel: ")
	if mapel.lower() == 'finish':
		break
	
	nilai = float(input(f"Untuk Nilai {mapel}: "))
	laporan_nilai[mapel.title()] = nilai
	
print("\n" + "="*30)
print("RINGKASAN NILAI KAMU: ")

for m, n in laporan_nilai.items():
	print(f"Mata Pelajaran: {m:10} | Nilai: {n}")
	
total = sum(laporan_nilai.values())
jumlah = len(laporan_nilai)

if jumlah > 0:
	rata_rata = total / jumlah
	print("\n" + "-"*30)
	print(f"RATA RATA NILAI KAMU: {rata_rata:.2f}")
	mapel_tertinggi = max(laporan_nilai, key=laporan_nilai.get)
	print(f"Paling Jago di: {mapel_tertinggi}")

	
	if rata_rata >= 90:
		print("EXCELLENT")
	elif rata_rata >=85:
		print("GOOD")
	else:
		print("NOT BAD")
