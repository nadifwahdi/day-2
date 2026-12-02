# input
menu = input("Nama Menu\t: ")
harga_per_porsi = int(input("Harga per porsi (Rp)\t: "))
jumlah_porsi = int(input("Jumlah porsi\t: "))
persen_diskon = float(input("Diskon (%)\t: ")) / 100

# logic
subtotal = harga_per_porsi * jumlah_porsi
potongan_harga = subtotal * persen_diskon
total_belanja = subtotal - potongan_harga         # sebelum pajak
ppn = 0.11 * total_belanja
total_belanja += ppn                              # setelah pajak

# display output
print("\n\n" + "="*3 + " KWITANSI PEMBELIAN " + "="*3)
print(f"""
Menu\t\t: {menu}
Subtotal\t: Rp. {subtotal:,.0f}
Diskon\t\t: Rp. {potongan_harga:,.0f}
PPN (11%)\t: Rp. {ppn:,.0f}
TOTAL\t\t: Rp. {total_belanja:,.0f}
""")