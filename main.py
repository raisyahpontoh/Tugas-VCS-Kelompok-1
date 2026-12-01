import random


def buat_angka_rahasia(batas_bawah=1, batas_atas=100):
    """Membangkitkan angka rahasia acak dalam rentang tertentu."""
    return random.randint(batas_bawah, batas_atas)


def tampilkan_menu():
    print("\n=== GAME TEBAK ANGKA KELOMPOK 1 ===")
    print("1. Mulai Bermain")
    print("0. Keluar")


def minta_tebakan(batas_bawah=1, batas_atas=100):
    """Meminta input tebakan pemain dan memvalidasi agar valid."""
    while True:
        tebakan_str = input(f"Masukkan tebakan ({batas_bawah}-{batas_atas}): ").strip()

        if not tebakan_str:
            print("Input tidak boleh kosong. Silakan masukkan angka.")
            continue

        try:
            tebakan = int(tebakan_str)
        except ValueError:
            print("Input harus berupa angka bulat (contoh: 42).")
            continue

        if tebakan < batas_bawah or tebakan > batas_atas:
            print(f"Angka harus berada di antara {batas_bawah} dan {batas_atas}.")
            continue

        return tebakan


def cek_tebakan(tebakan, angka_rahasia):
    """Memberikan petunjuk apakah tebakan terlalu kecil, terlalu besar, atau benar."""
    if tebakan < angka_rahasia:
        return "terlalu_kecil", "Terlalu kecil! Coba angka yang lebih besar."
    elif tebakan > angka_rahasia:
        return "terlalu_besar", "Terlalu besar! Coba angka yang lebih kecil."
    else:
        return "benar", "Selamat! Tebakanmu benar!"


def hitung_skor_dan_status(jumlah_percobaan, maks_percobaan, berhasil_menebak):
    """Menghitung skor akhir dan menentukan status menang atau kalah."""
    if berhasil_menebak:
        sisa_percobaan = maks_percobaan - jumlah_percobaan
        skor = max(10, (sisa_percobaan + 1) * 10)
        return "MENANG", skor, f"Status: MENANG! Kamu menebak dalam {jumlah_percobaan} percobaan. Skor akhir: {skor}"
    else:
        return "KALAH", 0, f"Status: KALAH! Kesempatan habis ({maks_percobaan} percobaan). Skor akhir: 0"


def pilih_level():
    """Meminta pemain memilih tingkat kesulitan dan mengembalikan (batas_bawah, batas_atas, maks_percobaan)."""
    while True:
        print("\n=== PILIH LEVEL KESULITAN ===")
        print("1. Mudah  (Angka 1 - 50,  10 percobaan)")
        print("2. Sedang (Angka 1 - 100, 7 percobaan)")
        print("3. Sulit  (Angka 1 - 200, 5 percobaan)")
        pilihan = input("Pilih level (1/2/3): ").strip()

        if pilihan == "1":
            return 1, 50, 10
        elif pilihan == "2":
            return 1, 100, 7
        elif pilihan == "3":
            return 1, 200, 5
        else:
            print("Pilihan tidak valid. Silakan masukkan 1, 2, atau 3.")


def tanya_main_lagi():
    """Menanyakan apakah pemain ingin bermain lagi dan mengembalikan True atau False."""
    while True:
        jawaban = input("\nApakah ingin main lagi? (y/t): ").strip().lower()
        if jawaban in ("y", "ya"):
            return True
        elif jawaban in ("t", "tidak"):
            return False
        else:
            print("Input tidak valid. Masukkan 'y' untuk ya atau 't' untuk tidak.")


def mainkan_satu_ronde(batas_bawah, batas_atas, maks_percobaan):
    """Menjalankan satu ronde permainan tebak angka."""
    angka_rahasia = buat_angka_rahasia(batas_bawah, batas_atas)
    jumlah_percobaan = 0
    berhasil_menebak = False

    while jumlah_percobaan < maks_percobaan:
        jumlah_percobaan += 1
        sisa = maks_percobaan - jumlah_percobaan + 1
        print(f"\nPercobaan ke-{jumlah_percobaan} (sisa kesempatan termasuk ini: {sisa})")
        tebakan = minta_tebakan(batas_bawah, batas_atas)
        status_tebakan, pesan = cek_tebakan(tebakan, angka_rahasia)
        print(pesan)

        if status_tebakan == "benar":
            berhasil_menebak = True
            break

    _, _, pesan_hasil = hitung_skor_dan_status(
        jumlah_percobaan, maks_percobaan, berhasil_menebak
    )
    print(pesan_hasil)
    if not berhasil_menebak:
        print(f"Angka rahasianya adalah: {angka_rahasia}")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            batas_bawah, batas_atas, maks_percobaan = pilih_level()
            while True:
                mainkan_satu_ronde(batas_bawah, batas_atas, maks_percobaan)
                if not tanya_main_lagi():
                    break
        elif pilihan == "0":
            print("Terima kasih sudah bermain.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")


if __name__ == "__main__":
    main()
