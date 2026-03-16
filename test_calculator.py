"""
Unit Testing untuk Kalkulator Sederhana
Menggunakan modul unittest bawaan Python.

Jalankan dengan:
    python test_calculator.py
    python -m unittest test_calculator -v
"""

import unittest
import math
import sys
import os

# Pastikan calculator.py bisa diimport dari direktori yang sama
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calculator import Calculator


class TestTambah(unittest.TestCase):
    """Pengujian operasi penjumlahan."""

    def setUp(self):
        self.calc = Calculator()

    def test_tambah_positif(self):
        self.assertEqual(self.calc.tambah(3, 4), 7)

    def test_tambah_negatif(self):
        self.assertEqual(self.calc.tambah(-2, -5), -7)

    def test_tambah_positif_negatif(self):
        self.assertEqual(self.calc.tambah(10, -3), 7)

    def test_tambah_nol(self):
        self.assertEqual(self.calc.tambah(0, 0), 0)

    def test_tambah_desimal(self):
        self.assertAlmostEqual(self.calc.tambah(1.5, 2.3), 3.8, places=5)

    def test_tambah_bilangan_besar(self):
        self.assertEqual(self.calc.tambah(10**9, 10**9), 2 * 10**9)


class TestKurang(unittest.TestCase):
    """Pengujian operasi pengurangan."""

    def setUp(self):
        self.calc = Calculator()

    def test_kurang_positif(self):
        self.assertEqual(self.calc.kurang(10, 4), 6)

    def test_kurang_hasil_negatif(self):
        self.assertEqual(self.calc.kurang(3, 8), -5)

    def test_kurang_negatif(self):
        self.assertEqual(self.calc.kurang(-5, -3), -2)

    def test_kurang_nol(self):
        self.assertEqual(self.calc.kurang(5, 0), 5)

    def test_kurang_desimal(self):
        self.assertAlmostEqual(self.calc.kurang(5.5, 2.2), 3.3, places=5)

    def test_kurang_sama(self):
        self.assertEqual(self.calc.kurang(7, 7), 0)


class TestKali(unittest.TestCase):
    """Pengujian operasi perkalian."""

    def setUp(self):
        self.calc = Calculator()

    def test_kali_positif(self):
        self.assertEqual(self.calc.kali(4, 5), 20)

    def test_kali_negatif(self):
        self.assertEqual(self.calc.kali(-3, -4), 12)

    def test_kali_positif_negatif(self):
        self.assertEqual(self.calc.kali(6, -2), -12)

    def test_kali_nol(self):
        self.assertEqual(self.calc.kali(99, 0), 0)

    def test_kali_satu(self):
        self.assertEqual(self.calc.kali(7, 1), 7)

    def test_kali_desimal(self):
        self.assertAlmostEqual(self.calc.kali(2.5, 4.0), 10.0, places=5)


class TestBagi(unittest.TestCase):
    """Pengujian operasi pembagian."""

    def setUp(self):
        self.calc = Calculator()

    def test_bagi_normal(self):
        self.assertEqual(self.calc.bagi(10, 2), 5.0)

    def test_bagi_hasil_desimal(self):
        self.assertAlmostEqual(self.calc.bagi(7, 2), 3.5, places=5)

    def test_bagi_negatif(self):
        self.assertEqual(self.calc.bagi(-12, 4), -3.0)

    def test_bagi_dengan_nol(self):
        """Harus raise ValueError saat dibagi nol."""
        with self.assertRaises(ValueError) as ctx:
            self.calc.bagi(5, 0)
        self.assertIn("nol", str(ctx.exception).lower())

    def test_bagi_nol_dengan_angka(self):
        self.assertEqual(self.calc.bagi(0, 5), 0.0)

    def test_bagi_desimal(self):
        self.assertAlmostEqual(self.calc.bagi(1.0, 4.0), 0.25, places=5)


class TestPangkat(unittest.TestCase):
    """Pengujian operasi perpangkatan."""

    def setUp(self):
        self.calc = Calculator()

    def test_pangkat_normal(self):
        self.assertEqual(self.calc.pangkat(2, 10), 1024)

    def test_pangkat_nol(self):
        self.assertEqual(self.calc.pangkat(5, 0), 1)

    def test_pangkat_satu(self):
        self.assertEqual(self.calc.pangkat(8, 1), 8)

    def test_pangkat_negatif(self):
        self.assertAlmostEqual(self.calc.pangkat(2, -1), 0.5, places=5)

    def test_pangkat_desimal(self):
        self.assertAlmostEqual(self.calc.pangkat(4, 0.5), 2.0, places=5)

    def test_pangkat_nol_pangkat_nol(self):
        self.assertEqual(self.calc.pangkat(0, 0), 1)


class TestAkar(unittest.TestCase):
    """Pengujian operasi akar kuadrat."""

    def setUp(self):
        self.calc = Calculator()

    def test_akar_sempurna(self):
        self.assertEqual(self.calc.akar(9), 3.0)
        self.assertEqual(self.calc.akar(16), 4.0)
        self.assertEqual(self.calc.akar(100), 10.0)

    def test_akar_nol(self):
        self.assertEqual(self.calc.akar(0), 0.0)

    def test_akar_desimal(self):
        self.assertAlmostEqual(self.calc.akar(2), math.sqrt(2), places=10)

    def test_akar_negatif(self):
        """Harus raise ValueError untuk bilangan negatif."""
        with self.assertRaises(ValueError) as ctx:
            self.calc.akar(-4)
        self.assertIn("negatif", str(ctx.exception).lower())

    def test_akar_bilangan_besar(self):
        self.assertAlmostEqual(self.calc.akar(10**6), 1000.0, places=5)


class TestModulo(unittest.TestCase):
    """Pengujian operasi modulo."""

    def setUp(self):
        self.calc = Calculator()

    def test_modulo_normal(self):
        self.assertEqual(self.calc.modulo(10, 3), 1)

    def test_modulo_habis_bagi(self):
        self.assertEqual(self.calc.modulo(12, 4), 0)

    def test_modulo_lebih_kecil(self):
        self.assertEqual(self.calc.modulo(3, 10), 3)

    def test_modulo_negatif(self):
        # Python: -7 % 3 = 2 (hasil selalu mengikuti tanda pembagi)
        self.assertEqual(self.calc.modulo(-7, 3), 2)

    def test_modulo_dengan_nol(self):
        """Harus raise ValueError saat modulo dengan nol."""
        with self.assertRaises(ValueError) as ctx:
            self.calc.modulo(5, 0)
        self.assertIn("nol", str(ctx.exception).lower())

    def test_modulo_desimal(self):
        self.assertAlmostEqual(self.calc.modulo(5.5, 2.0), 1.5, places=5)


class TestIntegrasi(unittest.TestCase):
    """Pengujian integrasi: kombinasi beberapa operasi."""

    def setUp(self):
        self.calc = Calculator()

    def test_operasi_berantai(self):
        """(3 + 4) * 2 = 14"""
        hasil = self.calc.kali(self.calc.tambah(3, 4), 2)
        self.assertEqual(hasil, 14)

    def test_luas_lingkaran(self):
        """Luas = π * r² , r=5 → π*25 ≈ 78.539..."""
        r = 5
        luas = self.calc.kali(math.pi, self.calc.pangkat(r, 2))
        self.assertAlmostEqual(luas, math.pi * 25, places=8)

    def test_hipotenusa(self):
        """c = √(a² + b²), a=3, b=4 → c=5"""
        a, b = 3, 4
        c = self.calc.akar(self.calc.tambah(
            self.calc.pangkat(a, 2),
            self.calc.pangkat(b, 2)
        ))
        self.assertAlmostEqual(c, 5.0, places=8)

    def test_rata_rata(self):
        """Rata-rata 10 dan 20 = 15"""
        hasil = self.calc.bagi(self.calc.tambah(10, 20), 2)
        self.assertEqual(hasil, 15.0)


if __name__ == "__main__":
    # Jalankan semua test dengan output verbose
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # Tambahkan semua kelas test
    test_classes = [
        TestTambah, TestKurang, TestKali,
        TestBagi, TestPangkat, TestAkar,
        TestModulo, TestIntegrasi
    ]

    for cls in test_classes:
        suite.addTests(loader.loadTestsFromTestCase(cls))

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Tampilkan ringkasan
    print("\n" + "="*50)
    print(f"  Total  : {result.testsRun} test")
    print(f"  Lulus  : {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"  Gagal  : {len(result.failures)}")
    print(f"  Error  : {len(result.errors)}")
    print("="*50)

    sys.exit(0 if result.wasSuccessful() else 1)
