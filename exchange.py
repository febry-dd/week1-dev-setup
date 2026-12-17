
# Program konversi mata uang IDR ke KRW
# Versi 2: Menambahkan validasi input

try:
    # Meminta input dari pengguna
    amount_idr = float(input("Masukkan jumlah uang dalam IDR: "))
    exchange_rate = float(
        input("Masukkan kurs (1 IDR = ? KRW): ")
    )

    # Validasi input
    if amount_idr < 0 or exchange_rate < 0:
        print("Error: Jumlah uang dan kurs tidak boleh negatif.")

    else:
        # Menghitung konversi mata uang
        amount_krw = amount_idr * exchange_rate

        # Menampilkan hasil
        print(f"IDR {amount_idr:,.2f} = KRW {amount_krw:,.2f}")

except ValueError:
    print("Error: Masukkan angka yang valid.")