# PROGRAM PENGHITUNG NILAI 
# CREATED BY: AIREN

print("=== PROGRAM PENGHITUNG NILAI ===")
print("--------------------------------------------------------------")

nama = input("Masukan nama kamu: ")
nilai_sekarang = float(input("Masukan nilai kamu: "))

target = 95.0

print(f"\nHalo {nama}")

if nilai_sekarang >= target: 
    print("Status: Excellent!")
    print("Semangat naikin nilai!")
else: 
    kekurangan = target - nilai_sekarang
    print("\nStatus: Goyah?!")
    print("\nAyo naikin nilai nya! katanya mau jadi AI Engineer terhebat!")
    print(f"\nKamu butuh naik sekitar {kekurangan:.2f} lagi untuk mencapai target")
    print("\nSemangat ya!")

print("-----------------------------------------------------------------")
print("Gak ada yang baru lahir langsung pintar. jadi jangan pernah menyerah. asalkan semangat itu masih ada, harapan juga. Semangat!")	    
