NIM = input("NIM : ")
nama = input("nama : ")
kelompok = input("kelompok : ")
asisten_pembimbing = input("asisten pembimbing : ")
print ("")

ABC = int (input("3 digit sebelum akhir ="))
D = int (input("digit terakhir ="))
total_belanja = 103000
print ("total belanja = Rp", total_belanja)
print ("kode membership =",D)
print ("")

if 1<= D <=4 :
    membership = "silver"
    total_diskon = total_belanja*5/100
elif 5<= D <=7 :
    membership = "gold"
    total_diskon = total_belanja*10/100
elif 8<= D <=9 :
    membership = "platinum"
    total_diskon = total_belanja*15/100
else:
    print ("pelanggan bukan member")

print ("membership =", membership)
total_diskon = total_diskon
print ("total diskon = Rp", total_diskon)
total_setelah_diskon = total_belanja - total_diskon
print ("total setelah diskon = Rp", total_belanja - total_diskon)
print ("")

pilihan = (input("masukkan metode pembayaran ="))
if pilihan == "tunai":
    biaya_keseluruhan = total_setelah_diskon
elif pilihan == "QRIS":
    biaya_keseluruhan = total_setelah_diskon + 2500
elif pilihan == "debit":
    biaya_keseluruhan = total_setelah_diskon + 5000
else:
    print ("pilihan pembayaran tidak tersedia")

print ("total biaya keseluruhan =Rp", biaya_keseluruhan)