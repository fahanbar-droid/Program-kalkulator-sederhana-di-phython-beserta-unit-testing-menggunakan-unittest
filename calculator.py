"""
Kalkulator Sederhana
Mendukung operasi: penjumlahan, pengurangan, perkalian, pembagian,
pangkat, akar kuadrat, dan modulo.
"""

import math


class Calculator:
    """Kelas kalkulator dengan berbagai operasi matematika."""

    def tambah(self, a, b):
        """Menjumlahkan dua bilangan."""
        return a + b

    def kurang(self, a, b):
        """Mengurangkan b dari a."""
        return a - b

    def kali(self, a, b):
        """Mengalikan dua bilangan."""
        return a * b

    def bagi(self, a, b):
        """Membagi a dengan b."""
        if b == 0:
            raise ValueError("Tidak bisa membagi dengan nol!")
        return a / b

    def pangkat(self, a, b):
        """Menghitung a pangkat b."""
        return a ** b

    def akar(self, a):
        """Menghitung akar kuadrat dari a."""
        if a < 0:
            raise ValueError("Tidak bisa menghitung akar kuadrat bilangan negatif!")
        return math.sqrt(a)

    def modulo(self, a, b):
        """Menghitung sisa bagi a dibagi b."""
        if b == 0:
            raise ValueError("Tidak bisa modulo dengan nol!")
        return a % b


def tampilkan_menu():
    print("\n" + "="*40)
    print("        KALKULATOR SEDERHANA")
    print("="*40)
    print("  1. Penjumlahan  (+)")
    print("  2. Pengurangan  (-)")
    print("  3. Perkalian    (*)")
    print("  4. Pembagian    (/)")
    print("  5. Pangkat      (**)")
    print("  6. Akar Kuadrat (√)")
    print("  7. Modulo       (%)")
    print("  0. Keluar")
    print("="*40)


def main():
    calc = Calculator()

    while True:
        tampilkan_menu()
        pilihan = input("Pilih operasi (0-7): ").strip()

        if pilihan == "0":
            print("\nTerima kasih telah menggunakan kalkulator ini. Sampai jumpa!")
            break

        try:
            if pilihan == "6":
                a = float(input("Masukkan bilangan: "))
                hasil = calc.akar(a)
                print(f"\n  √{a} = {hasil}")

            elif pilihan in ("1", "2", "3", "4", "5", "7"):
                a = float(input("Masukkan bilangan pertama : "))
                b = float(input("Masukkan bilangan kedua   : "))

                if pilihan == "1":
                    hasil = calc.tambah(a, b)
                    simbol = "+"
                elif pilihan == "2":
                    hasil = calc.kurang(a, b)
                    simbol = "-"
                elif pilihan == "3":
                    hasil = calc.kali(a, b)
                    simbol = "*"
                elif pilihan == "4":
                    hasil = calc.bagi(a, b)
                    simbol = "/"
                elif pilihan == "5":
                    hasil = calc.pangkat(a, b)
                    simbol = "**"
                elif pilihan == "7":
                    hasil = calc.modulo(a, b)
                    simbol = "%"

                print(f"\n  {a} {simbol} {b} = {hasil}")

            else:
                print("\n  [!] Pilihan tidak valid. Silakan pilih 0-7.")

        except ValueError as e:
            print(f"\n  [!] Error: {e}")
        except Exception as e:
            print(f"\n  [!] Terjadi kesalahan: {e}")

        input("\nTekan Enter untuk melanjutkan...")


if __name__ == "__main__":
    main()
